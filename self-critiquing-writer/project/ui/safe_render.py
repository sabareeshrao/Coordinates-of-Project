"""Safe display helpers: no untrusted raw HTML, Markdown links or images."""
import re
from technical_writer.evidence import canonical_url, GroundingError
from technical_writer.registry import load_pinned_registry

# Markdown backslash escapes including HTML delimiters; no untrusted formatting.
_MARKDOWN=re.compile(r"([\\`*_{}\[\]()#+\-.!|>~<:&/])")


def escaped(value):
    # Prevent embedded newline indentation becoming Markdown code or lists.
    text=str(value).replace("\r"," ").replace("\n"," ").replace("\t"," ")
    return _MARKDOWN.sub(r"\\\1",text)


def safe_source_url(task_id,url):
    try:
        task=load_pinned_registry()[task_id]
        # Same exact domain/path/query checks as the provider boundary.
        return url if canonical_url(url,task)==url else None
    except (GroundingError,ValueError,TypeError,KeyError):
        return None
