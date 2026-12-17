"""Verify preserved artifacts, notebook syntax/imports and original pure routing logic.

Run only via the isolated environment. No notebook cell that constructs a model,
prompts for credentials, downloads, renders remote diagrams, or calls a tool is run.
"""

from __future__ import annotations

import ast
import hashlib
import importlib
import importlib.metadata
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace

BASE = Path(__file__).resolve().parent
PROVENANCE = BASE / "provenance.json"
PIN = "23961cff61a42b52525f3b20b4094d8d2fba1744"
EXPECTED_BLOBS = {
    "upstream/reflection.ipynb": "26d6fe60dd3c1b27d55db292c0abd48b55d19f4b",
    "upstream/reflexion.ipynb": "a9a1ea87d6048fc54ed91bda9330f6658c7c6a2b",
    "upstream/LICENSE": "fc0602feecdd6748623c852ab534e1ca612673c7",
    "upstream/docs-pyproject.toml": "7650912dbe14df4c84516ecc0e19cf90596de094",
}

# Audit hooks deny OS sockets from this Python process. This is a test guard,
# not a sandbox for arbitrary untrusted code.
def deny_network(event: str, args: tuple[object, ...]) -> None:
    if event in {"socket.connect", "socket.connect_ex", "socket.getaddrinfo", "socket.gethostbyname", "socket.gethostbyname_ex"}:
        raise RuntimeError("baseline preflight forbids network access")


def verify_files() -> list[dict]:
    manifest = json.loads(PROVENANCE.read_text())
    if manifest["source_revision"] != PIN or {
        item["local_path"]: item["git_blob_sha"] for item in manifest["files"]
    } != EXPECTED_BLOBS or len(manifest["files"]) != len(EXPECTED_BLOBS):
        raise ValueError("baseline manifest does not match reviewed pin")
    rows = []
    for item in manifest["files"]:
        path = BASE / item["local_path"]
        data = path.read_bytes()
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        actual = hashlib.sha256(data).hexdigest()
        if blob != item["git_blob_sha"] or actual != item["sha256"] or len(data) != item["bytes"]:
            raise ValueError(f"baseline byte mismatch: {item['local_path']}")
        # Narrow check for accidentally retained conventional token patterns;
        # not a comprehensive secret or privacy audit.
        if re.search(rb"(?:sk-[A-Za-z0-9_-]{20,}|tvly-[A-Za-z0-9_-]{20,}|fw_[A-Za-z0-9_-]{20,})", data):
            raise ValueError(f"key-like pattern in preserved artifact: {item['local_path']}")
        rows.append({"path": item["local_path"], "bytes": len(data), "git_blob": blob, "sha256": actual})
    return rows


def notebook_audit(name: str) -> tuple[dict, list[ast.Module]]:
    import nbformat

    raw = (BASE / "upstream" / name).read_text()
    nb = nbformat.reads(raw, as_version=4)
    nbformat.validate(nb)
    parsed = []
    skipped_magic = 0
    code_cells = 0
    output_cells = 0
    for index, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        code_cells += 1
        output_cells += bool(cell.get("outputs"))
        lines = cell.source.splitlines()
        if any(line.lstrip().startswith("%") for line in lines):
            if not lines or not all(line.startswith("%pip install ") for line in lines if line):
                raise ValueError(f"unexpected IPython magic cell: {name}:{index}")
            skipped_magic += 1
            continue
        # Compilation permits top-level await, but never runs the cell.
        tree = ast.parse(cell.source, filename=f"{name}:{index}")
        compile(tree, f"{name}:{index}", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
        parsed.append(tree)
    return {
        "notebook": name, "total_cells": len(nb.cells), "code_cells": code_cells,
        "syntax_compiled_cells": len(parsed), "skipped_install_magic_cells": skipped_magic,
        "archived_output_cells": output_cells, "schema_valid": True,
    }, parsed


def import_audit() -> list[str]:
    # All notebook module APIs used by executable source, without creating clients.
    targets = {
        "langchain_fireworks": ("ChatFireworks",),
        "langchain_anthropic": ("ChatAnthropic",),
        "langchain_core.messages": ("AIMessage", "BaseMessage", "HumanMessage", "ToolMessage"),
        "langchain_core.prompts": ("ChatPromptTemplate", "MessagesPlaceholder"),
        "langchain_core.output_parsers.openai_tools": ("PydanticToolsParser",),
        "langchain_core.tools": ("StructuredTool",),
        "langchain_community.tools.tavily_search": ("TavilySearchResults",),
        "langchain_community.utilities.tavily_search": ("TavilySearchAPIWrapper",),
        "langgraph.graph": ("START", "END", "StateGraph"),
        "langgraph.graph.message": ("add_messages",),
        "langgraph.checkpoint.memory": ("InMemorySaver",),
        "langgraph.prebuilt": ("ToolNode",),
        "pydantic": ("BaseModel", "Field", "ValidationError"),
        "typing_extensions": ("TypedDict",),
        "IPython.display": ("Image", "display"),
        "tavily": ("TavilyClient",),
    }
    verified = []
    for module, names in targets.items():
        imported = importlib.import_module(module)
        for name in names:
            getattr(imported, name)
            verified.append(f"{module}.{name}")
    return verified


def extract_function(trees: list[ast.Module], name: str) -> ast.FunctionDef:
    found = [node for tree in trees for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == name]
    if len(found) != 1:
        raise ValueError(f"expected exactly one original function: {name}")
    return found[0]


def verify_original_routing(reflection: list[ast.Module], reflexion: list[ast.Module]) -> dict:
    from langgraph.graph import END

    # Execute only these original, hash-verified, pure routing functions.
    # Their code uses list length/message type and a constant, not model/tools.
    ns = {"END": END, "State": dict}
    reflection_func = ast.Module(body=[extract_function(reflection, "should_continue")], type_ignores=[])
    exec(compile(reflection_func, "<pinned reflection routing>", "exec"), ns)
    r = ns["should_continue"]
    if r({"messages": [None] * 6}) != "reflect" or r({"messages": [None] * 7}) != END:
        raise AssertionError("Reflection original message-length guard differs")
    constant = [
        ast.literal_eval(node.value) for tree in reflexion for node in tree.body
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "MAX_ITERATIONS" for t in node.targets)
    ]
    if constant != [5]:
        raise AssertionError("Reflexion original MAX_ITERATIONS differs")
    ns = {"END": END, "MAX_ITERATIONS": constant[0]}
    original_funcs = ast.Module(body=[
        extract_function(reflexion, "_get_num_iterations"), extract_function(reflexion, "event_loop"),
    ], type_ignores=[])
    exec(compile(original_funcs, "<pinned reflexion routing>", "exec"), ns)
    loop = ns["event_loop"]
    messages = [SimpleNamespace(type="human")] + [SimpleNamespace(type=("ai" if i % 2 == 0 else "tool")) for i in range(6)]
    if loop({"messages": messages[:-1]}) != "execute_tools" or loop({"messages": messages}) != END:
        raise AssertionError("Reflexion original message-count guard differs")
    return {
        "reflection_messages_6": "reflect", "reflection_messages_7": "END",
        "reflexion_trailing_ai_tool_5": "execute_tools", "reflexion_trailing_ai_tool_6": "END",
        "scope": "original pure functions, synthetic states; no model or full graph execution",
    }


def main() -> None:
    sys.addaudithook(deny_network)
    files = verify_files()
    reflection, reflection_trees = notebook_audit("reflection.ipynb")
    reflexion, reflexion_trees = notebook_audit("reflexion.ipynb")
    imports = import_audit()
    routing = verify_original_routing(reflection_trees, reflexion_trees)
    packages = {name: importlib.metadata.version(name) for name in (
        "langgraph", "langchain-core", "langchain-fireworks", "langchain-anthropic",
        "langchain-community", "tavily-python", "pydantic", "ipykernel", "nbformat",
    )}
    print(json.dumps({
        "source_revision": PIN, "status": "offline_preflight_passed",
        "files": files, "notebooks": [reflection, reflexion], "imports_verified": imports,
        "original_routing": routing, "packages": packages, "provider_calls": 0,
        "live_notebook_execution": "Pending — not authorized; historical model availability also unverified",
    }, indent=2))


if __name__ == "__main__":
    main()
