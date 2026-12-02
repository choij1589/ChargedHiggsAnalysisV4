#!/usr/bin/env python3
"""Plot rules of references/plotting.md: scripts that override the central plotter's frame, and AN figures out of sync.

  python3 check_plots.py [--scripts] [--figures] [--an-dir DIR]

--scripts (default when neither is given): every tracked <Module>/python/*plot*.py (Common/Tools excluded) is
  scanned for frame overrides: own canvases or pads (P1), label / header / iPos text (P2), canvas size, margins,
  fonts and text sizes (P3), colors that are not in plotter.py or config/plotting/groups.json, and ROOT color
  constants (P4), output not written by plotter / common save helpers (P6). Hits are candidates: read the line.
--figures: every \\includegraphics of the active AN files is matched to the module plot with the same path tail
  (Figures/<Section>/2024/<tail> vs <Module>/plots/AN/2024/**/<tail>, then the file name alone):
  SYNC (identical), STALE (a candidate exists, none identical), NO-SOURCE (no module plot with that name),
  MISSING (the AN file itself is missing).
"""
import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

FRAME = [
    ("P1", r"\bTCanvas\b|\bTPad\b|cmsCanvas|cmsDiCanvas|matplotlib|plt\.(?:figure|subplots)", "own canvas / pad"),
    ("P2", r"SetCmsText|SetExtraText|SetLumi|cmsText\b|extraText\b|lumi_sqrtS|iPos\s*=|Preliminary", "label / header"),
    ("P3", r"SetCanvasSize|SetWindowSize|Set(?:Left|Right|Top|Bottom)?Margin|SetTextSize|SetLabelSize|SetTitleSize|"
           r"SetTitleOffset|SetTickLength|SetMarkerSize|gStyle\.", "size / margins / fonts"),
    ("P4", r"ROOT\.k(?:Red|Blue|Green|Black|White|Gray|Grey|Orange|Magenta|Cyan|Yellow|Violet|Pink|Azure|Teal|Spring)\b",
     "ROOT color constant"),
    ("P6", r"\.SaveAs\(|\.Print\(|savefig\(", "output not through plotter.save"),
]


def md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


def known_colors():
    txt = (ROOT / "Common/Tools/plotter.py").read_text() + (ROOT / "config/plotting/groups.json").read_text()
    return {h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}", txt)}


def scripts():
    files = subprocess.run(["git", "ls-files", "--recurse-submodules"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    files = [f for f in files if re.search(r"/python/[^/]*plot[^/]*\.py$", f) and not f.startswith("Common/Tools")
             and (ROOT / f).exists()]
    known, hits = known_colors(), []
    for f in files:
        for n, ln in enumerate((ROOT / f).read_text().split("\n"), 1):
            code = ln.split("#", 1)[0] if not re.search(r"['\"]#[0-9a-fA-F]{6}", ln) else ln
            if ln.lstrip().startswith("#"):
                continue
            for cid, pat, msg in FRAME:
                if re.search(pat, code):
                    hits.append((f, n, cid, msg, ln.strip()[:110]))
            for h in re.findall(r"#[0-9a-fA-F]{6}", ln):
                if h.lower() not in known:
                    hits.append((f, n, "P4", f"color {h} not in plotter.py / groups.json", ln.strip()[:110]))
    print(f"{len(files)} plotting scripts")
    for h in hits:
        print(f"{h[0]}:{h[1]} [{h[2]}] {h[3]} | {h[4]}")
    print(f"{len(hits)} frame-override candidates")


def figures(an=None):
    an = Path(an) if an else ROOT / "docs/AN-26-267"
    main = next(an.glob("AN-*.tex"))
    srcs = [an / (f if f.endswith(".tex") else f + ".tex")
            for f in re.findall(r"^\s*\\input\{([^}]+)\}", main.read_text(), re.M) if f != "macros"]
    pool = {}
    for p in ROOT.glob("*/plots/AN/2024/**/*"):
        if p.is_file():
            pool.setdefault(p.name, []).append(p)
    stats = {}
    for s in srcs:
        if not s.exists():
            continue
        for n, ln in enumerate(s.read_text().split("\n"), 1):
            if ln.lstrip().startswith("%"):
                continue
            for g in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", ln):
                fig = an / g
                if not fig.exists():
                    for ext in (".png", ".pdf"):
                        if (an / (g + ext)).exists():
                            fig = an / (g + ext)
                if not fig.exists():
                    st, info = "MISSING", ""
                else:
                    m = re.match(r"Figures/[^/]+/2024/(.+)", g)
                    tail = m.group(1) if m else fig.name
                    cands = [p for p in pool.get(fig.name, []) if str(p).endswith(tail)] or pool.get(fig.name, [])
                    if not cands:
                        st, info = "NO-SOURCE", ""
                    else:
                        h = md5(fig)
                        same = [p for p in cands if md5(p) == h]
                        st = "SYNC" if same else "STALE"
                        best = (same or sorted(cands, key=lambda p: -p.stat().st_mtime))[0]
                        info = str(best.relative_to(ROOT)) + ("" if same else f" ({len(cands)} candidate(s))")
                stats[st] = stats.get(st, 0) + 1
                if st != "SYNC":
                    print(f"{s.relative_to(an)}:{n} [{st}] {g} {info}")
    print("figures: " + ", ".join(f"{k} {v}" for k, v in sorted(stats.items())))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scripts", action="store_true")
    ap.add_argument("--figures", action="store_true")
    ap.add_argument("--an-dir", default=None, help="AN root (default docs/AN-26-267); module plots are always read from the repository")
    a = ap.parse_args()
    if a.scripts or not a.figures:
        scripts()
    if a.figures:
        figures(a.an_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
