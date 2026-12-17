"""Independent syntax/range re-audit of the actual generated JS manifest.
Does not import generator or application, or execute provider code.
"""
import ast
import json
from pathlib import Path
import re
import subprocess

HERE=Path(__file__).resolve().parent
assets=json.loads((HERE/"assets.json").read_text())
manifest={}
for n in assets["scripts"]:
    if n.startswith("manifest-"):
        raw=(HERE/n).read_text()
        data=json.loads(raw.removeprefix("Object.assign(window.RESUME_JD_DATA.manifest,").removesuffix(");\n"))
        assert not set(manifest)&set(data)
        manifest.update(data)
pin=assets["revision"]
fun=classes=fields=0
for p,f in manifest.items():
    if not p.endswith(".py"): continue
    source=subprocess.check_output(["git","-C",str(HERE.parent),"show",f"{pin}:resume-jd-matcher/project/{p}"]).decode("utf-8")
    tree=ast.parse(source,filename=p)
    blocks=f["blocks"]
    def located(line):
        bs=[b for b in blocks if b["start"]<=line<=b["end"]]
        assert len(bs)==1,(p,line);return bs[0]
    def start(n):return min([n.lineno]+[d.lineno for d in getattr(n,"decorator_list",[])])
    def function(n,name):
        global fun
        b=located(start(n))
        assert b["kind"]=="method" and b["name"]==name and b["end"]>=n.end_lineno,(p,name,b)
        assert located(n.end_lineno) is b
        fun+=1
    for n in tree.body:
        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):function(n,n.name)
        if isinstance(n,ast.ClassDef):
            b=located(start(n))
            assert b["kind"]=="type" and b["name"]==n.name,(p,n.name,b)
            classes+=1
            for child in n.body:
                if isinstance(child,(ast.FunctionDef,ast.AsyncFunctionDef)):
                    function(child,n.name+"."+child.name)
                if isinstance(child,(ast.Assign,ast.AnnAssign)):
                    b=located(child.lineno)
                    assert b["kind"]=="declaration" and b["name"]==n.name+".fields" and b["end"]>=child.end_lineno,(p,n.name,b)
                    fields+=1
    if p.startswith("tests/"):
        assert f["layer"]=="Testing"
        assert all(located(start(n))["domain"]!="testing" for n in tree.body if isinstance(n,ast.FunctionDef) and n.name.startswith("test_")),(p,"feature test not classified")
print(f"PASS independent AST coverage: {fun} functions/methods/tests, {classes} class headers, {fields} class field declarations; feature tests classified independently of Testing layer")
