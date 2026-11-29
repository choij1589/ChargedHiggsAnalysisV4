# LOG: Introduction

Decisions and findings for the Introduction of AN-26-267. Newest entry first.

## 2026-11-29 (abstract and Summary on v3, an-writer)

- Abstract numbers checked on the v3 JSONs (ConvSF of the final production, user 2026-11-29): 0.964e-6 (MA15) to 2.267e-6 (MA85) off Z, 5.775e-6 at MA90, ratio to B2G-25-013 1.061-1.650 (Baseline rows of comparison.txt): unchanged; src lines updated. Introduction: src line only (fitdiag/impacts/GoF v3, injection v2).
- `Sections/Conclusion.tex`: ConvSF e mu mu 0.759 -> 0.758 +- 0.078; interpolation closure "within 5%" -> "within 6%" (combined 0.949-1.056); src lines updated (the CR-ratio src still had the first-production 0.990 / 1.001 and 0.916 / 0.922, now 0.987 / 0.997 and 0.915 / 0.920 as the text). Other Summary numbers unchanged.

## 2026-11-28 night (AN: abstract, Introduction scope, Summary, ChangeLog v1; an-writer)

- **Updated:**
  - Abstract (`AN-26-267.tex`, `\abstract{}` only): luminosity 109.82 /fb; ParticleNet sentence removed and kept as a `%% TODO (later phase, PLAN 5)` above the block (outside the braces, as the abstract rules require); "signal model interpolated between the simulated points", "signal region data remain blinded", baseline-selection limits 0.96e-6 to 2.3e-6 away from the Z, 5.8e-6 at mA = 90 GeV; ratio to B2G-25-013 1.06-1.65 where B2G-25-013 used the dimuon mass alone. 190 words (macros and math counted as one word). `%% src` lines above the block.
  - `Sections/Introduction.tex`: scope TODO (PLAN 6.1-6.4) replaced by the present scope: 2024-only expected limits with the baseline selection, 23 simulated points + 376-point interpolated grid; B2G tests (FitDiagnostics, signal injection, impacts, Asimov GoF at four points); ParticleNet, combination and verdict left for later (new TODO PLAN 5 / 6.2 / 6.4). Cites `B2GStatRecommendation`, `combine_tool` (existing bib entries). The other two TODOs (B2G-25-013 citation; PUPPI tune PLAN 2.6) unchanged: still not answerable (no B2G-25-013 bib entry; PLAN 2.6 not done).
  - `Sections/Conclusion.tex` (`\section{Summary}`): written (datasets and corrections, selection, backgrounds, templates and systematics, expected limits and B2G tests, comparison with B2G-25-013, next steps).
  - `Sections/ChangeLog.tex`: v1 entry listing the content of the note and what is not yet included.
- **Sources (read 2026-11-28):** `SignalRegionStudy/results/json/BR/2024/limits.2024.Asymptotic.Baseline.json` (exp0 0.964e-6 at MA15 to 2.267e-6 at MA85 outside MA90-95; 5.775e-6 MA90; 3.391e-6 MA95; agrees with BOARD, LOG_Result and `Result.tex` tab:ExpLimits), `...interp-signal.json` (376 keys), `SignalRegion/plots/AN/2024/limits/comparison.txt` (Baseline rows 1.061-1.650, PN rows 1.638-1.806), `results/json/injection/mc-signal/*.json` (pull means -0.1149 to +0.046, widths 0.949-1.070; n_ok >= 459/500), the fitdiag / impacts / gof JSONs (present at MA30/60/90/110); the other numbers of the Summary from the current `Sections/{ObjectID,BkgEst,TmpCnstrct,SystUnc,Result}.tex` and their src lines, `LOG_BkgEst.md`, `LOG_TmpCnstrct.md`, `PLAN_ParticleNet.md` (bands [15,80) / [80,100) / [100,125]).
- **Mismatches:**
  - `LOG_Result.md` 2026-11-28 evening quotes the largest injection pull offset as -0.12; the JSON gives -0.1149 (MA30, -1 sigma), i.e. -0.11 as in `Result.tex`. The AN uses -0.11.
  - `Sections/EventSel.tex` `ssec:BaselineSel` still carries the baseline-selection TODO; the Summary takes the selection from `BkgEst.tex` `tab:TriLepRegions`. `Trigger.tex` line ~11 still has "offline pT thresholds ... XXX" although they are now in `tab:TriLepRegions` (other sections, not edited).
- **Open:**
  - later phase, PLAN 5: ParticleNet sentence of the abstract, limit ranges and B2G-25-013 comparison after ParticleNet; Summary next-steps paragraph.
  - later phase, PLAN 3: ttZ CR yields and chi2 test in the Summary once produced.
  - user decision, PLAN 6.1: sigma(tt, 13.6 TeV) reference and uncertainty (placeholder 4.4% stated in the Summary).
  - later phase, PLAN 6.2 / 6.3 / 6.4: combination option, uncertainty breakdown, feasibility verdict (Introduction and Summary TODOs).
  - not obtainable yet: B2G-25-013 bib entry; PLAN 2.6: PUPPI tune item of the Introduction.

## 2026-11-27 (AN: Introduction finalized)

- **Checked** (an-writer): no change of content needed. The three TODOs now state their category: B2G-25-013 citation not obtainable yet (no arXiv / CDS record, checked 2026-11-27); final scope statement later phase (PLAN 6.1-6.4); PUPPI tune / jet requirements later phase (PLAN 2.6).
- **Open**: unchanged (bib entry for B2G-25-013 once public; scope sentence after PLAN 6; PUPPI item PLAN 2.6).

## 2026-11-25 (AN: Introduction written)

- **Written** (an-writer) `docs/AN-26-267/Sections/Introduction.tex` (skeleton replaced): 2HDM motivation (Type-I, H+ -> W A, custodial symmetry, light H+ in top decays, A -> mu mu), earlier searches (LEP, CDF, CMS 2016, ATLAS Run 2), the B2G-25-013 result, the 2024 feasibility scope (109.82 /fb, mH+ = 130 GeV, mA 15-125 GeV in 5 GeV steps), technical differences from B2G-25-013, roadmap. Shorter than AN-25-154: no 2HDM equations and no 2HDMC figures (not produced for this note).
- **Sources**: B2G-25-013 abstract (`docs/previous_analysis/B2G-25-013/B2G-25-013.tex`: 200 /fb, mH+ 70-160 GeV, observed limits 0.5-3.6e-6 and 0.8-6.8e-6); LEP limits 80 / 72.5 GeV as quoted in AN-25-154 with its reference; `HLT_Path.json` (luminosity); `CommonSampleInfo.json` (23 signal points); `LOG_Dataset.md`, `LOG_ObjectID.md`, `LOG_Trigger.md` for the differences. "Off shell for mA >~ 50 GeV" from mH+ - mA < mW with mH+ = 130 GeV.
- **Open**:
  - no bib entry for B2G-25-013 (cite once public);
  - the PUPPI tune / forNextIteration N5 point of the old TODO could not be verified from the repository; left as a TODO (PLAN 2.6);
  - final scope sentence (expected limits, combination, verdict) after PLAN 6.1-6.4.
