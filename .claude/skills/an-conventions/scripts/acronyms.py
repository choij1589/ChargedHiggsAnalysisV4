#!/usr/bin/env python3
"""Acronym inventory of the AN: counts, first definitions, and the checks of PubGuidelines L268-L283.

Reads the AN in its \\input order (abstract from the main .tex, then the main-text sections, then the
appendices after \\appendix), ignoring comments, labels, references, citations, file names and \\texttt.
The register is ACRONYM.md in the AN root: the columns Acronym, Expansion, Class and Note are kept from the file,
the others (Defined at, uses per part, Status) are recomputed.

Classes: define (defined at first use, PG L283), exempt (CMS, LHC: never defined, PG L268; CP), program (software
name: exempt from the three-use rule but cited, PG L276), label (a channel / region / sample label used as a name,
not as prose).

Checks (Status column and the report):
  UNDEFINED      a "define" acronym used in the main text with no "(ACR)" definition
  USED-BEFORE    first use in the main text before its definition
  REDEFINED      defined more than once in the main text (the abstract defines its own, PG L283)
  FEW-USES       defined, but used fewer than three times in main text + appendices (PG L283: spell it out)
  ABSTRACT       used in the abstract without a definition there (PG L283)
  UNUSED         in the register, not used anywhere
Candidates: capitalized tokens used >= 3 times that are not in the register.

  python3 acronyms.py [--an-dir docs/AN-26-267]           # report
  python3 acronyms.py --write                             # also rewrite the table of ACRONYM.md
  python3 acronyms.py --init-from <CLAUDE.md> --write     # one-time: seed the register from a markdown table
"""
import argparse
import re
import sys
from pathlib import Path

EXEMPT_DEFAULT = {"CMS", "LHC", "CP"}
# tokens that are not acronyms in the CMS sense (units, macros' text, roman numerals, element names, ...)
IGNORE = {"GeV", "TeV", "MeV", "AN", "TODO", "XXX", "II", "III", "IV", "VI", "NA", "OS", "SS", "ROOT", "JSON", "PDF",
          "PNG", "ID", "CERN", "URL"}


def strip_comments(line):
    if line.lstrip().startswith("%"):
        return ""
    return re.split(r"(?<!\\)%", line, maxsplit=1)[0]


NOISE = [
    r"\\(label|ref|eqref|cref|Cref|cite|citep|citet|input|include|includegraphics|texttt|url|href|hypersetup)"
    r"(\[[^\]]*\])?\{[^{}]*\}",
    r"\\begin\{[^}]*\}|\\end\{[^}]*\}",
]


def clean(text):
    for pat in NOISE:
        text = re.sub(pat, " ", text)
    return text


def read_parts(an_dir):
    main = next(p for p in an_dir.glob("AN-*.tex"))
    src = main.read_text()
    parts = []  # (part, file, lineno, text)
    m = re.search(r"\\abstract\{(.*?)\n\}", src, re.S)
    if m:
        start = src[:m.start()].count("\n") + 1
        for i, ln in enumerate(m.group(1).split("\n")):
            parts.append(("abstract", main.name, start + i, clean(strip_comments(ln))))
    part = "main"
    for ln in src.split("\n"):
        s = strip_comments(ln)
        if "\\appendix" in s:
            part = "appendix"
        for f in re.findall(r"\\input\{([^}]+)\}", s):
            if f == "macros":
                continue
            p = an_dir / (f if f.endswith(".tex") else f + ".tex")
            if not p.exists():
                continue
            fpart = "changelog" if p.stem == "ChangeLog" else part
            for i, l2 in enumerate(p.read_text().split("\n"), 1):
                parts.append((fpart, str(p.relative_to(an_dir)), i, clean(strip_comments(l2))))
    return parts


def token_re(acr):
    return re.compile(r"(?<![A-Za-z0-9\\_-])" + re.escape(acr) + r"s?(?![A-Za-z0-9_])")


def def_re(acr):
    return re.compile(r"\(\s*" + re.escape(acr) + r"s?\s*\)")


def parse_register(path):
    rows, header = [], None
    for ln in path.read_text().split("\n"):
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if set(ln.replace("|", "").strip()) <= set("-: "):
            continue
        d = dict(zip(header, cells))
        acr = d.get("acronym", "").strip("`")
        if not acr:
            continue
        exp = d.get("expansion", d.get("first-use wording", ""))
        cls = d.get("class", "exempt" if acr in EXEMPT_DEFAULT else "define")
        rows.append({"acr": acr, "exp": exp, "cls": cls, "note": d.get("note", d.get("notes", ""))})
    return rows


def analyze(parts, rows):
    out = []
    for r in rows:
        acr, tre, dre = r["acr"], token_re(r["acr"]), def_re(r["acr"])
        uses = {"abstract": 0, "main": 0, "appendix": 0, "changelog": 0}
        first_use = defs = None
        defs, abs_def = [], False
        for part, f, n, text in parts:
            k = len(tre.findall(text))
            if not k:
                continue
            uses[part] += k
            if dre.search(text):
                if part == "abstract":
                    abs_def = True
                elif part in ("main", "appendix"):
                    defs.append((f, n))
            if part in ("main", "appendix") and first_use is None:
                first_use = (f, n)
        status = []
        body = uses["main"] + uses["appendix"]
        if r["cls"] == "define":
            if body and not defs:
                status.append("UNDEFINED")
            if defs and first_use and first_use != defs[0] and \
                    parts.index(next(p for p in parts if (p[1], p[2]) == first_use)) < \
                    parts.index(next(p for p in parts if (p[1], p[2]) == defs[0])):
                status.append("USED-BEFORE")
            if len(defs) > 1:
                status.append("REDEFINED")
            if defs and body - len(defs) < 3:
                status.append("FEW-USES")
            if uses["abstract"] and not abs_def:
                status.append("ABSTRACT")
        if not any(uses.values()):
            status.append("UNUSED")
        out.append({**r, "uses": uses, "first_use": first_use, "defs": defs, "status": status or ["ok"]})
    return out


def candidates(parts, known):
    cnt = {}
    for part, f, n, text in parts:
        if part == "changelog":
            continue
        t = re.sub(r"\$[^$]*\$", " ", text)
        t = re.sub(r"\\[A-Za-z]+", " ", t)
        for tok in re.findall(r"(?<![A-Za-z0-9_-])([A-Z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*?)s?(?![A-Za-z0-9_])", t):
            if tok in known or tok in IGNORE or len(tok) < 2:
                continue
            cnt[tok] = cnt.get(tok, 0) + 1
    return sorted(((k, v) for k, v in cnt.items() if v >= 3), key=lambda x: -x[1])


def render(res):
    lines = ["| Acronym | Expansion | Class | Defined at | Abstract | Main | Appendix | Status | Note |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in sorted(res, key=lambda x: x["acr"].lower()):
        d = ", ".join(f"{f}:{n}" for f, n in r["defs"]) or "-"
        u = r["uses"]
        lines.append(f"| {r['acr']} | {r['exp']} | {r['cls']} | {d} | {u['abstract']} | {u['main']} | "
                     f"{u['appendix']} | {' '.join(r['status'])} | {r['note']} |")
    return "\n".join(lines)


HEAD = """# ACRONYM.md: acronym register of AN-26-267

Source of truth: `PubGuidelines_CMSInternal.md` (ChargedHiggsAnalysisV4 `docs/CMS/`), section "Acronyms":
define an acronym only if its phrase is used at least three times (L283), at first use, in lowercase unless it
holds a proper noun, without periods (L270); never define CMS or LHC (L268); software names are exempt from the
three-use rule but cited (L276); the abstract defines its own acronyms (L283); never start a sentence with an
acronym (L174).

The columns Acronym, Expansion, Class and Note are edited by hand. The other columns are recomputed by
`python3 <ChargedHiggsAnalysisV4>/.claude/skills/an-conventions/scripts/acronyms.py --write` (run it after every
edit round). Uses are counted outside comments, labels, references, citations and `\\texttt`; Main excludes the
change log. Class: define, exempt, program, label (see the script docstring). Status: ok, UNDEFINED, USED-BEFORE,
REDEFINED, FEW-USES (fewer than three uses besides the definition: spell it out), ABSTRACT, UNUSED.

"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--an-dir", default=None, help="AN root (default: docs/AN-26-267 above this script)")
    ap.add_argument("--write", action="store_true", help="rewrite the table of ACRONYM.md")
    ap.add_argument("--init-from", help="seed the register from this markdown table (e.g. the AN CLAUDE.md)")
    a = ap.parse_args()
    an = Path(a.an_dir) if a.an_dir else Path(__file__).resolve().parents[4] / "docs" / "AN-26-267"
    reg = an / "ACRONYM.md"
    rows = parse_register(Path(a.init_from)) if a.init_from else parse_register(reg)
    parts = read_parts(an)
    res = analyze(parts, rows)
    cand = candidates(parts, {r["acr"] for r in rows})
    bad = [r for r in res if r["status"] != ["ok"]]
    print(f"{len(res)} acronyms in the register, {len(bad)} with findings")
    for r in bad:
        loc = f" first use {r['first_use'][0]}:{r['first_use'][1]}" if r["first_use"] else ""
        print(f"  {r['acr']:<10} {' '.join(r['status']):<28} uses {r['uses']}{loc}")
    if cand:
        print("Candidates (>= 3 uses, not in the register): " + ", ".join(f"{k} ({v})" for k, v in cand[:40]))
    if a.write:
        tail = ""
        if reg.exists():
            txt = reg.read_text()
            m = re.search(r"\n## Candidates.*", txt, re.S)
            tail = ""
        cand_txt = "\n## Candidates\n\nCapitalized tokens used at least three times that are not in the register " \
                   "(review: add a row, or leave as a name):\n\n" + \
                   (", ".join(f"{k} ({v})" for k, v in cand) or "none") + "\n"
        reg.write_text(HEAD + render(res) + "\n" + cand_txt + tail)
        print(f"wrote {reg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
