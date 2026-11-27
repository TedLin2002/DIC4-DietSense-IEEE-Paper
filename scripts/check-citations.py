r"""Check \cite keys vs refs.bib and \ref vs \label in paper/ (spec: citation-integrity)."""
import pathlib
import re
import sys

paper = pathlib.Path(__file__).resolve().parent.parent / "paper"
tex = "\n".join(p.read_text(encoding="utf-8") for p in sorted(paper.rglob("*.tex")))
tex = re.sub(r"(?<!\\)%.*", "", tex)  # strip comments
bib = (paper / "refs.bib").read_text(encoding="utf-8")

cited = {k.strip() for grp in re.findall(r"\\cite\{([^}]*)\}", tex) for k in grp.split(",")}
defined = set(re.findall(r"@\w+\{([^,\s]+),", bib))
labels = set(re.findall(r"\\label\{([^}]*)\}", tex))
refs = set(re.findall(r"\\(?:eq)?ref\{([^}]*)\}", tex))

abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
problems = {
    "missing bib entries": sorted(cited - defined),
    "unused bib entries": sorted(defined - cited),
    "undefined labels": sorted(refs - labels),
    "cite in abstract": ["yes"] if abstract and r"\cite" in abstract.group(1) else [],
}
print(f"cited={len(cited)} bib={len(defined)} labels={len(labels)} refs={len(refs)}")
for name, items in problems.items():
    print(f"{name}: {len(items)} {items if items else ''}")
sys.exit(1 if any(problems.values()) else 0)
