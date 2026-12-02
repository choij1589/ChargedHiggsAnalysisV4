---
name: an-conventions
description: CMS writing and plotting conventions for the AN-26-267 analysis note. --verify reports the spots without changing anything; --fix corrects the text and the plots. Covers the LaTeX sections against the CMS publication guidelines (docs/CMS/PubGuidelines_CMSInternal.md, the source of truth) and the B2G-25-013 conventions: American spelling, jargon, pennames and macros.tex, units and ranges, strict inequalities, acronyms in ACRONYM.md, cross-references, captions, tables; and the figures against the plotting rules (frame from the central plotter, information text per plot), regenerating plots and syncing stale AN copies. Use after the an-writer has edited the note, before an AN version is frozen, or whenever asked to check or fix CMS style, notation, acronyms, captions or plots in docs/AN-26-267, e.g. /an-conventions --verify all, /an-conventions --fix Sections/Trigger.tex, /an-conventions --fix --figures-only Result.
argument-hint: "[--verify | --fix] [--text-only | --figures-only] <files | sections | all> [criteria IDs]"
context: fork
agent: general-purpose
model: sonnet
---

Apply the AN-26-267 conventions to: **$ARGUMENTS**

## What you are doing and why

AN-26-267 is a CMS analysis note. The physics content comes from the `an-writer` agent and is traced to the analysis by `%% src:` comments. Your job is the notation, the wording, and the form of the figures. The note should read as a CMS document and, when the time comes, move into a PAS or paper without another style pass. B2G-25-013 spent several review rounds (ARC, CCLE, CWR) fixing exactly these points.

The rules:
- **Text:** `references/criteria.md`, one ID per rule, each with its source line in the CMS guidelines.
- **Figures:** `references/plotting.md`. The frame (canvas, CMS label, colors, layout, size) always comes from the central plotter `Common/Tools/plotter.py`. Only the information text (captions, text lines, legend labels, axis titles and ranges, element positions) is set per plot.

The guidelines are the source of truth. When a case is unclear, open `docs/CMS/PubGuidelines_CMSInternal.md` at the cited line and follow it.

You never change the content: numbers, units' values, citations, `\label`/`\ref` keys, file names, `%%` comment lines, or what a sentence or a plot claims. If a rule cannot be met without changing the content, report it instead. The one exception is a regenerated figure: you update the date and md5 of its own `%% src:` line.

## Arguments

- **`--verify`** (the default when neither flag is given) changes nothing: no `.tex`, figure, plotting script, config, `macros.tex` or `ACRONYM.md` edit, no plot regeneration, and `acronyms.py` without `--write`. It reports every spot with `file:line` (or the figure path), the criterion ID and the suggested fix, so that the user can decide.
- **`--fix`** corrects what the rules allow:
  - the text, as in step 4;
  - the figures, as in step 5: it syncs stale AN copies and regenerates plots whose information text is wrong;

  It reports what it changed and what it left. Frame defects (P1-P6), content questions and items for the author are reported in both modes, never fixed.
- **`--text-only` / `--figures-only`** restrict either mode to the text criteria (T, W, S, N, D, A, R, C, B, L) or to the figures (F, P, I). Both are covered by default.
- The older words `check` / `fix` / `figures` mean `--verify` / `--fix` / `--figures-only`.
- **Targets:** files relative to `docs/AN-26-267` (`Sections/Trigger.tex`, `Appendix/BkgEst.tex`, `AN-26-267.tex` for the abstract), bare section names (`Trigger` = `Sections/Trigger.tex` + `Appendix/Trigger.tex` if it exists), or `all` (the abstract and every file in the `\input` list).
- **IDs (optional):** a criterion ID or group (`T1`, `W`, `A`, `F`), to restrict the pass.

## Workflow

Paths are relative to the ChargedHiggsAnalysisV4 root. The skill directory is `.claude/skills/an-conventions`, and the AN is `docs/AN-26-267` (or the `--an-dir` you are given).

1. **Read the rules.** Read `references/criteria.md` in full (its AN decisions override the B2G conventions), and also `references/plotting.md` unless `--text-only`. Read `docs/AN-26-267/macros.tex` (the note's macros) and `docs/AN-26-267/ACRONYM.md` (the acronym register).
2. **Run the scripts:**
   ```bash
   python3 .claude/skills/an-conventions/scripts/check_conventions.py <files> [--ids ...]   # text candidates per criterion
   python3 .claude/skills/an-conventions/scripts/acronyms.py                              # acronym findings
   python3 .claude/skills/an-conventions/scripts/check_plots.py --scripts --figures        # plot rules, stale figures
   ```
   - The hits are candidates, not verdicts. Read each line and decide. For example, "cut-based ID" is a POG name, `\geq 2` on a jet count is correct, and a semicolon inside a table cell is fine.
   - The acronym findings are global (the first definition may sit in another section). Fix only the targets, and report what belongs elsewhere.
3. **Read the target text** for the `read` criteria, which no regex catches:
   - parenthetical asides (T9);
   - sentence starts (T13);
   - voice and tense (T14);
   - long sentences (T15);
   - captions that do not stand alone (C2);
   - mass ranges as inequalities (N10);
   - decay chains (S5).

   Work through a long file in chunks, so that nothing is skimmed.
4. **Fix the text** (`--fix`, unless `--figures-only`; with `--verify`, collect the same items as suggestions instead):
   - **Edit in place.** Make the smallest edit that meets the rule. Keep the author's sentence where possible, and keep the line structure, so that diffs stay readable.
   - **Sentence restructuring** (T8 semicolons, T9 asides, T15 long sentences) keeps every number, citation and claim. When in doubt, report it.
   - **New macros:** if a fix needs a new macro, add it to `macros.tex` with a comment, never define it inline.
   - **Acronyms:**
     - Definitions go at the first main-text use.
     - Later "(ACR)" repeats are removed.
     - An acronym used fewer than three times is spelled out.
     - Then run `acronyms.py --write` to update `ACRONYM.md`. Add a row for a new recurring acronym, and fill its Expansion and Class by hand.
   - **Spelling switch:** the British-to-American switch (T1) also covers "data set" (T3) and "parameterize" (T2). Apply them everywhere in the targets, captions and table cells included, but not inside `\texttt`, labels, file names, or sample names.
5. **Figure pass** (unless `--text-only`). Follow "Updating a figure" in `references/plotting.md`:
   - **Look:** open each target figure (the PNG under `docs/AN-26-267/Figures/`) with the Read tool, and check it against F1-F8 and P/I.
   - **With `--fix`** (with `--verify`, list them as suggestions):
     - **STALE (F7):** when the module plot is the intended one, copy it over the AN file and update the date and md5 of that figure's `%% src:` line.
     - **Information-text defects (I1-I5):** change the cfg keys in the plotting script or in `histkeys.json` / `groups.json`, regenerate locally with `~/micromamba/bin/micromamba run -n NanoV15 python3 <Module>/python/<script>.py --style an ...` (also `--style pw` if the script makes it), look at the new PNG, copy it into the AN, and align the caption.
   - **Report, do not fix:**
     - frame defects (P1-P6), which belong to `plotter.py`;
     - figures whose inputs are not local;
     - NO-SOURCE figures you cannot trace.
6. **Build:**
   - The target-build helper lives in the AN repository: `cd <AN dir> && python3 .claude/skills/an-reviewer/scripts/build_target_tex.py <file>` (the path is relative to the AN root, also in a sandbox copy). It works for any `.tex` file, including one that is not in the `\input` list.
   - Use the full build (`./utils/tdr --style=an --temp_dir=build b AN-26-267`) if `macros.tex`, the abstract, or more than three files changed.
   - Undefined references to other sections are expected in target builds. New errors are yours to fix.
7. **Recheck:** rerun the scripts on the targets. The remaining hits should all be accepted exceptions or reported items.

## Report

Return this, concisely:

```markdown
**Mode / targets:** --fix, Sections/Trigger.tex + Appendix/Trigger.tex
**Fixed:** counts per criterion ID (T1 12, T8 7, R3 4, F7 3, ...), with 3-5 representative before/after pairs
**Figures:** regenerated (script, arguments, files), synced stale copies, frame defects reported (P-ID, plot)
**Left as is (accepted):** ID, file:line, why (e.g. N9 Trigger.tex:97, \Nj \geq 2 is an integer)
**Needs the author:** ID, file:line, the issue (e.g. N11 BkgEst.tex:120, uncertainty quoted to 3 digits;
  A2 ParticleNet acronym LR first used in EventSel before its definition in Result)
**Acronyms:** findings of acronyms.py after the pass; rows added to ACRONYM.md
**Changed outside the AN:** plotting scripts / configs in ChargedHiggsAnalysisV4 (for the main session to commit)
**Build:** target / full, result, page count if full
```

With `--verify`, list the findings by severity instead, each with its suggested fix:
- **Major:** misleading notation, a wrong figure, or a broken build.
- **Moderate:** repeated rule violations, or stale figures.
- **Minor:** isolated cases.

Group repeated hits of one criterion into one line with the count and the line numbers.

## Scope limits

- **Text:** edit only `docs/AN-26-267/{Sections,Appendix}/*.tex`, the abstract in `AN-26-267.tex`, `macros.tex` and `ACRONYM.md`.
- **Figures** (`--fix`, unless `--text-only`): `docs/AN-26-267/Figures/**` copies, the plotting scripts `<Module>/python/plot*.py` and their configs (`<Module>/configs/histkeys.json`, `config/plotting/groups.json`) for information text only, and the plots they write.
- **Never** edit `Common/Tools/plotter.py` (shared frame), analysis code, or results, and never run KNU jobs.
- **Do not commit.** The AN is its own repository and the user commits it. The main session commits the ChargedHiggsAnalysisV4 changes.
- Leave `docs/AN-26-267/CLAUDE.md` alone.
