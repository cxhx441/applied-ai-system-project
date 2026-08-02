"""
Retrieval over the small music knowledge corpus in data/knowledge.md.

The corpus is a Markdown file with sections like:

    ### genre:pop
    Pop music prioritizes ...

load_corpus() parses this into a {tag: text} dict. retrieve() looks up the
tags for a specific song's genre and mood, so downstream code (llm_client)
can ground its explanations in these snippets instead of inventing facts.
"""

import re
from typing import Dict, List, Tuple

_SECTION_RE = re.compile(r"^### (\S+)\s*$", re.MULTILINE)


def load_corpus(path: str) -> Dict[str, str]:
    """Parses knowledge.md into a {tag: text} dict, e.g. {"genre:pop": "..."}."""
    with open(path, encoding="utf-8") as f:
        content = f.read()

    corpus: Dict[str, str] = {}
    matches = list(_SECTION_RE.finditer(content))
    for i, match in enumerate(matches):
        tag = match.group(1)
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(content)
        corpus[tag] = content[start:end].strip()
    return corpus


def retrieve(corpus: Dict[str, str], genre: str, mood: str) -> List[Tuple[str, str]]:
    """Returns the (tag, text) snippets matching a song's genre and mood, if present."""
    snippets = []
    for tag in (f"genre:{genre}", f"mood:{mood}"):
        if tag in corpus:
            snippets.append((tag, corpus[tag]))
    return snippets
