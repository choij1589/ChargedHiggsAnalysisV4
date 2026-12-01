# LOG: TmpCnstrct

Decisions and findings for the Template construction section of AN-26-267 (signal modelling, binning, templates, mu mu mu A-candidate choice). Newest entry first.

## 2026-12-01 (AN: ParticleNet interpolation and pass / fail categories, an-writer)

- **AN** `Sections/TmpCnstrct.tex`: the "interpolation not done" paragraph and its TODO replaced by two subsections:
  `ssec:PNInterp` (seeds and working points, signal efficiency model, signal shape, templates; new table
  `tab:PNInterpEff`) and `ssec:PNPassFail` (fail category, correlation, Asimov constraint argument, fail signal 1 - eps,
  fail binning, pass + fail yield closure). Section intro names both; the `ssec:OnZTemplates` sentence on "no uncertainty
  specific to the score requirement" now restricted to the simulated-point signal, pointing to the two new subsections.
  Validation paragraph: fail templates at the 23 points and pass / fail seed templates of the grid pass the checks.
  References to `ssec:SystPN` and `ssec:LimitsPF` (written by the SystUnc / Result agents).
- **Sources and numbers:**
  - `SignalRegionStudy/results/json/pnet/2024/wp/interp-signal/*.json` (88 x 2): score tag v2_seeds, unscored background
    0 everywhere; thresholds 0.483-0.877 (e mu mu), 0.601-0.826 (mu mu mu); eff_bkg 0.2000-0.2384 (e mu mu; > 0.205 only
    for seeds 15-38 GeV, B before 8-51), 0.2000-0.2071 (mu mu mu).
  - `results/json/pnet/2024/interp/eff_study.{txt,json}` (16:17): seeds direct / interp / edge 11/57/2, 2/6/2, 3/5/0
    per band (both channels); seed eps 0.537-0.795 / 0.554-0.789; LOO interior rms 1.2 / 0.9 / 0.7% (e mu mu),
    1.6 / 0.2 / 1.3% (mu mu mu), max 4.2% (mu mu mu MA55); edges 0.2-4.3% except MA15 (+17 / +9%, direct seed);
    members max |r| 0.5 / 0.3 / 0.7%, 0.4 / 0.5 / 0.7%; smooth E(mA) chi2/ndf 2968/12, 992/10, residual rms 7.7 / 4.1%;
    MA45 e mu mu 0.761 +- 0.003 (seed 45) vs 0.798 +- 0.003 (seed 46); d_scale rms 0.024-0.045, d_res rms 0.5-1.6%,
    mean -0.7 to 0.0%.
  - `configs/chain.json#particlenet.interp` (eff_unc, eff_unc_edge 0.024 / 0.043, shape_add) and
    `configs/interpolation_uncertainties.json`: combined scale 0.042-0.054 sigma_eff, res 1.9-2.7% (hypot).
  - `python/makeBinnedTemplates.py` (docstring, `pnet_interp_terms`, `build_interp_period_templates`),
    `python/pnet_scores.py` set_cut, `python/combinePassFail.py`; MA64 test group param_signal JSON (local).
  - Fail templates at the 23 points (`HcToWAPNet_v1/.../ParticleNetFail/mc-signal`): n_core 5-15, floor in 5 (e mu mu)
    and 1 (mu mu mu) of 23, B 7-407 / 20-441; 69 validation summaries empty. `passfail.json` sum / Baseline: signal, WZ,
    ZZ, ttZ, ttH, others 1.0000; ttW <= 1.027 (0.27 events, MA15 e mu mu); nonprompt 0.993-1.027 / 1.000-1.004; tZq
    0.977-1.078 (< 0.6 events); conversion 0.953-1.226 (e mu mu, 17.6 vs 14.4 at MA70), up to 2.32 (mu mu mu, 1.63 vs 0.70
    at MA90).
  - knu1 (read-only) `/pnfs/.../SignalRegionStudy/2024/HcToWAPNet_v1/templates/<seed>/{ParticleNet,ParticleNetFail}/
    interp-signal/2024/*/validation/summary.json`: 264 + 264, none missing, all empty. Member summaries not read (dCache
    scan timed out).
- **Mismatches / findings:**
  - The 2026-12-01 "seeds of the groups" entry above and `PLAN_ParticleNet.md` 5.3 / the "Consequence" line say six MC
    points are members (MA65, 75, 85, 95, 105, 115) and 71 seeds are not simulated points. `configs/grid.json`: seven
    members (also MA110, seed 108, at 2 GeV) and 16 MC-point seeds, so 72 seeds are not simulated points.
    `eff_study` already treats MA110 as a member (r +0.007 / -0.000). The AN states seven / 16.
  - `SignalRegionStudy/docs/PORT.md` section 11 ends with "The interp-signal templates of the ParticleNet methods are
    not ported yet (makeBinnedTemplates raises)": stale since SRS e654d4d (implemented, 376-point PF production done).
  - Method differences from AN-25-154 (stated in the AN): PN requirement over the full 15-125 GeV range with the Baseline
    seeds (previously 82.5-97.5 GeV, trained-point seeds, +-2.5 GeV groups); threshold-aware linear efficiency model
    (previously quadratic through the trained points); cut-induced scale and width added in quadrature to the interp
    terms (previously a ParticleNet resolution term replaced the Baseline one); fail category (new).
  - `PLAN_ParticleNet.md` 5.4 still reads "a resolution nuisance if the cut narrows the peak"; the adopted treatment is
    the quadrature on scale and res (user, 2026-12-01).
- **Open:**
  - Validation summaries of the 288 member points of the PN pass / fail grid on /pnfs, once dCache is back (TODO in the
    AN; PLAN 6.1).
  - No figure of the efficiency model or of the cut-induced shape changes vs mA exists (AN-25-154 had
    `fig:pnet_residual_eff`, `fig:pnet_residual_res`); optional plot from `eff_study.json` (PLAN 5.2).
  - Bin-by-bin closure figure of the PN signal templates (AN-25-154 `fig:closure_pnet`), with the open Baseline one
    (PLAN 4.2 / 5.2).
  - Unchanged: low post-cut statistics with the fixed 20% WP (TODO kept, PLAN 5.3 / 6.1); nonprompt pass / fail
    migration size (user, `LOG_SystUnc.md`).

## 2026-12-01 (ParticleNet gate 5.3-5.4: user decisions, pass / fail constraint check)

- **Decisions (user):** the cut-induced shape terms (d_scale rms 0.024-0.045, d_res 0.005-0.016) are added in quadrature
  to the Baseline CMS_interp scale / res terms for the ParticleNet templates; the grid members get a fail signal =
  Baseline yield x (1 - eps) (pass / fail on the grid).
- **Background and the cut (user question: the cut is an event selection, is an uncertainty needed?).** Asimov
  background-only FitDiagnostics, Combined, pass-only vs pass + fail, at MA40 / MA90 / MA120 (local, workdir
  HcToWAPNet_v1, `combine_output/fitdiag/`): the MC-background normalizations stay at their prior (post-fit sigma >= 0.96
  of the prior with pass + fail); only the nonprompt nuisances are constrained by the fail region: nonprompt_mu 0.81-0.91
  -> 0.54-0.67, nonprompt_el 0.87-0.97 -> 0.71-0.88. So for the MC backgrounds the cut acts as an event selection,
  covered by the propagated object and weight systematics (as AN-25-154, no score term for backgrounds); the nonprompt
  rate is controlled by the fail region through the data-driven pass fraction (open: migration term, PLAN 6.2).

## 2026-12-01 (ParticleNet interpolation: seed working points and efficiency model, gate 5.3-5.4)

- **Seed scores** `v2_seeds` (88 seeds, 87 files, local `/mnt/SKNanoOutput_Run3/ParticleNet/2024/scores/v2_seeds`), **seed
  working points** `SignalRegionStudy/results/json/pnet/2024/wp/interp-signal/<seed>.json`: no unscored background event
  in any window; eff_bkg 0.200-0.238 (above 0.205 only at e mu mu seeds 15-38 GeV with B = 8-51 events and SR3Mu 20.5,
  25.5, 29: granular nonprompt weights, as at MC MA15 / MA30).
- **Efficiency** (`measPnetInterpEff.py`, `eff_study.{json,txt}`): the smooth E(mA) model of the plan fails below 80 GeV
  (chi2/ndf 2968/12 e mu mu, 992/10 mu mu mu; LOO rms 8% / 6%, max -22% at e mu mu MA15): the MC efficiency scatter is the
  threshold's, not statistics (same MC signal under neighbouring seed cuts: MA45 0.761 / 0.798 at seeds 45 / 46).
  Adopted the threshold-aware model (PLAN 5.3): LOO interior rms e mu mu 1.2 / 0.9 / 0.7%, mu mu mu 1.6 / 0.2 / 1.3%
  (belowZ / onZ / aboveZ; max |r| 4.2% at mu mu mu MA55); band-edge extrapolation over 5 GeV 1.4-4.3% (MA15 +17% / +9%
  is not used: MA15 is a direct seed); MC points that are members (MA65, 75, 85, 95, 105, 115 at 1-2 GeV): |r| <= 0.7%.
  Seeds: 16 direct, 68 interpolated, 4 edge (76, 78 from MA75; 96, 98 from MA95).
- **Shape after the cut** (DCB in the seed window, production pairs): d_res rms 0.5-1.6%, mean -0.7 to 0%; d_scale rms
  0.024-0.045 sigma_eff (max 0.085, mu mu mu MA120). Baseline CMS_interp scale 0.029-0.036, res 0.016-0.022.
- **Open (user gate):** CMS_interp_eff_pnet sizes; whether d_scale / d_res enlarge the Baseline scale / res terms.

## 2026-12-01 (ParticleNet interpolation: seeds of the groups)

- **Decision (user):** the ParticleNet groups use the Baseline seeds of `SignalRegionStudy/configs/grid.json` (88 seeds,
  members at most 1.74 sigma_eff from their seed) over the whole range 15-125 GeV; no hybrid.
- **Difference from AN-25-154:** there the ParticleNet seeds were the simulated (trained) points mA = 85, 90, 95, each with a
  +-2.5 GeV group, and the member efficiency came from a quadratic fit in mA through the trained points. With
  simulated-point seeds over 15-125, 2.5 GeV is 17.7 / 8.6 / 4.8 / 3.2 / 2.3 / 1.6 sigma_eff at mA = 15 / 30 / 50 / 70 / 90 /
  120 (`ParticleNet/configs/windows_seeds.json`): below ~50 GeV the members fall outside the seed window (half-width 10
  sigma_eff = 1.4 GeV at 15) and a network scored at the seed mA would reject their signal.
- **Consequence:** 71 of the 88 seeds are not simulated points; their cut is set on the backgrounds (no signal needed),
  their signal efficiency is interpolated from the 23 MC points (PLAN_ParticleNet 5.3), and the six MC points that are
  members (MA65, 75, 85, 95, 105, 115) test it directly.

## 2026-12-01 (AN: templates with the ParticleNet selection, an-writer)

- **AN** `Sections/TmpCnstrct.tex`: section intro now names both template sets; `ssec:OnZTemplates` retitled "Templates
  with the ParticleNet selection" (label kept): LR_modified `eq:LRmodified`, class fractions, fixed 20% WP (P12), effect on
  the composition, propagation of the cut to all variations, datacards, low post-cut statistics, `tab:PNWorkingPoints`
  (threshold, eps_S, eps_B, B, n_core per point and channel), interpolation not done yet (TODO PLAN 5.2, 6.1). Validation
  paragraph: the 69 PN validation summaries have no issue or warning.
- **Sources:** `SignalRegionStudy/results/json/pnet/2024/summary.json` and `wp/<mp>.json`; `python/measPnetThresholds.py`,
  `pnet_scores.py`, `configs/chain.json#particlenet`; `docs/PORT.md` section 11; datacards
  `SKNanoOutput/SignalRegionStudy/2024/HcToWAPNet_v1/templates/` vs `HcToWABTagEff_v3` (nuisance names/types).
- **Numbers:** eps_S 0.54-0.76 (e mu mu) / 0.57-0.72 (mu mu mu); eps_B 20.0-20.5% except e mu mu MA15 22.2%, MA30 22.7%;
  w_nonprompt 0.39-0.82 / 0.56-0.80; nonprompt share 0.37-0.75 -> 0.33-0.66 (e mu mu), 0.54-0.74 -> 0.37-0.65 (mu mu mu);
  floor fallback 22 of 34 channel-points below 100 GeV, 2 of 12 above; min n_eff 2-14 below 100 GeV; extra shape -> lnN:
  nonprompt e mu mu MA15-35 and mu mu mu MA15-20, tZq at MA15-50 / MA65.
- **Findings:** the PN datacards have the Baseline nuisance list except MA15 SR1E2Mu (no conversion process after the cut)
  and MA15/MA20 SR3Mu (no nonprompt_el). PORT.md section 11 says "no shape -> lnN" for aboveZ; the conversion fallback is
  present there as in the Baseline (meant: no fallback beyond conversion).
- **Open:** low post-cut statistics below 100 GeV with the fixed 20% WP (user, PLAN 5.3 / 6.1; also in LOG_Result);
  ParticleNet templates on the 376-point grid with efficiency / width interpolation and its nuisances (PLAN 5.2, 6.1).

## 2026-11-29 (v3 templates, an-writer)

- Templates of the limits are now `HcToWABTagEff_v3` (v2 + ConvSF of the final production, user 2026-11-29; SRS b322809). Checked on the local copies: mc-signal `binning.json` identical to v2 at all 46 channel templates, `lowstat.json` identical to v1, signal yields identical, window background yields lower by at most 0.03 events (`tab:TemplateBinning` unchanged); interp-signal binning and signal yields identical to v2 (1504 JSONs); validation summaries of v3: 69 mc-signal, 264 interp seed, 864 member, no issue or warning.
- Low-mA: MA30 SR1E2Mu conversion 4.64 +- 4.61 -> 4.63 +- 4.60, total 9.90 -> 9.89 (text 4.6 +- 4.6, 9.9 unchanged); nonprompt unchanged.
- Template figures (`Figures/TmpCnstrct/2024/templates/`): regenerated on v3 (2026-11-29 11:19), AN copies byte-identical.
- `Appendix/TmpCnstrct.tex` `tab:app-InterpClosure` limit ratios from `results/json/points/Baseline/{interp-signal,mc-signal}/` (v3): MA55 Comb. 1.051 -> 1.056, MA125 mu mu mu 0.958 -> 0.966; other columns unchanged. Text "within 5%" -> "within 6%" for the combined channels.
- Open: as in 2026-11-28 night.

## 2026-11-28 night (AN update, an-writer: scan grid, interp-signal templates, closure, low-mA fluctuations)

- **AN:** `Sections/TmpCnstrct.tex` (low-mA fluctuation paragraph with the no-smoothing decision, scan grid and `tab:ScanGrid` per band, validation of all 376 scan points, template-level interp vs MC comparison); `Appendix/TmpCnstrct.tex` new `ssec:app-InterpClosure` / `tab:app-InterpClosure` (23 rows).
- **Sources and numbers:**
  - `SignalRegionStudy/configs/grid.json` (19:28, SRS bc0d4f3): 376 points, 23 MC points, 88 groups; per band (by seed) 30 / 30 / 20 / 8 seeds, 150 / 120 / 80 / 26 points; groups of 1-5 points; `resolution_check`: max step / sigma_min 0.885 at mA = 30, max seed offset 1.742 sigma_min at mA = 30.5; no group crosses 60 (seeds 59.0 / 60.0).
  - v1 vs v2 mc-signal templates: bin edges, n_core, signal and background window yields identical at all 46 channel templates; `tab:TemplateBinning` stays valid.
  - v2 `shapes.root`: MA30 SR1E2Mu nonprompt 0.00 / 0.99 +- 0.74 in 29.15-29.72 / 29.72-30.29 GeV (signal 3.39 / 10.45), neighbours 3.85 / 4.36; conversion 4.64 +- 4.61 in 30.29-30.86 GeV (total 9.90; v3: 4.63 +- 4.60, 9.89). MA25 SR3Mu nonprompt 6.73 +- 2.21 in 24.59-24.99 GeV (signal 9.12), neighbours 3.83 / 1.91. MA60 SR1E2Mu conversion 2.24 +- 1.10 of 4.36 in 59.05-59.51 GeV (not written in the AN).
  - Interp vs MC at the 23 points (binning.json / validation summary.json of both sources): e mu mu |Delta x0| <= 0.069 sigma_eff, sigma_eff ratio 0.965-1.036, S ratio 0.952-1.032 (median 1.007); mu mu mu Delta x0 -0.020 to +0.144 sigma_eff (>= 0.125 at MA20, 25, 30, 125), sigma_eff ratio 0.988-1.100 (mA < 60) and 0.925-0.994 (mA >= 60), S ratio 0.935-1.038 (median 0.999); n_core differs at 13 of 46. Limit ratios (v2, `limits.2024*.interp-signal.json` / mc): Combined 0.949-1.051 median 0.992, SR1E2Mu 0.903-1.055, SR3Mu 0.891-1.079 (v3 changes: 2026-11-29).
- **Mismatches / findings:**
  - AN-25-154 validates the interpolated signal templates "on the same adaptive binning" as the simulated ones. In the 2024 chain the interp-signal template at a simulated point is built on the binning from the interpolated x0 / sigma_eff (or that of its group seed), so the binnings differ (13 of 46 n_core). The AN states the 2024 behaviour.
  - mu mu mu interp peak sits above the MC-template fit peak by up to 0.14 sigma_eff and the width differs by up to +10% / -8%, larger than the LOO uncertainties (scale 0.029-0.030 sigma_eff, width 1.9-2.2%). Cause: different fit definitions (MC template fit: all DCB parameters free, no pedestal; interpolation and LOO: frozen n, plus Chebychev pedestal for SR3Mu_highM). The window yields still agree within 7% and the limits within 5% (combined; 6% on v3).
  - `configs/interpolation_uncertainties.json` holds the LOO values ceil-rounded to 3 decimals (e.g. SR1E2Mu belowZ 1.029, LOO 1.028; SR3Mu_highM belowZ 1.011, floor 1.010); the datacards use the rounded values, consistent with the code rule; `tab:InterpUnc` quotes the unrounded LOO values.
  - Template figures of the AN from v1: resolved 2026-11-29 (regenerated on v3).
- **Open:**
  - user decision, PLAN 4.2: should the interpolation scale / resolution nuisances also cover the difference between the frozen-n interpolation and the free-n MC template fits (mu mu mu up to 0.14 sigma_eff in the peak, 10% in the width), or is the limit-level closure (combined within 5%, 6% on v3) sufficient?
  - PLAN 4.2 (later phase): bin-by-bin closure figure of the interp vs MC signal templates on a common binning with the interp-uncertainty envelope (AN-25-154 `fig:closure_baseline`; `plotTemplateClosure.py` not ported).
  - later phase, PLAN 6.1: background-template smoothing at low mA only if still needed after the 2025 extension (user, 2026-11-28 evening).
  - optional: add the MA25 SR3Mu template plot to illustrate the fluctuation paragraph.
  - from earlier entries: SR3Mu_highM production-range-only polynomial check, DCB vs alternatives / GoF (PLAN 4.1); pairing studies (PLAN 4.3); 2024 per-sample yield scatter (PLAN 4.1); ParticleNet on-Z templates (PLAN 5.3, 6.1).

## 2026-11-28 evening (fine-grid limit wiggles; no background smoothing this round)

- **Finding:** the fine-grid (interp-signal, 376 points) expected limit wiggles point to point below mA ~ 60 GeV (`SignalRegion/plots/AN/2024/limits/brazil_Combined_interp`). Cause: statistical fluctuations of the background templates in the narrow core bins (0.4-0.6 GeV at low mA) under the signal peak. MA25 SR3Mu: nonprompt 6.73 +- 2.21 in the peak bin (signal 9.12) vs 3.83 / 1.91 in the neighbours -> MA25 limit 1.64e-6 vs 1.26 / 1.34 at MA20 / 30. MA30 SR1E2Mu: nonprompt 0.00 and 0.99 +- 0.74 under the peak (neighbours 3.85, 4.36: downward fluctuations), conversion 4.64 +- 4.61 from one MC event in the 30.29-30.86 GeV bin (v2 `shapes.root`; template plots `SignalRegion/plots/AN/2024/templates/*_MA{20,25,30,35}`). Nonprompt comes from the 2024 data loose-not-tight sideband (~2500 events per channel over the full mass range).
- **Options discussed:** smoothed binned templates (shape in the window from a fit / KDE over a wider m(mu mu) range, window normalization kept, plus a smoothing shape uncertainty; care at the Z peak of WZ / ZZ / ttZ) vs a fully parametric background (not useful with predicted backgrounds and a blinded SR; B2G function-choice and bias tests).
- **Decision (user, 2026-11-28): no smoothing in this round.** Adding the 2025 data set will reduce the statistical fluctuations. Revisit after the 2025 extension if still needed.

## 2026-11-28 (AN update, an-writer: template construction and signal model)

- **AN:** `Sections/TmpCnstrct.tex` (fit categories, signal normalization and B_sig conversion, generator-level normalization of the theory variations, window and binning, `tab:TemplateBinning` (23 points x 2 channels), `fig:templates`, `tab:ScanGrid`, validation and gates G2/G3); signal model in `Sections/EventSel.tex` (`ssec:SignalModelling`, `ssec:SignalShape`, `ssec:InterpUnc`, pairing sentence of `ssec:BaselineSel`; `tab:PairMatching`, `tab:ShapePolyOrders`, `tab:InterpUnc`, `fig:SignalParams`, `fig:SignalYield`, `fig:InterpLOO`); new `Appendix/TmpCnstrct.tex` (`appendix:SignalModel`). Figures from `SignalRegion/plots/AN/2024/{templates,interpolation}/` to `docs/AN-26-267/Figures/TmpCnstrct/2024/`.
- **Sources:** `SKNanoOutput/SignalRegionStudy/2024/HcToWABTagEff_v1/templates/MHc130_MA*/Baseline/mc-signal/2024/{SR1E2Mu,SR3Mu,Combined}/{binning,lowstat,background_validation}.json, validation/summary.json` (local copy of the /pnfs campaign); `SignalRegionStudy/results/interpolation/{fits/MHc130/*.json, closure/MHc130/*.json, closure/loo_uncertainties.json}` (SRS 307225c); `SignalRegionStudy/{CLAUDE.md, docs/PORT.md, configs/chain.json, configs/samplegroups.json, python/*.py}`.
- **Pairing fractions on the final production** (local NanoV15, `SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWABTagEff/2024/Skim_TriLep_TTToHcToWAToMuMu-MHc130_MA*.root`, RNTuples `SR_3MU_Central` / `SR_1E2MU_Central`, weighted fractions of `matchedPair` (1 lower, 2 higher, 0 neither; e mu mu 1 matched)): mu mu mu lower / higher / neither = 91 / 1 / 8% at MA15, 50 / 47 / 2% at MA60, 31 / 68 / 1% at MA90, 41 / 58 / <1% at MA125; selected by the rule 55-91% (mA < 60), 47-68% (mA >= 60); e mu mu matched 91% (MA15) to >99% (MA115-125). MA90 agrees with the first number of the validation RNTuples (68 / 31 / 1%, e mu mu 98.6%).
- **Other numbers:** template DCB fits (free n) all status 0 (covQual 2 at SR1E2Mu MA65 and SR3Mu MA25), sigma_eff 0.140-1.67 GeV (e mu mu), 0.145-1.72 GeV (mu mu mu), 0.92-1.38% of x0; lowest window edge 13.55 GeV (12 GeV clip never active at mH+ = 130); n_core 5-15; four templates fail n_eff at 5 core bins (SR1E2Mu MA15, 25, 30; SR3Mu MA15); no syst-driven merge; shape? fallback: conversion at 15 (SR1E2Mu) / 17 (SR3Mu) points, tZq SR1E2Mu MA15-25, nonprompt SR1E2Mu MA15; validation summaries: no issue, no warning in all 69 (incl. Combined). Signal A eps in the window (S / (109.82 x 5 fb)): e mu mu 2.6-4.9%, mu mu mu 3.7-5.7%, mu mu mu drop at MA60 (23.7 vs 26.0 / 26.2 events at MA55 / 65). In-sample window-yield closure: 4.8% (SR1E2Mu), 6.3% (SR3Mu_lowM, mA < 60), 3.6% (SR3Mu_highM, mA >= 60); 21% for highM at low mA. Grid: `build_grid(15, 125)` / `build_groups` give 376 points and 88 groups.
- **Mismatches / findings:**
  - AN-25-154 ("Floor and cap fallback") describes the floor/zero and the 100% stat-error cap as applied only when no binning passes. In the code (V4 and the port: `binned_template_core.py` build_component_shape_templates, `makeBinnedTemplates.py` build_signal_component_templates) they are applied to every template; the fallback only keeps the 5-core-bin binning. AN-26-267 states the code behaviour.
  - At MA60 the rule selects the higher pair, matched in 47% of the mu mu mu events, the lower pair in 50%: the rule boundary sits where the two pairs are equally likely at mH+ = 130 (input to the pairing studies, PLAN 4.3).
  - "Theory variations shape-only" vs the code: each variation is scaled by sum(w_nom)/sum(w_var) over all generated events, so the SR yield still changes through the acceptance. The AN states the code behaviour (acceptance kept, inclusive normalization removed).
  - Grouping differs between the fit processes (tWZ, tHq, tHW, tttt in `others`) and the BkgEst composition table (these in ttX); both stated as they are.
  - Plot cosmetics (not fixed): `params_SR3Mu_lowM_2024_nL.png` legend and labels overlap the points at low mA.
- **Open:**
  - interp-signal templates and their closure: done 2026-11-28 night (376 points, 88 groups).
  - SR3Mu_highM polynomial fits restricted to mA >= 60 as a check (PLAN 4.1).
  - DCB vs Voigtian / double-Gaussian comparison and GoF of the adopted function on the 2024 signal; per-point fit plots (PLAN 4.1; no plot exists yet).
  - mu mu mu pairing studies (pair inside the window, 2D template) (PLAN 4.3), with the MA60 near-tie as input (user).
  - 2024 per-sample yield scatter to replace the 8% of 2022-2023 (only G band and pulls; PLAN 4.1).
  - single heavy-weight conversion event in SR1E2Mu MA30 (and MA60) templates (`LOG_Result.md`): no smoothing this round (2026-11-28 evening).
  - ParticleNet-selected on-Z templates (PLAN 5.3, 6.1).
  - `ssec:InterpUncSummary` skeleton: filled 2026-11-28 night (`LOG_SystUnc.md`).

## 2026-11-28 (findings from the interpolation plots)

- **Plots:** `SignalRegion/python/plotInterpolation.py`, `plotTemplates.py` -> `SignalRegion/plots/AN/2024/{interpolation,templates}/` (parameters vs mA with the chosen polynomial and band, G and window yields, LOO closure; prefit stacks at MA30/60/90/110).
- **`ndf` field of the polynomial / G records = number of points, not degrees of freedom** (`interpolation_config.fit_surface`, inherited); the F-test uses `joint_surface.ndf_all` (correct), and the AN quotes `ndf_all`. Cosmetic, to fix with the next SRS change.
- **Poor polynomial fits:** SR3Mu_lowM alphaL (pol4) chi2 97/18 (max pull 3.9); SR3Mu_highM c1 46/18, fsig 39/18, alphaL (pol0) max pull 3.1. The SR3Mu_highM fits include mA 20-55, outside its production range (mA >= 60); the production-restricted LOO uncertainties (approved) are not affected, but a production-range-only fit for SR3Mu_highM is worth checking.
- **LOO:** SR3Mu_highM belowZ norm on the 0.01 floor with 4 points; non-production-pairing residuals large (scale rms 0.075, norm 0.063), production ones small (0.029, floored 0.010); window-yield closure for SR3Mu_highM up to 21% at low mA (the other pairing).

## 2026-11-28 (user decisions: interpolation gate and port choices)

- **Interpolation gate passed** (user, 2026-11-28): interp-signal templates after the KNU downtime (after 11/30 20:00: `export-config`, `grid`, interp groups); done locally 2026-11-28 night.
- **Port choices kept** (user): minimum 10 good direct fits per shape parametrization (2 points per coefficient at degree 4; never binding: 20-21 points per category) and the 8% per-point yield error of the G fit (previous Run 3 value; a uniform error, so it does not move G, the F-test order or the LOO normalization uncertainty, only the G band and the yield-closure pulls).

## 2026-11-28 (mA interpolation gate on the final production)

- **Chain** (`run_interpolation.sh all` = fits .. deltas, loo, export; condor 11:31-12:05; results `SignalRegionStudy/results/interpolation/`, SRS 307225c). Polynomial orders by the up-only F-test (user, 2026-11-28; replaces the fixed degree 4 of the first port): SR1E2Mu x0 2, sigmaL 2, sigmaR 2, alphaL 1, alphaR 3; SR3Mu_lowM x0 4, sigmaL 4, sigmaR 2, alphaL 4, alphaR 2; SR3Mu_highM x0 3, sigmaL 2, sigmaR 3, alphaL 0, alphaR 3, fsig 3, c1 3, c2 2; G order 4 in both channels. SR3Mu_highM mA = 15 dropped (bad fit; outside its production range).
- **Leave-one-out interpolation uncertainties** (`closure/loo_uncertainties.json`, production-restricted values = those that enter the datacards): norm (lnN) SR1E2Mu 1.028 / 1.014 / 1.017 (below / on / above Z), SR3Mu_lowM 1.041 (below Z; on / above Z unreachable), SR3Mu_highM 1.010 (floor) / 1.031 / 1.029; peak position |x0_pred - x0_direct| / sigma_eff: SR1E2Mu 0.036, SR3Mu_lowM 0.029, SR3Mu_highM 0.029; width |sigma_pred / sigma_direct - 1|: 0.015, 0.021, 0.019. Largest single LOO deviations: norm 5.4% (SR1E2Mu), 7.4% (SR3Mu_lowM); scale 0.07 / 0.04 / 0.07 sigma. All small compared with the signal-shape and normalization systematics. Gate approved by the user (entry above).

## 2026-11-28 (SignalRegionStudy port; first signal numbers)

- **Port** (agent; `SignalRegionStudy` 35b98d0, 3769da0, 90e87ca, 50e875a; record `SignalRegionStudy/docs/PORT.md`): template / datacard / limit chain and the mA interpolation for 2024, Baseline only, RNTuples read directly, Asimov everywhere (SR blinded), outputs to /pnfs. Interpolation first reduced to fixed degree-4 fits in mA (replaced by the F-test orders, entry above), >= 10 good fits per parametrization (SR3Mu_highM has 14 points), k_era = 1, yield error floor 0.08 (previous Run 3), within-study RMS uncertainties: for the user to confirm (minimum fits and yield error confirmed, entry above; k_era and the RMS uncertainties not stated there).
- **Previous interp-signal key quirk: no effect on B2G-25-013.** The previous producer wrote the member signal variations of the per-era files under keys without `_` (`signal_{era}{syst}Up`, `makeBinnedTemplates.py:956`), but each histogram's own name is correct and the merge clones by `GetName()` (`mergeRunPeriodTemplates.py:142`); the result datacards exist only at the merged level (`interp-signal/All/{SR1E2Mu,SR3Mu,Combined}/points/<mp>/`). Checked on the frozen MHc130_MA89p5: member `Run2/SR1E2Mu/points/.../shapes.root` has 200 of 204 signal keys differing from the names, the merged `All/Combined` 0 of 752; its datacard has the signal shape nuisances, including `CMS_interp_res/scale` (shape) and `CMS_interp_norm` (lnN). Documented by the previous author (`plotTemplateClosure.py:141-153`). (An earlier claim that B2G-25-013 had no signal shape nuisances was wrong: it looked at a per-era member file only.) The port writes `signal_{era}_{syst}`.
- **Signal normalization check:** our signal samples are 5 fb x filter efficiency (`LOG_Dataset.md`), so B_sig = r x 5 fb / (2 x 923.6 pb x 0.5456); the previous /3 is not applied.
- **mu mu mu pairing, first number** (MHc130_MA90, validation RNTuples): the generator A pair is the higher-mass pair in 68% and the lower-mass pair in 31% of the SR events (1% unmatched); e mu mu: 98.6% matched. Final-production fractions: 2026-11-28 (AN update) entry.

## 2026-11-27 (format, environment, systematics, signal normalization, user)

- **S3:** TriLepton tree mode (`SRTree`), RNTuple output read directly by the chain (ROOT 6.36), no TTree conversion; gate: 6.36.07 reads our 6.40.02 RNTuples.
- **S7:** CMSSW_16_0_0 (ROOT 6.36.07) + Combine v11.1.0 (current recommendation), clean build with n-2 cores; no CombineHarvester (combineTool.py / plotImpacts.py are in Combine). Gates: template step reproduces a previous point (the previous notes say ROOT 6.36 segfaulted template making), v11.1.0 limit on a previous datacard agrees with v10.5.1.
- **S4:** full previous systematic list where 2024 inputs exist (DiLepton lanes; muon resolution new; trigger as shape from the measured SFs; ZZ 4.2%; WZ 12% correlated); object variations as separate RNTuples, weight variations as fields.
- **Signal (user proposal):** B_sig limits only; tt cross-section lnN on the signal; theory variations (muF, muR, PDF + alpha_s, ISR, FSR) normalized at generator level (sum of weights over all generated events), so they keep the acceptance effect and drop the inclusive cross-section effect covered by the lnN. The previous chain normalized the signal to a 5 fb reference and converted to B_sig with the central sigma(tt) (no tt uncertainty in the fit), with raw theory weights.

## 2026-11-27 (mass points: mA interpolation as in the previous study, user)

- **Decided (user), S2 of `PLAN_Signal.md`:** the mA interpolation of `SignalRegionStudyV4` (docs/interpolation/WORKFLOW.md) on the 23 generated MHc130 points, reduced to fits in mA at mH+ = 130 GeV (the previous (mH+, mA) surfaces need the seven mH+ studies; 2024 has only 130 GeV), with the previous model choices, deltas, LOO closure and within-study RMS uncertainties.
- **Gate (user):** check the size of the interpolation (modelling) uncertainties first; if large, use only the simulated mass points until the full simulation exists. Passed 2026-11-28.

## 2026-11-27 (method and mu mu mu A candidate, user)

- **Decided (user):** the limits use the binned shape method of B2G-25-013 `ChargedHiggsAnalysisV3/SignalRegionStudyV4` (`python/makeBinnedTemplates.py`, `binned_template_core.py`, `template_utils.py:298`): DCB fit of the signal per mass point -> x0, sigma_eff = sqrt((sigma_L^2 + sigma_R^2) / 2); window x0 +- 10 sigma_eff (lower edge >= 12 GeV); n_core uniform bins in +-5 sigma_eff plus one sideband bin on each side; n_core scanned 15 -> 5 until every background bin has n_eff = round(y^2 / sigma^2) >= 5 (autoMCStats rule). First with the Baseline selection (SR without ParticleNet), then the ParticleNet selection with the same templates.
- **Decided (user):** mu mu mu A candidate: nominal is the previous rule (`SignalRegionStudyV4/python/preprocess.py:327` `pairing_for`): the higher-mass opposite-sign pair iff mH+ >= 100 GeV and mA >= 60 GeV, else the lower-mass pair. Other options are studies only:
  - (1) per mass hypothesis, the pair inside the window x0 +- 10 sigma_eff, with a rule (closest to x0) or a separate category when both pairs are inside; every event enters once, so the Poisson likelihood stays valid;
  - (2) 2D (m_low, m_high) template, unrolled (equivalent to (1) plus the both-inside category, sparse);
  - (3) both candidates stacked in one template (user's idea): breaks the independence of the entries only for events with both pairs in the window; would need event-level toys to calibrate the test statistic; cross-check at most.
  - Inputs needed: per signal mass point and background, both pair masses per event (2D histogram or tree) and the generator-matched A pair, to get the fraction with both pairs in the window and the signal-efficiency gain over the nominal rule.
