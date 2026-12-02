# AN-26-267 convention criteria

Each criterion has an ID, the rule, how it is checked, what to do, and its source.

- **Check:** `auto` is flagged by `scripts/check_conventions.py` (or `acronyms.py`) and then confirmed by reading the line. `read` is checked by reading the text.
- **Action:** `fix` means edit it with `--fix` (with `--verify`, list it as a suggested fix). `report` means list it but do not edit in either mode, because it needs the author or the analysis.

**Sources**
- **[PG Lnnn]** `ChargedHiggsAnalysisV4/docs/CMS/PubGuidelines_CMSInternal.md`, line nnn. This is the source of truth.
- **[B2G]** a convention B2G-25-013 converged on (`~/Sync/Documents/Paper/B2G-25-013/docs/ANStyleGuide.md`) where the guidelines leave a choice or say nothing.
- **[AN]** a decision for this note (user).

**Precedence:** [AN] first, then [PG], then [B2G]. Where [B2G] is stricter than [PG] (no semicolons, no parenthetical asides), the stricter rule applies, because it does not contradict [PG]. Open the guideline at the cited line whenever a case is not clear-cut, and follow it.

**AN decisions (user, 2026-12-02)**

| | |
|---|---|
| AN-1 | American English, with the B2G choices (see T1). This replaces the British convention of the AN's earlier `CLAUDE.md`. |
| AN-2 | Data eras (2024, 2024C--I, 2022--2023) and "Run 2" / "Run 3" may be named in the text. This relaxes [B2G] §1.5. |
| AN-3 | Figure labels stay "CMS Work in progress" ("CMS Simulation Work in progress" without data), as made by `plotter.py --style an`. Never "Preliminary" or bare "CMS". |
| AN-4 | Figures are the PNG files of `plotter.py --style an`. The paper rule (vector PDF, embedded fonts, [PG L556]) is not applied to the AN. The frame (canvas, label, colors, layout, size) is always the central plotter's; only the information text is set per plot (`references/plotting.md`, user 2026-12-02). |
| AN-5 | Particle and symbol macros live in `macros.tex` (input by the preamble), acronyms in `ACRONYM.md`. |

**Never touched by a convention fix:**
- numbers, units' values, citations, `\label`/`\ref` keys, file names;
- `%%` comment lines (`%% src:`, `%% TODO:`);
- the physics statement of a sentence.

A convention fix changes wording and notation only. If a rule cannot be met without changing the content, report it.

---

## T: Language and spelling

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| T1 | **American spelling, consistently:** color, center, flavor, behavior, modeled / modeling, labeled, totaling, analyze, fiber, meter. Use the -ize forms: normalize, minimize, optimize, parameterize. Keep proper names as they are (International Centre for Theoretical Physics). | auto | fix | PG L69, [AN-1] |
| T2 | **"parameterize / parameterization"** is the single form (B2G choice; PG allows either but asks for one). | auto | fix | PG L75, [B2G] |
| T3 | **"data set"**, two words, is the single form, including "primary data set". | auto | fix | PG L406-L407 (one form per paper), [B2G] |
| T4 | **No hyphen after "non":** nonprompt, nonresonant, nonzero, nonclosure, nonuniform. Keep the hyphen before an acronym or capital: non-QCD. | auto | fix | PG L155 |
| T5 | **Single words:** pileup, dimuon, dilepton, diboson, multijet, endcap, misidentified, reweighted, subleading, pseudorapidity. | auto | fix | PG L112 |
| T6 | **Hyphenation.** No hyphen in noun-noun compounds ("jet energy scale", "b tagging efficiency", "cross section measurement"). Hyphen in compound adjectives before a noun ("b-tagged jet", "data-taking period", "next-to-leading-order calculation" but "calculated at NLO", "signal-to-background ratio", "nonprompt-lepton background"). Use a suspended hyphen: "charged- and neutral-particle". | read | fix | PG L109-L164 |
| T7 | **Serial comma** in lists of three or more. | read | fix | PG L96 |
| T8 | **No semicolons in prose.** Use a period, a comma, "while" or "and". Semicolons stay in TeX code and in table cells that list items. | auto | fix | [B2G], stricter than PG L99 |
| T9 | **No parenthetical asides in prose.** Parentheses stay only for: acronym definitions, mass points `$(\mHc, \mA) = (130, 90)\GeV$`, panel words (left), units in table headers, "13 (13.6)\TeV" pairs, equation and reference numbers. | read | fix | [B2G] |
| T10 | **`\ie,` `\eg,` `\etal`:** use the macros, not italic, with no comma before et al. | auto | fix | PG L101 |
| T11 | **"which" vs "that":** commas around nonrestrictive "which" clauses, "that" with no commas. | read | fix | PG L187 |
| T12 | **No contractions, no footnotes, no emphasis with italics** (`\emph`, `\textit` in prose). | auto | fix (footnote: fold into the text) | PG L475, L573, L58 |
| T13 | **Never start a sentence with a symbol, a number in digits, or an acronym:** "The CMS detector", "The \pt of". | read | fix | PG L174, L210 |
| T14 | **Voice and tense.** Mix active and passive voice in the present tense. Use the past tense for data taking ("were collected"). The abstract is passive voice and present tense. | read | fix | PG L89-L91 |
| T15 | **Split long sentences.** Over about 40 words, or more than two clauses, is a candidate. | read | fix | [B2G] |
| T16 | **Define a term before its first use, in one place only.** Examples: prompt / nonprompt, tight / loose, the region names. | read | report | [B2G] |
| T17 | **Match orders in a paragraph:** a list given in one order is described in that order afterward. | read | fix | [B2G] |

## W: Word usage and jargon

| ID | Avoid | Write | Check | Action | Source |
|---|---|---|---|---|---|
| W1 | cut, cuts, cut on | selection criteria, requirement, require. Keep POG names such as "cut-based ID" | auto | fix | PG L428 |
| W2 | fake lepton, fake rate | nonprompt lepton, misidentification rate | auto | fix | PG L413 |
| W3 | data-driven | "from data", "based on control samples in data" | auto | fix | [B2G] |
| W4 | Monte Carlo events / samples | simulated events / samples. MC is fine for the method | auto | fix | PG L422 |
| W5 | systematics | systematic uncertainties | auto | fix | PG L451 |
| W6 | statistics (sample size), low statistics | the size of the sample, statistical precision | auto | report | PG L445 |
| W7 | error (meaning uncertainty) | uncertainty. Keep "error bars", fit "errors" of software output names | auto | fix | PG L469 |
| W8 | uncertainty on | uncertainty in | auto | fix | PG L466 |
| W9 | discriminator | discriminant | auto | fix | PG L410 |
| W10 | associated to | associated with, assigned to | auto | fix | PG L205 |
| W11 | allows to do | allows X to be done | auto | fix | PG L177 |
| W12 | due to (adverbial) | because of | auto | report (confirm the use) | PG L180 |
| W13 | very good / excellent / perfect agreement | agreement, good agreement, quantified | auto | fix | PG L378 |
| W14 | a 95% CL | 95% CL, the 95% CL | auto | fix | PG L490 |
| W15 | bkg, Others (legend, text) | background, Other | auto | fix | [B2G] |
| W16 | as a function of (several curves) | as functions of | read | fix | [B2G] |
| W17 | antitop quark | top antiquark | auto | fix | PG L385 |
| W18 | Higgs mass, missing transverse energy, MET | Higgs boson mass, missing transverse momentum (\ptmiss) | auto | fix | PG L416, L338 |
| W19 | the data is | the data are | auto | fix | PG L404 |
| W20 | in the CMS | in CMS. Use "at the CERN LHC" at the first body mention | auto | fix | PG L172, L268 |
| W21 | particle names as adjectives | "\PW boson decay", "\PZ boson enriched" | read | fix | PG L425 |

## S: Symbols, particles, macros

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| S1 | **Pennames everywhere, in text and in math:** `\PW`, `\PZ`, `\PQt`, `\PQb`, `\PGm`, `\Pe`, `\PGg`, `\Pell`. Never a bare W, Z, μ, or `$\mu$`, `\mathrm{H}`. | auto | fix | PG L294 |
| S2 | **One penname may stand in text mode. Two or more go in math:** `$\PGm\PGm\PGm$`, `$\Pp\Pp$`. | auto | fix | PG L294 |
| S3 | **Charge suffixes and primes:** `\PGmp`, `\PWp`, `\PHpm`; primes in math, `$\PQq^\prime$`. | read | fix | PG L296 |
| S4 | **Macros of `macros.tex`.** Use `\PHc` after the charge-conjugation sentence and `\PHpm` before it. Also `\PA`, `\mHc`, `\mA`, `\mZ`, `\mW`, `\mt`, `\mmumu` (= m(μ⁺μ⁻), as on the figure axes), `\sigmumu`, `\Nj`, `\Nb`. Define a new particle or symbol in `macros.tex`, never inline. | auto | fix (new macro: add it to macros.tex) | PG L305, L314, [AN-5] |
| S5 | **Decay chains use the single-charge form:** `\PQt \to \PHc\PQb`, `\PHc \to \PWp\PA`. | read | fix | [B2G] |
| S6 | **Word-like subscripts are roman with `\text`:** `N_\text{j}`, `\sigma_\text{sig}`, `\mathcal{B}_\text{sig}`, `\text{LR}_\text{modified}`. Index subscripts stay italic. | auto | fix | PG L292 |
| S7 | **$CP$ in math italics:** `$CP$`-odd. | auto | fix | PG L292, [B2G] |
| S8 | **Branching fractions `\mathcal{B}`; products without ×:** `\mathcal{B}(\PQt \to \PHc\PQb)\,\mathcal{B}(\PHc \to \PWp\PA)`. | auto | fix | PG L336, L229 |
| S9 | **σ is never alone** for a standard deviation ("2.3 standard deviations"). Every cross section has a subscript. | read | fix | PG L322-L324 |
| S10 | **`\ptvecmiss` / `\ptmiss`,** introduced once ("... is referred to as \ptmiss"). | read | fix | PG L338-L342 |
| S11 | **Do not define** \pt, η, φ, √s, or the coordinate system. Cite the detector paper. | read | fix | PG L328, L370 |
| S12 | **No inline `\frac`.** Use `/`. | auto | fix | PG L348 |
| S13 | **μ for the signal strength is not mixed with μ the muon.** The note uses r. | read | report | PG L326 |
| S14 | **One form per macro family:** `\PGm`, `\PGg`, `\PGn`, `\PGt` (not `\Pgm`, `\Pgg`), and `\pt` (not `\PT`). | auto | fix | PG L294, L296 |

## N: Numbers, units, ranges, uncertainties

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| N1 | **Unit macros:** `\GeV`, `\TeV`, `\MeV`, `\fbinv`, `\pbinv`, `\unit{fb}`. Use `\GeVns` in headers and axis titles without a number. Never "GeV/c". | auto | fix | PG L222, L352, L354 |
| N2 | **A unit combined with a symbol is written once:** `$\mHc - 5\GeV$`, not `($\mHc - 5$)\GeV`. | read | fix | [B2G] |
| N3 | **Integers up to ten in words,** except with units, in arithmetic, or for numbered items. | read | fix | PG L210 |
| N4 | **Decimal point.** Group digits with `\,` only for five or more digits. | auto | fix | PG L224 |
| N5 | **Scientific notation `\times 10^{-6}`,** not `\cdot`. | auto | fix | PG L229 |
| N6 | **Percentages:** `5\%` with no space; `$(94.3 \pm 1.3)\%$`; "2--3\%", not "2\%--3\%"; "ranging from 30 to 40\%", never "between 30--40\%". | auto | fix | PG L231-L247 |
| N7 | **Ranges:** en dash `--` with no spaces (`5--10`, `2016--2018`). The unit is written once: `$5 < \mA < 10\GeV$`. Symmetric ranges are `$\abs{\eta} < 2.4$`. No padded zeros on range edges (`0.9`, not `0.90`); measured values keep their significant zeros. | auto | fix | PG L161, L243, L245, L362 |
| N8 | **Unary operators take braces:** `${\approx}4\%$`, `${>}60\GeV$`. | auto | fix | PG L239, L344 |
| N9 | **Strict inequalities for continuous variables:** `$10 < \pt < 20\GeV$`. `\geq` / `\leq` only for integer multiplicities (`$\Nj \geq 2$`). Use "=" only with integers. A real-valued setting is said in words or with its symbol: "a distance parameter of 0.4", "$\Delta R < 0.3$". | auto | fix (when the variable is continuous) | PG L241 |
| N10 | **Mass hypotheses are scan points, so give their ranges in words:** "\mA from 15 to 125\GeV", "three \mA ranges with boundaries at 80 and 100\GeV". | read | fix | [B2G] |
| N11 | **At most two significant digits on uncertainties;** the central value matches. A negligible component is said in words. Labels are "(stat)" and "(syst)". Long validation tables may carry more digits if the caption says so. | read | report (numbers belong to the analysis) | PG L252-L263 |
| N12 | **Count units:** "4.1 ± 1.3 events". | read | fix | PG L362 |
| N13 | **Integrated luminosity** with `\fbinv`, the value used by the note (109.8\fbinv). Do not give a per-era breakdown where the total suffices. | read | report | [B2G] |

## D: Data sets, eras, software

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| D1 | **Eras and runs may be named** [AN-2]. Write "Run~2" and "Run~3" (a space, no "Run2"), "2024", "2024C--I". Use one term per meaning: "data-taking year" (2024), "data-taking period" (13 or 13.6\TeV), "data set". | auto | fix | [AN-2], [B2G] |
| D2 | **Correlations** are stated as "correlated across ...", "uncorrelated between ...", "evaluated per data-taking year". | read | fix | [B2G] |
| D3 | **Generator macros:** `\MGvATNLO`, `\POWHEG`, `\PYTHIA`, `\GEANTfour`. Other programs in small caps (`\textsc{Combine}`, `\textsc{ParticleNet}`, `\textsc{fewz}`, `\textsc{matrix}`, `\textsc{Top++}`) with a citation at first use. | auto | fix (citation: report) | PG L276, [B2G] |
| D4 | **Orders in QCD:** "at NLO in QCD", "NNLO in QCD cross section", "aN$^3$LO". Say what the order is in. "FxFx jet merging scheme". | read | fix | [B2G] |
| D5 | **Facilities:** "the CERN LHC" at the first body mention, then "LHC". | read | fix | PG L268 |

## A: Acronyms (run `scripts/acronyms.py`)

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| A1 | **Define an acronym only if its phrase is used at least three times;** otherwise spell it out (status FEW-USES). | auto | fix | PG L283 |
| A2 | **Define at first use** in the main text, in lowercase unless there is a proper noun, with no periods: "standard model (SM)" (status UNDEFINED, USED-BEFORE). | auto | fix | PG L270, L283 |
| A3 | **Define once in the main text** (status REDEFINED). Appendices use the main-text definition. | auto | fix | PG L283 |
| A4 | **Never define CMS or LHC.** Programs are exempt from the three-use rule, but cited. | auto | fix | PG L268, L276 |
| A5 | **The abstract defines its own acronyms,** each used at least twice more there (status ABSTRACT). | auto | fix | PG L283 |
| A6 | **The register is `ACRONYM.md`.** A new recurring acronym is added as a row, never a one-off rule. Recount (`--write`) after every round. | auto | fix | [AN-5] |

## R: Cross-references and citations

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| R1 | **"Figure 3" / "Equation (1)"** at the start of a sentence, "Fig. 3" / "Eq. (1)" elsewhere. "Table", "Section", "Appendix" are always in full; never "Tab.", "Sec.", "Sect.", "App.". | auto | fix | PG L491 |
| R2 | **Plurals:** "Figs. 2 and 3", "Sections 3 and 4", "Refs.~\cite{a,b}". No capital without a number ("the following section"). | auto | fix | PG L491 |
| R3 | **`~` before numbers and citations:** `Fig.~\ref{}`, `Table~\ref{}`, `Ref.~\cite{}`, `text~\cite{}`. | auto | fix | PG L491 |
| R4 | **Panels:** "Fig.~3 (left)", "(upper row)". Never "top" / "bottom" for panels. | auto | fix | PG L491, L558, [B2G] |
| R5 | **Internal documents** (ANs, twikis, talks) may be cited in the AN, labeled as internal. | read | report | [B2G], PG L586 |

## F: Figures

The plotting rules are in `references/plotting.md`, and they decide what may be changed in a figure.
- **P1-P6 (the frame):** canvas, CMS label, size, colors and layout belong to the central plotter. They are never overridden in a script. A frame defect is reported.
- **I1-I5 (the information text):** captions, text lines, legend labels, axis titles and ranges may be set per plot. With `--fix`, the plot is regenerated through its script.

`scripts/check_plots.py` audits the scripts and finds AN figures that are out of sync with their module plot.

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| F1 | **Label "CMS Work in progress"** [AN-3]; √s and the integrated luminosity on every data figure. | look | report (frame, P2) | PG L524, [AN-3] |
| F2 | **Both axes labeled, units in brackets:** `p_{T} [GeV]`, `m(#mu^{+}#mu^{-}) [GeV]`. The axis symbols match the text macros (`\mmumu`). | look | fix (I3) | PG L532, L542 |
| F3 | **y-axis title:** "Events / 5 GeV" for fixed bins, "Events / bin" for variable bins, "< Events / GeV >" when rescaled. | look | fix (I3) | PG L534, L538 |
| F4 | **Horizontal error bars only for variable bins;** the legend data marker carries the same bars; Garwood intervals at low counts. | look | report (frame) | PG L536, L540, L550 |
| F5 | **Readable in black and white;** signals never share a color with a background; legends large; nothing overlaps. | look | fix positions (I4), report colors (P4) | PG L554, [B2G] |
| F6 | **Each figure placed** near its first mention, never before that page; every figure is referenced in the text. | auto | report | PG L528 |
| F7 | **The AN copy is the current module plot** (`check_plots.py --figures`: STALE / NO-SOURCE). | auto | fix (copy, src line) when the module plot is the intended one; else report | plotting.md P6 |
| F8 | **Plot text and caption agree:** every line, band or panel the caption names is drawn, and the on-plot text is minimal. | look | fix (I1, I5, caption) | [B2G], user plot style |

## C: Captions

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| C1 | **Figure captions below the figure; table captions above, with `\topcaption`** before `\begin{tabular}`. | auto | fix | PG L530, [B2G] |
| C2 | **Each caption reads on its own.** Name the distribution, the selection or region, the mass hypothesis, the channels and the data set. Explain every band, line and panel. | read | fix | PG L530, [B2G] |
| C3 | **No analysis detail that is not in the text.** AN captions may carry more detail, worded so that the figure can be reused. | read | report | PG L530, [B2G] |
| C4 | **Panel words:** "(left)", "(right)", "(upper row)", "(lower left)". "The upper left panel shows the legend common to ...". | auto | fix | PG L558, [B2G] |
| C5 | **Fit stages:** "after the background-only fit", "after the signal-plus-background fit". In legends, "B-only post-fit" and "S+B post-fit". | read | fix | [B2G] |
| C6 | **Captions follow every text rule** (T, W, S, N). | auto | fix | [B2G] |
| C7 | **Signal normalization** is stated as the cross section used in the note, with its symbol defined or given in words. | read | report | [B2G] |

## B: Tables

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| B1 | **No vertical rules.** A single `\hline` between header and body; separate groups with space or a `\multicolumn` header. | auto | fix | PG L570 |
| B2 | **Units in headers in parentheses** with no-space macros: `Lepton \pt (\GeVns)`. Name the quantity in the table, not only in the caption. | read | fix | PG L542, L352, [B2G] |
| B3 | **One precision per column.** Group five or more digits with `\,`. | read | report | PG L224-L227 |
| B4 | **Restricted rows annotated in the row:** "(2024 only)". | read | fix | [B2G] |
| B5 | **No very wide tables or large empty areas.** | read | report | PG L568 |

## L: LaTeX and note structure

| ID | Rule | Check | Action | Source |
|---|---|---|---|---|
| L1 | **ASCII source:** no Unicode characters in `.tex` / `.bib`. Use macros (`\pm`, `--`, `\PGm`). | auto | fix | [B2G] (CL70) |
| L2 | **`\input{}` with braces;** label prefixes `fig:`, `tab:`, `sec:`, `ssec:`, `appendix:`. | auto | fix | AN CLAUDE.md |
| L3 | **Provenance comments** stay whole-line `%% src:` above the number. Never an end-of-line comment after text (it survives the public release). | auto | report | an-writer rule |
| L4 | **Abstract:** stays in `AN-26-267.tex`, no `%` inside, under 200 words. It names CMS (with Collaboration / experiment / detector), the LHC, the beams, √s, the luminosity and the main result. | auto | fix | PG L58-L62, AN CLAUDE.md |
| L5 | **The build passes** (`./utils/tdr --style=an --temp_dir=build b AN-26-267`) with no undefined references. | auto | fix | AN CLAUDE.md |
