#!/usr/bin/env python3
"""Flag candidate convention violations in the AN-26-267 LaTeX sources (criteria IDs of references/criteria.md).

The checks are regular expressions: a hit is a candidate, confirmed by reading the line (cut-based ID is a POG name,
a semicolon may sit in TeX code, \\geq may be an integer multiplicity). Comment lines and end-of-line comments are
ignored, and so are \\label, \\ref, \\cite, \\texttt, \\url, \\includegraphics arguments. Checks marked "text" run on the
line with inline math removed.

  python3 check_conventions.py [FILES ...] [--an-dir DIR] [--ids T,W,N9] [--summary]
Without FILES: the abstract and every file input by AN-26-267.tex (macros.tex excluded). Exit code 0 always; the
output is "<file>:<line> [<ID>] <message> | <snippet>", then counts per ID.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

ISE_STEMS = ("normal|minim|maxim|optim|parametr|parameter|character|organ|real|recogn|util|summar|emphas|standard|"
             "categor|prior|digit|general|special|visual|regular|custom|harmon|symmetr|stabil|neutral|central|"
             "initial|penal|polar|random|local|final|capital|hypothes|synthes|analys")
BRIT = (r"colou?rs?(?<!color)(?<!colors)|centres?|centred|flavours?|behaviours?|favou?r(?<!favor)|neighbours?|"
        r"modell(?:ed|ing)|labell(?:ed|ing)|totall(?:ed|ing)|signall(?:ed|ing)|travell(?:ed|ing)|fibres?|metres?|"
        r"catalogued?|programmes?|analys(?:e|ed|es|ing)|grey")

# (id, scope, regex, message). scope: text = inline math removed; raw = the whole (comment-stripped) line;
# math = only inside $...$
CHECKS = [
    ("T1", "text", rf"\b(?:{BRIT})\b", "British spelling: use American (color, center, modeled, labeled, analyze)"),
    ("T1", "text", rf"\b(?:{ISE_STEMS})is(?:e|ed|es|ing|ation|ations)\b", "-ise form: use -ize"),
    ("T2", "text", r"\bparametri[sz]\w*", "use parameterize / parameterization"),
    ("T3", "text", r"\bdatasets?\b", "use 'data set'"),
    ("T4", "text", r"\bnon-(?=[a-z])", "no hyphen after 'non' (nonprompt, nonzero); keep before acronyms"),
    ("T5", "text", r"\b(?:pile-up|di-muon|di-lepton|di-boson|multi-jet|end-cap|mis-identif\w*|re-weight\w*|"
                   r"sub-leading|pseudo-rapidity|pile up)\b", "single word (pileup, dimuon, multijet, subleading ...)"),
    ("T8", "text", r";", "semicolon in prose: use a period, a comma, 'while' or 'and'"),
    ("T10", "text", r"\b(?:i\.e\.|e\.g\.|et al\.)", "use \\ie, \\eg, \\etal"),
    ("T12", "text", r"\b(?:don't|can't|isn't|doesn't|won't|it's|let's|aren't|wasn't|shouldn't|couldn't|"
                    r"wouldn't|haven't|hasn't)\b", "contraction"),
    ("T12", "raw", r"\\footnote\{", "footnote: fold into the text"),
    ("T12", "raw", r"\\(?:emph|textit)\{", "emphasis with italics"),
    ("W1", "text", r"\bcut(?:s|\s+on|\s+flow)?\b(?!-based)", "jargon 'cut': selection criteria / requirement / require"),
    ("W2", "text", r"\bfakes?\b|\bfake[- ]rates?\b|\bfake leptons?\b", "jargon 'fake': nonprompt / misidentification rate"),
    ("W3", "text", r"\bdata[- ]driven\b", "'data-driven': from data / based on control samples in data"),
    ("W4", "text", r"\bMonte Carlo (?:events?|samples?)\b", "use simulated events / samples"),
    ("W5", "text", r"\bsystematics\b", "use systematic uncertainties"),
    ("W6", "text", r"\b(?:low |high |limited |more |MC |enough )?statistics\b", "'statistics' for sample size: confirm"),
    ("W7", "text", r"\berrors?\b(?! bars?)", "'error' for uncertainty (keep 'error bars')"),
    ("W8", "text", r"\buncertaint(?:y|ies) on\b", "use 'uncertainty in'"),
    ("W9", "text", r"\bdiscriminators?\b", "use discriminant"),
    ("W10", "text", r"\bassociated to\b", "use associated with / assigned to"),
    ("W11", "text", r"\ballows? to\b", "'allows to': allows X to be done"),
    ("W12", "text", r"\bdue to\b", "'due to' only adjectival; else 'because of'"),
    ("W13", "text", r"\b(?:very good|excellent|perfect|nice) agreement\b", "quantify the agreement"),
    ("W14", "text", r"\ba 95\\?% CL\b", "'95% CL' or 'the 95% CL'"),
    ("W15", "text", r"\bbkg\b|\bOthers\b", "use background / Other"),
    ("W17", "text", r"\banti-?top quark", "use top antiquark"),
    ("W18", "text", r"\bHiggs mass\b|missing transverse energy|\bMET\b|\bE_T\^\{?miss", "Higgs boson mass / \\ptmiss"),
    ("W19", "text", r"(?<!in )(?<!of )\bdata (?:is|was|has)\b", "data are plural"),
    ("W20", "text", r"\bin the CMS\b(?! (?:detector|experiment|Collaboration))", "'in CMS'"),
    ("S1", "text", r"(?<![\\A-Za-z])(?:W|Z|H)(?:[+-])? bosons?\b", "bare particle letter: \\PW / \\PZ / \\PH boson"),
    ("S1", "math", r"\\mu(?![a-zA-Z])|\\mathrm\{(?:H|W|Z|A)\b|\be\\mu|\\gamma(?![a-zA-Z])", "raw symbol in math: use pennames"),
    ("S2", "text", r"\\P[A-Za-z]+(?:\{\})?\s*\\P[A-Za-z]+", "two or more pennames outside math"),
    ("S6", "raw", r"N_\{?(?:\\text\{|\\mathrm\{)?(?:jets?|b|j|bjets?)\}?\}?(?![a-zA-Z])", "use \\Nj / \\Nb"),
    ("S6", "math", r"_\{?(?:sig|bkg|obs|exp|stat|syst|tot|miss|eff|fake|data|MC|inj|err)\b", "word subscript: use \\text{}"),
    ("S7", "raw", r"(?<![\$\w])CP(?=-odd|-even| violation| symmetry)", "$CP$ in math italics"),
    ("S8", "raw", r"\\mathcal\{B\}\([^$]*?\)\s*\\times\s*\\mathcal\{B\}|\bBR\(", "branching fraction product: no \\times; \\mathcal{B}"),
    ("S14", "raw", r"\\P(?:gm|gg|gn|gt|gp)\b|\\PT\b", "one penname form: \\PGm, \\PGg, \\PGn, \\PGt; \\pt"),
    ("N9", "math", r"(?<![<>!])=\s*-?\d+\.\d", "'=' with a real number: use a strict inequality or words"),
    ("S12", "math", r"\\frac\b", "inline \\frac: use /"),
    ("N1", "text", r"(?<![\\A-Za-z0-9_])(?:GeV|TeV|MeV|fb\^\{?-1\}?|pb\^\{?-1\}?)\b", "unit without macro (\\GeV, \\TeV, \\fbinv)"),
    ("N1", "raw", r"GeV/c|\\GeVc\b", "natural units: GeV"),
    ("N4", "raw", r"\d,\d{3}\b", "decimal comma or comma digit grouping: use \\, for >= 5 digits"),
    ("N5", "raw", r"\\cdot\s*10\^", "scientific notation with \\times"),
    ("N6", "raw", r"\d\s+\\%", "no space before %"),
    ("N6", "raw", r"\d\\%\s*--\s*\d", "'2--3%', not '2%--3%'"),
    ("N6", "text", r"\bbetween [\d.]+\s*--|ranging from [\d.]+\s*--", "'from 30 to 40%', not 'between 30--40%'"),
    ("N7", "text", r"\d\s+--\s*\d|\d\s*--\s+\d", "en dash range without spaces"),
    ("N7", "text", r"(?<![\w.\-/:])\d+(?:\.\d+)?-\d+(?:\.\d+)?(?![\w.\-/])", "range with a hyphen: use --"),
    ("N8", "math", r"^\s*(?:<|>|\\approx|\\sim|\\lesssim|\\gtrsim|\\leq|\\geq)\s*[\d.]", "unary operator: ${<}5$"),
    ("N9", "math", r"\\(?:leq|geq|le|ge|leqslant|geqslant)\b|<=|>=", "\\leq/\\geq only for integer multiplicities"),
    ("D1", "text", r"\bRun[23]\b|\bRun\s+[23]\b", "write Run~2 / Run~3"),
    ("D3", "text", r"(?<![\\{])\b(?:MadGraph5?_aMC@NLO|MadGraph|POWHEG|Powheg|PYTHIA|Pythia|Geant4|GEANT4)\b",
     "generator macro (\\MGvATNLO, \\POWHEG, \\PYTHIA, \\GEANTfour)"),
    ("D3", "raw", r"(?<!textsc\{)(?<![\w/\\])(?:Combine|ParticleNet|CombineHarvester|DeepJet|UParT|Top\+\+)(?![\w}])",
     "program name in \\textsc{} with a citation at first use"),
    ("R1", "raw", r"(?:^|[.!?]\s+)Fig\.~?\\ref|(?:^|[.!?]\s+)Eq\.~?\\(?:eq)?ref", "sentence start: Figure / Equation"),
    ("R1", "raw", r"[a-z,;(]\s+(?:Figure|Equation)~?\\ref", "mid-sentence: Fig. / Eq."),
    ("R1", "raw", r"\b(?:Tab|Tabs|Sec|Secs|Sect|App)\.", "Table / Section / Appendix in full"),
    ("R2", "raw", r"\b(?:figure|table|section|appendix|equation)s?~?\\ref", "capitalize with a number"),
    ("R3", "raw", r"(?:Fig\.|Figs\.|Figure|Figures|Table|Tables|Section|Sections|Appendix|Eq\.|Eqs\.|Ref\.|Refs\.)"
                  r"\s+\\(?:ref|cite|eqref)", "use ~ before the reference"),
    ("R3", "raw", r"[a-z,]\s\\cite\{", "use ~\\cite"),
    ("R4", "text", r"\((?:top|bottom)(?: left| right| row| panel)?\)|\b(?:top|bottom) (?:panels?|rows?|plots?|left|right)\b",
     "panels: upper / lower"),
    ("B1", "line", r"\\begin\{tabular\*?\}(?:\{[^}]*\})?\{[^}]*\|", "vertical rules in tabular"),
    ("B1", "line", r"\\hline\s*\\hline", "double \\hline: a single rule between header and body"),
    ("L1", "raw", r"[^\x00-\x7F]", "non-ASCII character"),
    ("L3", "raw", r"\S.*(?<!\\)%%?\s*src", "end-of-line provenance comment: make it a whole line above"),
]

NOISE = re.compile(r"\\(?:label|ref|eqref|cite|citep|citet|texttt|url|href|includegraphics|input|hypersetup|"
                   r"begin|end|newcommand|renewcommand)(?:\[[^\]]*\])?\{[^{}]*\}")


def comment_free(line):
    if line.lstrip().startswith("%"):
        return ""
    return re.split(r"(?<!\\)%", line, maxsplit=1)[0]


def active_files(an):
    main = next(an.glob("AN-*.tex"))
    out = [(main, "abstract")]
    for f in re.findall(r"^\s*\\input\{([^}]+)\}", main.read_text(), re.M):
        if f == "macros":
            continue
        p = an / (f if f.endswith(".tex") else f + ".tex")
        if p.exists():
            out.append((p, "body"))
    return out


def abstract_lines(main):
    src = main.read_text().split("\n")
    out, inside = [], False
    for i, ln in enumerate(src, 1):
        if ln.startswith("\\abstract{"):
            inside = True
            continue
        if inside and ln.strip() == "}":
            break
        if inside:
            out.append((i, ln))
    return out


def scan(path, lines, ids, rel):
    hits = []
    env = []
    for n, raw in lines:
        line = comment_free(raw)
        if "L3" in ids or not ids:
            m = re.search(r"\S.*(?<!\\)%%?\s*src", raw)
            if m and not raw.lstrip().startswith("%"):
                hits.append((rel, n, "L3", "end-of-line provenance comment", raw.strip()[:120]))
        if not line.strip():
            continue
        for b in re.findall(r"\\begin\{(figure\*?|table\*?|sidewaystable\*?|tabular\*?)\}", line):
            env.append(b.rstrip("*").replace("sideways", ""))
        if "table" in env and re.search(r"\\caption\{", line):
            hits.append((rel, n, "C1", "table caption: \\topcaption above the tabular", line.strip()[:120]))
        if "figure" in env and re.search(r"\\topcaption\{", line):
            hits.append((rel, n, "C1", "figure caption: \\caption below the figure", line.strip()[:120]))
        for e in re.findall(r"\\end\{(figure\*?|table\*?|sidewaystable\*?|tabular\*?)\}", line):
            e = e.rstrip("*").replace("sideways", "")
            if e in env:
                env.remove(e)
        clean = NOISE.sub(" ", line)
        maths = re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", clean)
        text = re.sub(r"(?<!\\)\$.+?(?<!\\)\$", " MATH ", clean)
        in_tab = "&" in line or "tabular" in env
        for cid, scope, pat, msg in CHECKS:
            if ids and not any(cid == i or cid.startswith(i) and not i[-1].isdigit() for i in ids):
                continue
            if cid == "L3":
                continue
            if cid == "T8" and in_tab:
                continue
            targets = {"text": [text], "raw": [clean], "math": maths, "line": [line]}[scope]
            for t in targets:
                for m in re.finditer(pat, t):
                    s = max(0, m.start() - 40)
                    hits.append((rel, n, cid, msg, f"<{m.group(0).strip()}> " + ("..." if s else "")
                                 + t[s:m.end() + 40].strip()))
                    break
    return hits


def figure_refs(files, an):
    labels, refs = {}, set()
    for p, _ in files:
        for n, ln in enumerate(p.read_text().split("\n"), 1):
            ln = comment_free(ln)
            for l in re.findall(r"\\label\{((?:fig|tab):[^}]+)\}", ln):
                labels[l] = (str(p.relative_to(an)), n)
            for r in re.findall(r"\\(?:ref|cref|Cref)\{([^}]+)\}", ln):
                refs.update(x.strip() for x in r.split(","))
    return [(f, n, "F6", "figure / table never referenced in the text", l)
            for l, (f, n) in sorted(labels.items()) if l not in refs]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*")
    ap.add_argument("--an-dir", default=None)
    ap.add_argument("--ids", default="", help="comma-separated IDs or groups (T,W,N9)")
    ap.add_argument("--summary", action="store_true", help="counts only")
    a = ap.parse_args()
    an = Path(a.an_dir) if a.an_dir else Path(__file__).resolve().parents[4] / "docs" / "AN-26-267"
    ids = [i.strip() for i in a.ids.split(",") if i.strip()]
    allf = active_files(an)
    if a.files:
        sel = []
        for f in a.files:
            p = Path(f) if Path(f).is_absolute() else (an / f)
            if not p.exists():
                p = Path(f).resolve()
            p = p.resolve()
            sel.append((p, "abstract" if p.name.startswith("AN-") else "body"))
    else:
        sel = allf
    hits = []
    for p, kind in sel:
        try:
            rel = str(p.resolve().relative_to(an.resolve()))
        except ValueError:
            rel = str(p)
        lines = abstract_lines(p) if kind == "abstract" else list(enumerate(p.read_text().split("\n"), 1))
        hits += scan(p, lines, ids, rel)
    if not a.files and (not ids or any(i.startswith("F") for i in ids)):
        hits += figure_refs(allf, an)
    if not a.summary:
        for f, n, cid, msg, snip in hits:
            print(f"{f}:{n} [{cid}] {msg} | {snip}")
    c = Counter(h[2] for h in hits)
    print(f"\n{len(hits)} candidates: " + ", ".join(f"{k} {v}" for k, v in sorted(c.items(),
          key=lambda x: (x[0][0], int(re.sub(r'\D', '', x[0]) or 0)))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
