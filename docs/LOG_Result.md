# LOG: Result

Decisions and findings for the Results section of AN-26-267 (expected limits, Combine diagnostics). Newest entry first.

## 2026-12-02 (AN: B2G statistical tests with the ParticleNet pass / fail datacards, an-writer)

- **AN** `Sections/Result.tex` `ssec:Impacts` rewritten: the tests with the ParticleNetPF datacards (Combined, Asimov,
  MA30/60/90/110) are the primary ones; the Baseline results are kept as one reference sentence per paragraph (impacts,
  pulls and constraints, injection, backgrounds x10, Asimov GoF); the SB eemu data GoF is unchanged. Shape-template
  paragraph: states that the drawn templates are the Baseline ones, pass / fail not drawn (new TODO, PLAN 6.1).
  `ssec:LimitsPN`: the PLAN 6.1 TODO (B2G tests with the pass / fail datacards) removed and replaced by a pointer to
  `ssec:Impacts`; `ssec:Feasibility`: caveat "tests not yet run" replaced by the pointer.
  `Appendix/Result.tex`: intro (pass / fail first, dimuon-mass-only as the reference selection); new label
  `ssec:appendix_impacts` with `fig:app-ImpactsPF` (full impacts incl. prop_bin, top 25) and the Baseline impacts figure
  `fig:SystImpacts` moved here from SystUnc (label kept); new `tab:app-FitDiagConstraintsPF`, `tab:app-InjectionPF`
  (16 tests + 4 x10), `fig:app-InjectionPFSummary`, `fig:app-InjectionPFExample` (MA30 r0, MA90 med; pull and dr),
  `fig:app-InjectionPFBkgx10` (summary, MA30 r0 pull and dr); Baseline tables / figures relabelled "reference selection".
  `Sections/Introduction.tex` (scope: tests with pass / fail and Baseline; TODO narrowed to 6.2, 6.4),
  `Sections/Conclusion.tex` (PF impact sentence; new paragraph "Statistical tests"; caveat and next steps updated; TODO
  narrowed), `Sections/ChangeLog.tex` (item dated 2026-12-02; "Not yet included" updated).
  Figures copied: `Figures/SystUnc/2024/ParticleNetPF/MHc130_MA{30,60,90,110}{,_noMCStat}.png`,
  `Figures/Result/2024/injection/ParticleNetPF/{summary,MHc130_MA30_r0_{pull,dr},MHc130_MA90_med_{pull,dr}}.png`,
  `Figures/Result/2024/injection_bkgx10/ParticleNetPF/{summary,MHc130_MA30_r0_{pull,dr}}.png` (from
  `SignalRegion/plots/AN/2024/{impacts,injection,injection_bkgx10}/ParticleNetPF/`, 2026-12-02 07:39 / 07:47).
- **Sources** (read with python3, 2026-12-02): `SignalRegionStudy/results/json/{fitdiag,impacts_asimov,gof,injection,
  injection_bkgx10}/ParticleNetPF/mc-signal/MHc130_MA*.Combined.*.json` (SRS d9a86da / d60e7a9; datacards
  `SKNanoOutput/SignalRegionStudy/2024/HcToWAPNet_v1/templates/MHc130_MA*/ParticleNetPF/mc-signal/2024/Combined/`);
  `results/json/points/ParticleNetPF/mc-signal/` (median expected r 0.188 / 0.279 / 0.723 / 0.262); bin counts from the
  pass / fail `binning.json` (35 / 40 / 66 / 58); MA30 r0 toys from
  `/mnt/SKNanoOutput_Run3/.../MHc130_MA30/ParticleNetPF/.../combine_output/injection/fitDiagnostics.inj_r0_s*.root`
  (NanoV15 ROOT, read only).
- **Numbers:** fits status 0 / covQual 3 everywhere; r = 1 -0.197/+0.223, -0.211/+0.233, -0.392/+0.415,
  -0.210/+0.234 (0.66-0.92 x Baseline; MA90 / others 1.8-1.9). s+b constraints nonprompt_mu 0.76 / 0.69 / 0.54 / 0.57,
  nonprompt_el 0.99 / 0.92 / 0.72 / 0.80, np_migration_SR3Mu 0.97 / 0.95 / 0.84 / 0.65, SR1E2Mu 0.98 / 0.97 / 0.86 /
  0.98, others >= 0.89 (pileup MA60). b-only pulls up to +1.90 (MA30 Norm_others), r = 1 is 5.3 / 3.6 / 1.4 / 3.8 x
  the median expected r. Injection: 15 of 16 tests pull mean -0.12..+0.04, width 0.97-1.09, |<r - r_inj>| <= 8% of its
  spread; failures r0 6.0 / 6.8 / 0.2 / 3.2%, <= 1.2% with signal. Backgrounds x10: pull means -0.18 +- 0.05 (MA30),
  +0.06, +0.09, -0.04; widths 0.98-1.05; failures 2.4 / 0.4 / 0 / 0.2%; MA30 <r - r_inj> -0.029 +- 0.010 vs spread
  0.218 (13%). Asimov GoF p = 1, toy medians 37.5 / 42.4 / 67.0 / 62.9 vs 35 / 40 / 66 / 58 bins.
- **Finding (MA30, r_inj = 0, not x10):** pull width 0.78 +- 0.03 and <r - r_inj> = -0.022 +- 0.005 (23% of the spread
  0.098). 110 of the 470 converged toys end at -0.06 <= r < -0.03 with median rLoErr 0.010 (others 0.079); all 30
  failures are at r < 0, 18 in the same interval. Written in the AN as consistent with a lower bound of r slightly below
  zero (a bin's expected yield vanishing), not verified bin by bin.
- **Mismatches:**
  - Orchestrator summary and `docs/PLAN_ParticleNet.md` step 6.4: "at MA90 nonprompt_mu and the SR3Mu migration
    constrained to 0.57 / 0.65 (0.568 / 0.646)". These are the MA110 values (impacts postfit half-widths 0.568 / 0.646);
    at MA90 they are 0.540 / 0.832 (impacts) and 0.543 / 0.836 (FitDiagnostics). The AN uses the JSON values.
  - Orchestrator summary of the x10 pull means: +0.046 (MA60), +0.088 (MA90), -0.043 (MA110); the JSONs (07:43-07:46)
    give pull_gauss +0.056, +0.090, -0.039 (raw means +0.054, +0.090, -0.038). AN follows the JSONs.
  - Orchestrator: "all four tests unbiased" at r_inj = 0 etc.; true for the pull means, but the MA30 r0 width (0.78) is
    outside the 0.97-1.09 of the other tests (finding above).
  - Fit-diagnostics MC-stat counts (69-94 with prefit error > 0) differ from the prop_bin* counts of the impacts JSONs
    (74-121), unlike the Baseline (equal except MA30): the per-process parameters have no prefit error in the fit output
    (collectFitDiag.py:29-30). Both stated.
  - `Sections/Result.tex` ssec:LimitsPN keeps an end-of-line `%% src:` comment after a sentence (line ~83, pre-existing);
    not changed.
- **Build** (full, `utils/tdr --style=an`): 195 pages (was 187), no undefined or multiply defined references; 23
  overfull hboxes (the same as before, none from this edit), 3 "Float too large" in Appendix/BkgEst.tex. Not committed.
- **Open:**
  - MA30 r_inj = 0 injection width 0.78 and the accumulation of r at -0.04: confirm the lower bound (which bin /
    process), and whether B2G needs an action (PLAN 6.1). The x10 MA30 pull mean -0.18 +- 0.05 (4 standard errors; bias
    13% of the spread of r): B2G page gives no threshold; decision on whether it needs follow-up (user / Combine
    contact, PLAN 6.1).
  - Shape-nuisance templates of the pass / fail categories not drawn (plotSystShapes.py for ParticleNet /
    ParticleNetFail) (PLAN 6.1).
  - Impact of `CMS_B2G25013_interp_eff_pnet_*` at an interpolated grid point (not in the mc-signal datacards) (PLAN 6.3).
  - Unchanged user decisions: feasibility verdict (PLAN 6.4), nonprompt migration size envelope vs TT-only (PLAN 6.2,
    LOG_SystUnc), tt cross-section reference (placeholder 1.044); grouped uncertainty breakdown (PLAN 6.3); combination
    (PLAN 6.2).

## 2026-12-01 (AN: abstract, Introduction, Conclusion, ChangeLog for the pass / fail result; full build, an-writer)

- **AN** `AN-26-267.tex` abstract (scope extended by the orchestrator to the abstract block only): the PLAN 5 TODO and the
  Baseline-only numbers replaced by the pass / fail result on the grid (graph neural network parametrized in mA, two
  categories, 0.72-1.7e-6 away from the Z, 4.1e-6 near it; median ratios to B2G-25-013 0.92 / 1.14 / 0.85 for mA < 80,
  80-100, >= 100 GeV); luminosity now 109.8 /fb (as Result.tex); 199 words (macros and inline math as one word).
  `Sections/Introduction.tex`: scope paragraph names the three template sets, the grid extension of the ParticleNet
  requirement and the pass / fail grid limits as the main result; TODO narrowed to the B2G tests with the pass / fail
  datacards (6.1), combination (6.2), verdict (6.4). `Sections/Conclusion.tex`: ParticleNet nuisance sentence with the
  migration-size TODO; "Expected limits" renamed "with the dimuon mass alone"; new paragraph "Pass and fail categories
  on the scan grid" (efficiency model, MC-point and grid limits, closure, ratio to Baseline, B2G comparison, caveats);
  next steps rewritten (grid done; B2G tests / impacts with PF cards, migration size, tt cross section, combination,
  breakdown, verdict). `Sections/ChangeLog.tex`: three v1 items (ssec:PNInterp, ssec:PNPassFail, ssec:SystPN), results
  item extended, "not yet included" list updated.
- **Sources:** all numbers from `Sections/{Result,TmpCnstrct,SystUnc}.tex` and their src lines; re-checked with python3
  on `SignalRegionStudy/results/json/BR/2024/limits.2024.Asymptotic.{ParticleNetPF[.interp-signal],Baseline.interp-signal}.json`
  and the B2G-25-013 JSONs (min / max off Z 0.722 / 1.657e-6; max 4.147e-6; PF / Baseline 0.519-1.053, median 0.694;
  closure 0.964-1.109; B2G medians 0.919 / 1.141 / 0.849, Baseline 1.346 / 1.687 / 1.219): all reproduce.
- **Mismatch:** the grid maximum 4.147e-6 is at both MA91 and MA91p5 (equal values); Result.tex (ssec:LimitsPF) says
  "at mA = 91 GeV". The Conclusion says 91-91.5 GeV; Result.tex not changed (outside scope).
- **Build** (full, `utils/tdr --style=an`): 187 pages (was 178), no undefined or multiply defined references or
  citations, no label fixes needed; 23 overfull hboxes (max 16.5 pt; none from this edit; the ChangeLog one at the
  unchanged templates item), 3 "Float too large" in Appendix/BkgEst.tex. PDF
  `docs/AN-26-267/build/AN-26-267_temp.pdf`. Not committed.
- **Open:** nonprompt migration size envelope vs TT-only (user, LOG_SystUnc; TODO in Conclusion); feasibility verdict
  (user, PLAN 6.4); tt cross-section reference (user, placeholder 1.044); B2G tests and ParticleNet-nuisance impacts with
  the pass / fail datacards (PLAN 6.1, 6.3); combination option (PLAN 6.2).

## 2026-12-01 (AN: ParticleNet pass / fail limits, MC points and 376-point grid, an-writer)

- **AN** `Sections/Result.tex`: intro names the three template sets and states that the pass / fail limits on the scan
  grid are the main expected result (Baseline and pass-only kept as references; framing requested by the orchestrator).
  New `ssec:LimitsPF` (after `ssec:LimitsFineGrid`) with `tab:ExpLimitsPF` (23 MC points: Combined median, 68/95%,
  single channels, interp median at the same mass, ratios to pass-only / Baseline / B2G-25-013) and
  `fig:ExpLimitsPFInterp` (brazil_{Combined,SR1E2Mu,SR3Mu}_ParticleNetPF_interp); `ssec:LimitsPN`: the "not yet built"
  sentence replaced (pass-only grid not produced, PLAN_ParticleNet 5.5) and the 376-grid TODO removed; B2G-test TODO kept
  (now "pass / fail datacards"). `ssec:Feasibility`: new PF paragraph and `fig:CompareMethodsInterp`
  (compare_methods_interp). Method / nuisances referenced to `ssec:PNPassFail`, `ssec:PNInterp` (TmpCnstrct) and
  `ssec:SystPN` (SystUnc), written in parallel by other agents (undefined in the section build).
- **Sources** (all recomputed with python3 from the JSONs, 2026-12-01; script logic: ratios at the same keys, B2G curve
  as `plotLimits.py:92-112`): `SignalRegionStudy/results/json/BR/2024/limits.2024[.ch].Asymptotic.ParticleNetPF[.interp-signal].json`
  (19:05, SRS eef0eb8), `...ParticleNet.json` (12:35), `...Baseline[.interp-signal].json` (v3); `configs/grid.json` (groups).
  Datacards checked: local `HcToWAPNet_v1/templates/MHc130_MA90/ParticleNetPF/mc-signal/2024/Combined/datacard.txt`
  (np_migration lnN pass 1.20 / 1.16, envelope) and `MHc130_MA64/ParticleNetPF/interp-signal/` (interp_eff_pnet lnN).
  Figures copied from `SignalRegion/plots/AN/2024/limits/` (19:06; md5 84fc97e5, 2bbc3a0b, cfa19a0b, 563db53e). The
  existing 11 limit PNGs in the AN are byte-identical to the 19:06 regeneration.
- **Numbers quoted:** MC points Combined 0.73e-6 (MA15) - 1.6e-6 off Z (mA < 80 or >= 100), 3.6e-6 (MA90), 2.2e-6
  (MA95); PF / pass-only 0.89-0.99 (median 0.96), e mu mu 0.76-0.99, mu mu mu 0.92-0.98; PF / Baseline 0.55-0.77 (0.67),
  e mu mu 0.56-0.89 (MA15 0.89, the pass-only 1.18 resolved), mu mu mu 0.59-0.81; band +42-62% / -29-37%. Grid: closure
  0.96-1.11 (median 1.01), e mu mu 0.94-1.09, mu mu mu 0.94-1.18; Combined 0.72-1.7e-6 off Z (mA < 80 or > 100), max
  4.1e-6 at MA91, band +41-64% / -29-37%; PF / Baseline interp 0.52-1.05 (0.69), e mu mu 0.49-1.11 (0.74), mu mu mu
  0.52-0.95 (0.71); smoothness median 2.9% / max 13.5% (Baseline 3.5% / 21%), 89 steps > 5%. vs B2G-25-013: MC points
  0.61-1.04 (median 0.89, 16 of 20 below 1) outside MA85-95, 1.10-1.12 at MA85-95; grid medians 0.92 (mA < 80,
  0.66-1.31, 242/310 below 1), 1.14 (80 <= mA < 100; 1.17 in 82.5-97.5), 0.85 (mA >= 100, 0.74-1.07, 22/26 below 1);
  Baseline 1.35 / 1.69 / 1.22.
- **Mismatches with the entry below:** (1) the B2G ranges there are mA < 80, 80 <= mA < 100, mA >= 100 (the medians
  1.141 / 0.849 reproduce only with these boundaries; with 80-100 inclusive / > 100: 1.138 / 0.844); the AN states the
  boundaries. (2) "PF / Baseline >= 1 only in the group around mA = 18.4": Combined > 1 at 18.3, 18.4 (seed 18.5) and
  18.8 (seed 19.0 group); e mu mu at 18.3-18.9 (two groups). (3) "steps at group boundaries": only 33 of the 89 PF steps
  > 5% are at the 87 group boundaries (56 inside groups), though boundaries are over-represented (38% vs 19% of steps);
  AN states the counts, no cause asserted. (4) The direct-MC ParticleNetPF JSON (19:05) includes the nonprompt
  migration lnN (envelope), unlike the setup of the first pass / fail entry ("no migration nuisance yet").
- **Interpretation stated with care:** the explanation of the worse closure (seed working point / background templates
  in the interp window and the eps model vs the MC point's own window, WP and simulated signal) is from
  PLAN_ParticleNet 5.1-5.5, not a dedicated study.
- Build (section only): no errors; undefined references only to other sections. Not committed.
- **Open:** B2G statistical tests (fitdiag, impacts, injection, GoF) with the ParticleNetPF datacards at MA30/60/90/110
  (PLAN 6.1); feasibility verdict (user, PLAN 6.4); nonprompt migration size envelope vs TT-only (user, LOG_SystUnc);
  abstract / Introduction / Conclusion / ChangeLog still quote Baseline and pass-only numbers (later agent); Combine
  quantization: several MC-point medians coincide (MA30 = MA50 = 0.935e-6, MA40 = MA45 = MA105 = 1.327e-6) from the
  rRelAcc 0.01 bisection, so the third digit is not significant (two decimals quoted).

## 2026-12-01 (ParticleNet pass / fail, interpolated 376-point grid)

- **Setup** (PLAN_ParticleNet 5.5 / 6.3, option A with the Baseline seeds): method ParticleNetPF, signal source
  interp-signal; each seed's backgrounds with its own working point (pass and fail), members' signal = Baseline
  parametric shape x Baseline yield x eps (pass) or (1 - eps) (fail) with the threshold-aware eps model,
  CMS_B2G25013_interp_eff_pnet_* lnN, scale / resolution = hypot(Baseline, cut-induced) (`LOG_TmpCnstrct.md`,
  `LOG_SystUnc.md`), nonprompt migration lnN (envelope). Condor cluster 2257258 (87 groups, all return 0) + the MA64
  test group; inputs from the KNU re-copy (`LOG_Computing.md`). Per-point JSONs
  `SignalRegionStudy/results/json/points/ParticleNetPF/interp-signal/` (376), merged
  `results/json/BR/2024/limits.2024[.SR1E2Mu|.SR3Mu].Asymptotic.ParticleNetPF.interp-signal.json` (376/376) and the
  direct-MC `...ParticleNetPF.json` (23/23).
- **Closure (median r, interp / direct MC at the 23 simulated points):** Combined 0.964-1.109 (median 1.015), e mu mu
  0.944-1.093 (1.007), mu mu mu 0.944-1.177 (1.021); largest at MA55 (1.109 Combined, 1.177 mu mu mu) and MA40 / MA115
  mu mu mu (1.16). Baseline interpolation for reference: 0.949-1.056 Combined, 0.89-1.08 per channel.
- **Interp PF / Baseline interp:** Combined 0.519-1.053 (median 0.694), e mu mu 0.49-1.11 (0.740), mu mu mu
  0.52-0.95 (0.707); > 1 only at mA = 18.3, 18.4, 18.8 Combined (max 1.053; groups of seeds 18.5 and 19.0) and
  18.3-18.9 e mu mu (max 1.11) (corrected by the an-writer recomputation).
- **Smoothness** (neighbour steps of the Combined median): PF max 13.5%, median 2.9%, 89 steps > 5%; Baseline interp
  max 21%, median 3.5%, 121 > 5%. Of the 89 PF steps > 5%, 33 fall on the 87 group boundaries (where the seed's
  background templates change) and 56 inside groups: boundaries are over-represented (38% vs 19%) but not the only cause.
- **vs B2G-25-013 published expected** (Combined): PF / B2G-25-013 median 0.919 for mA < 80 (0.66-1.31), 1.141 for
  80 <= mA < 100 (1.165 inside the published ParticleNet window 82.5-97.5), 0.849 for mA >= 100; Baseline 2024 / B2G-25-013
  medians 1.35 / 1.69 / 1.22.
- **Plots** (`SignalRegion/python/plotLimits.py`): `brazil_{Combined,SR1E2Mu,SR3Mu}_ParticleNetPF_interp`,
  `compare_methods_interp` in `SignalRegion/plots/{AN,PW}/2024/limits/`.

## 2026-12-01 (ParticleNet pass / fail categories, MA15-125)

- **Setup** (user proposal, PLAN_ParticleNet step 6): per point and channel the pass templates (method ParticleNet) and
  the fail templates (method ParticleNetFail: LR_modified < threshold, same window and working point, own adaptive
  binning) combined with combineCards (method ParticleNetPF, `SignalRegionStudy/python/combinePassFail.py`); nuisances of
  the same name correlated between the two; no pass/fail migration nuisance in these first numbers (the
  ParticleNetPF JSONs were later rerun with the envelope migration lnN, LOG_SystUnc 2026-12-01; the ratios below are
  the first run). Local run (container
  CMSSW_16_0_0), workdir `/mnt/SKNanoOutput_Run3/SignalRegionStudy/2024/HcToWAPNet_v1`; per-point JSONs
  `SignalRegionStudy/results/json/points/{ParticleNetFail,ParticleNetPF}/mc-signal/`.
- **Expected limits (median r), ratios over the 23 points:** PF / pass-only 0.888-0.980 (median 0.952) Combined,
  0.755-0.976 e mu mu (largest gain at MA15), 0.917-0.982 mu mu mu; PF / Baseline 0.551-0.764 (median 0.668) Combined,
  0.560-0.893 e mu mu, 0.594-0.811 mu mu mu. MA90 Combined: Baseline 1.164, pass 0.734, fail 2.797, PF 0.695.
- **Yield closure** (`passfail.json` per point, vs the HcToWABTagEff_v3 Baseline templates): pass + fail = Baseline to
  < 0.1% for signal, WZ, ZZ, ttZ, ttH, others; differences only in processes with negative-weight events (conversion up to
  +23% at MA70 e mu mu and 1.63 vs 0.70 events at MA90 mu mu mu; tZq <= 7% on < 2 events; nonprompt <= 2.7% at MA20 e mu mu):
  the per-bin zero handling acts on pass and fail separately.

## 2026-12-01 (AN: ParticleNet limits, comparison with B2G-25-013, scope texts, an-writer)

- **AN** `Sections/Result.tex`: intro names both template sets; new `ssec:LimitsPN` with `tab:ExpLimitsPN` (Combined median,
  68/95% intervals, single channels, Baseline median, ratios to Baseline and to B2G-25-013) and `fig:ExpLimitsPN`
  (brazil_{Combined,SR1E2Mu,SR3Mu}_ParticleNet); `ssec:Impacts` states that the B2G tests use the dimuon-mass-only
  templates; `ssec:Feasibility` adds the ParticleNet comparison and `fig:CompareMethods` (compare_methods.png).
  `Sections/Introduction.tex` scope, `Sections/Conclusion.tex` (new "ParticleNet" paragraph, next steps),
  `Sections/ChangeLog.tex` (v1 items, "not yet included" list) updated. `Sections/BkgEst.tex`: two TODOs now point to the
  post-cut composition in `ssec:OnZTemplates`.
- **Sources:** `SignalRegionStudy/results/json/BR/2024/limits.2024[.SR1E2Mu|.SR3Mu].Asymptotic.{ParticleNet,Baseline}.json`
  (12:35), `results/json/pnet/2024/summary.json#ratio_pnet_reference, reference_exp0`; figures from
  `SignalRegion/plots/AN/2024/limits/` (12:35; the Baseline figures already in the AN are byte-identical to the 12:35
  regeneration).
- **Numbers:** Combined PN / Baseline 0.563 (MA50) - 0.854 (MA15), median 0.708; median limits 0.82e-6 (MA15) - 1.68e-6
  (MA115) off MA80-95, 3.64e-6 at MA90, 2.23e-6 at MA95; 68% band +42-67% / -29-39%; vs B2G-25-013 0.622-1.108 (median
  0.945, 14 of 20 below 1) outside MA85-95, 1.135-1.183 at MA85-95.
- **Finding:** single channels PN / Baseline 0.57-0.90 (e mu mu) and 0.60-0.88 (mu mu mu) except **SR1E2Mu MA15 = 1.18**
  (1.82e-6 vs 1.54e-6): 2.0 background events after the cut, eps_B 22%, nonprompt shape -> lnN. Stated in the AN.
- **Not changed (outside the an-writer scope):** the abstract in `AN-26-267.tex` still quotes Baseline-only results and
  carries the TODO to add ParticleNet and update the limit range / B2G comparison.
- Build: 178 pages (was 166), no undefined or multiply defined references. Not committed.
- **Open:** B2G tests (fitdiag, impacts, injection) with the PN datacards (PLAN 6.1); PN limits on the 376-point grid
  (PLAN 5.2, 6.1); low post-cut statistics (user); abstract update (user / AN repository).

## 2026-12-01 (ParticleNet expected limits, MA15-125)

- **Setup:** networks v2 belowZ/onZ (5 folds), friend scores `v2_belowZ_onZ` on the production
  `Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWAObj`; LR_modified cut at the fixed 20% background working
  point (user, 2026-12-01; P12), then the Baseline templates / datacards / AsymptoticLimits (SignalRegionStudy
  docs/PORT.md section 11). Source: `SignalRegionStudy/results/json/pnet/2024/summary.json`, per-point
  `results/json/points/ParticleNet/mc-signal/<mp>.json`.
- **Result:** Combined expected B_sig limit, ParticleNet / Baseline = 0.56-0.85 (median 0.70; MA15 0.85, MA50 0.56,
  MA60 0.77: 1.444e-6 vs 1.870e-6). Versus B2G-25-013 published expected: 0.62-1.06 for MA15-80, 1.14-1.18 for MA85-95.
  eps_B 0.200-0.227, eps_S 0.54-0.76 per channel.
- **Finding:** low post-cut background statistics: floor binning fallback (n_core 5) in most channel-points, min
  n_eff per bin 2-14, conversion (and at low mA nonprompt, tZq) shapes -> lnN. Open: whether this is acceptable or the
  WP / binning need revisiting (user keeps the 20% WP).
- **aboveZ (MA100-125)**, network v2 aboveZ (test AUC 0.833-0.839 over the folds; window AUC all-bkg 0.78-0.83, max dCor
  0.12; min train/test KS p 0.03), scores `v2_aboveZ` (`chain.json particlenet.scores.tags`, per-point score tag):
  Combined / Baseline 0.68-0.84, versus B2G-25-013 0.79-1.11; n_core 7-15, shape -> lnN only for conversion (as Baseline). All 23 points: 0.56-0.85.
- **Pending:** AN subsection; copy of the score friends to /pnfs (chain.json default base) for KNU runs.

## 2026-12-01 (AN: SB eemu GoF with the full shape systematics; redundancy fixes, an-writer)

- **Result.tex** (`ssec:Impacts`, SB eemu GoF): model description rewritten (templates from the `SB_2E1MU_<lane>` RNTuples
  of SKNano 1114328; SR1E2Mu nuisances without the signal-only ones: 9 lnN incl. conversion SF 23%, 18 shapes;
  electron SFs on both electrons, `TriLepton.cc:758-764`; autoMCStats 5 as the SR). lnN-proxy text, one-electron remark
  and the TODO "systematic lanes for e e mu" removed. `tab:SBeemuGoF` from `sb_eemu.json` (2026-12-01 08:20):
  q_data 6.8 / 12.6 / 8.6 / 5.9 / 4.6, toys 13.0+-5.3 / 8.9+-4.1 / 11.2+-4.5 / 5.1+-3.2 / 1.9+-1.8, p 0.91 / 0.18 / 0.69 /
  0.34 / 0.094 (Gaussian 0.88 / 0.18 / 0.72 / 0.39 / 0.072); N_b p binomial +-0.013. N_b paragraph: prefit bins unchanged
  (0.89 / 1.16), btag bc-correlated changes the N_b >= 2 prediction by +-5.4% and N_b = 1 by < 0.2% (shapes.root),
  pulled +0.92 (sigma 0.87). Pull paragraph: nonprompt_mu -0.15 to -1.12 (0.68-0.78), nonprompt_el -0.68 to +0.37
  (0.70-0.89), ttZ +0.07 to +0.37, JES +0.62 in N_jets, others <= 0.31; pileup constrained to 0.78 in m(eemu), all others
  >= 0.90; MC-stat <= 1.19. The "five independent tests, 23%" sentence dropped (all pass). Five GoF PNGs replaced
  (byte-identical to `SignalRegion/plots/AN/2024/SB_eemu/`).
- **Finding:** the unclustered-MET Up/Down templates equal the nominal in every bin of all five cards (no MET in the SB
  selection or observables); muon resolution is also null in m(ee), N_jets, N_b. Stated in the AN for MET only.
- **BkgEst.tex**: SB figures now `Figures/BkgEst/2024/SBeemu/2E1MU_SB_postSF_{pair_mass,trilep_mass,nonZLep_pt}.png`
  (old `2E1MU_TTZ_postSF_*` copies deleted; md5 identical); ZG e e mu figures re-copied (identical). %% src lines moved
  to production `Run2E1Mu_SRTree_RunSyst_HcToWABTagEff` and `eemu.json#SB` (numbers unchanged). The implementation
  paragraph of `ssec:BkgEst_SBeemu` ("histograms only, nominal; systematic variations not run") rewritten: SB RNTuples
  with the SR content and variations, input of the GoF.
- **Dataset.tex** (`ssec:MCmodelling`): MC weight corrected to sigma B L s / sum s with s the sign of the generator weight
  (`AnalyzerCoreWeights.cc:297-317`, `AnalyzerCore.h:336` defaults usesign = true), as `ssec:EventWeights`.
- **Conclusion.tex**: SB eemu GoF removed from the next steps; one sentence with the result (p 0.094-0.91) added after the
  B2G tests. **ChangeLog.tex**: "normalization proxies" remark removed. **Appendix/EventSel.tex**: TODO points to the
  `2E1MU_SB_postSF_*` plots.
- Build: 166 pages, no undefined or multiply defined references. Not committed.
- **Open:** none new. Still open: which conversion SF applies to e e mu (PLAN 3.4), chi2 tests of the SB distributions
  (PLAN 3).

## 2026-12-01 (SB eemu fit tests with the full shape systematics)

- **Input:** production `Run2E1Mu_SRTree_RunSyst_HcToWABTagEff` (SKNano 1114328: region SB, `SB_2E1MU_<lane>` RNTuples with
  every SR lane and weight field; `KNU/hcto_prod/submit_sb_eemu.sh`, 3-file test passed: tree weight sum = histogram
  integral). measEEMu.py on it (now on `histutils`): identical numbers (ZG SF 0.648 +- 0.151, SB data / prediction 0.95).
- **Cards** (`SignalRegion/python/sbEEMu.py`, rewritten): templates from the SB RNTuples; every non-signal nuisance of the
  SR1E2Mu config as a shape (18: pileup, muon / electron scale, resolution, ID, reco, trigger, JES, JER, unclustered MET,
  4 b tag, nonprompt el / mu) + lumi / normalization lnN + conversion SF 23%; autoMCStats 5 (as the SR). The lnN proxies
  of 2026-11-30 are gone (both electrons and the e e mu b-tag migrations are now modelled).
- **Saturated GoF** (500 frequentist toys): m(ee) p = 0.91, m(eemu) 0.18, muon pT 0.69, N_jets 0.34, **N_b 0.094**
  (was 0.046 with the proxies; Gaussian 0.88 / 0.18 / 0.72 / 0.39 / 0.07). N_b: the b-tag bc-correlated nuisance pulls
  +0.92 +- 0.87 (moves events from N_b = 1 to >= 2), JES +0.62 in N_jets; nonprompt_mu -0.15 to -1.12, ttZ norm +0.07 to
  +0.37; MC-stat pulls <= 1.19. All five observables pass (p > 0.05).
- Results `SignalRegion/results/2024/sb_eemu.{txt,json}`, plots `SignalRegion/plots/AN/2024/SB_eemu/gof_<obs>.png`.

## 2026-11-30 (AN redundancy pass, an-writer)

- **Request (user):** remove repeated numbers/statements, history narration, resolved or duplicate TODOs, and overlong captions; no change of values, physics content, \ref'd labels, SB eemu subsection, SB eemu GoF paragraph, or ParticleNet subsections. Not committed. Build: 170 -> 166 pages, no undefined or multiply defined references.
- **Dataset:** WZ 12% / no-N_jet sentence -> reference to `ssec:WZCR`; pileup TODO merged into ObjectID's; brilcalc TODO absorbs the SystUnc one (110.11/fb LUM value); `\label{eq:Bsig}` added to the B_sig equation (Result's duplicate equation removed).
- **ObjectID:** bold "proxy SF used only in Z->ee" sentence (repeat), trigger-SF yield numbers (kept in `ssec:TriggerValidation`), repeated "all corrections 0.992/0.957/0.983" sentences (kept once at tab:DiLeptonYields text); tab:DiLeptonYields caption shortened.
- **Trigger:** SR signal-yield variations (kept in `ssec:ExpSyst`) and "trilepton closure not yet checked" (kept in `ssec:TriggerClosure` + TODO); Z->ee proxy description -> reference.
- **EventSel:** region-role recap -> pointer to tab:TriLepRegions; repeated SR composition (53/56/31%) and r=1 normalization; trigger-safe thresholds -> reference; UParT/DeepJet repeat; PUPPI / b-tag WP TODO (dups of ObjectID l.453 and Appendix appendix:BTaggingWP); tab:SRYields caption shortened; "is to be used" -> "is used".
- **BkgEst (outside SB eemu):** SR minor fractions in text (table keeps them); "No prescale values" paragraph (repeat of Dataset and FkPrompt); top-pT repeat; W-region "planned uncertainty" narration; "no bin negative" repeat; previous-analysis eps_p and lnN-uncertainty repeats (kept in FkChanges); "method revised" and "prompt subtraction revisited" repeats; closure diagnostics paragraph reduced to what is not in tab:FRClosureDiag; ZFake/WZ overlap sentence (kept in WZCR); ConvSF earlier-production history; WZ previous-analysis repeat; three stale "V2 production" comments (also 3 in Appendix/BkgEst.tex); nonprompt-correlation TODO (dup of SystUnc PLAN 6.2); two eta_SC caption sentences shortened.
- **SystUnc:** previous-analysis nonprompt paragraph (kept in BkgEst FkChanges); WZ derivation -> reference; lumi-value repeat; pileup, trigger-closure and grouped-breakdown TODOs (dups); previous-analysis trigger 3/2% (kept in Trigger); constraints paragraph -> reference to `ssec:Impacts` (its "why" clause moved there); sigma(tt) TODOs of Result and Conclusion merged into the SystUnc one.
- **Result:** HybridNew TODO (dup of Appendix/Result.tex), B_sig equation (now Eq. eq:Bsig in Dataset), lumi 1.6% repeat and CMS-DP TODO (in SystUnc), lumi-2.0% and earlier-ConvSF limit-history paragraphs, template-fluctuation numbers (kept in TmpCnstrct), smoothing TODO (dup of TmpCnstrct), scan steps (tab:ScanGrid), impacts and r-uncertainty repeats (kept in ssec:SystImpacts); injection-test caveat reworded to current state.
- **TmpCnstrct:** end-of-line `%% src` moved to its own line.
- **Left in place (unsure):** Summary "Next steps" still lists the blinded SB eemu GoF as future work (stale; for today's SB eemu step); Dataset l.122 (`w/sum w`, generator weight) vs ObjectID ssec:EventWeights (sign of the generator weight) describe the MC normalization differently, not harmonized (check SKNano `MCweight(usesign)`); comparisons with the previous analysis kept where they are the only statement.

## 2026-11-30 (AN: SB eemu GoF results, an-writer)

- **AN edited:** `Sections/Result.tex` GoF paragraph of `ssec:Impacts` (SB eemu test replaces the PLAN 6.1 TODO; new `tab:SBeemuGoF`, `fig:SBeemuGoF`; N_b discussion; `%% TODO (PLAN 6.1)` for e e mu systematic lanes); `Sections/BkgEst.tex` (GoF pointer, SB plots relabelled "SB", regenerated 22:56, AN copies md5 identical); `Sections/ChangeLog.tex`, `Sections/Conclusion.tex` TODO comment. Model as in the entry below: conversion x e e mu SF 0.65, 11 experimental lnN proxies above 1e-3 from the v3 SR1E2Mu MA90 card (lepton scale / resolution and unclustered MET below the cut, absent), 500 toys.
- **Figures:** `SignalRegion/plots/AN/2024/SB_eemu/gof_*.png` (22:59) -> `docs/AN-26-267/Figures/Result/2024/SBeemu/` (md5 identical).
- **Mismatches:** (1) Gaussian p of muon pT is 0.6749 (`sb_eemu.json`) = 0.67 (entry below fixed). (2) `plotSBeemu.py` docstring says "Gaussian fit of the toy distribution"; the code (l. 47-48) uses the toy mean and std, as the AN says. (3) `sbEEMu.py` docstring lists lepton scale / resolution and unclustered MET among the proxies; they are absent from the cards. (4) autoMCStats threshold 10 in the SB cards vs 5 in the SR cards (stated in the AN). (5) The m(ee) card has conversion 6.71 vs 6.19 in the other four (data / prediction 0.9508 vs 0.9516), most likely negative fine bins of the conversion template set to 1e-4 by `rebin()` (sbEEMu.py:78-81); negligible.
- **Open (PLAN 6.1):** e e mu systematic lanes (RunSyst for 2E1MU) to replace the proxies and treat both electrons, then repeat the GoF (N_b first). Conclusion may summarize the SB GoF.

## 2026-11-30 (SB eemu fit tests: blinded GoF measurement region, user)

- **User:** the e e mu "ttZ CR" is renamed **SB eemu** (nonprompt 57%, ttZ 18%); "perform the fit tests".
- **Cards:** `SignalRegion/python/sbEEMu.py` -> `SKNanoOutput/SignalRegionStudy/2024/SB_eemu/<obs>/` (production
  Run2E1Mu_HcToWABTagEff). Processes as the SR cards (nonprompt, WZ, ZZ, ttW, ttZ, ttH, tZq, conversion x e e mu ZG SF 0.648,
  others) plus a dummy signal (1e-6 x ttZ, r = 0 frozen: background-only model). Nuisances: lumi 1.016, SR normalization lnN,
  conversion SF 23%, nonprompt el / mu shapes (fake-rate lanes), autoMCStats 10; **experimental uncertainties as lnN proxies**
  (normalization effect per process of each experimental shape nuisance in the v3 SR1E2Mu MA90 card): the e e mu histograms
  have the Central lane only, so b-tag migrations between N_b bins (and other shape effects) are not modelled.
  Observables / bins (>= 15 expected per bin): m(ee) 13, m(eemu) 9, muon pT 11, N_jets 5, N_b 2.
- **Fits:** `SignalRegion/scripts/runSBeemu.sh` (local Combine): MultiDimFit background-only with robustHesse (FitDiagnostics
  hangs in Hesse with the frozen POI), saturated GoF on data and 500 frequentist toys (5 seeds x 100).
  Results `SignalRegion/results/2024/sb_eemu.{txt,json}`, plots `SignalRegion/plots/AN/2024/SB_eemu/gof_<obs>.png`
  (`SignalRegion/python/plotSBeemu.py`).
- **Saturated GoF p-values:** m(ee) 0.92, m(eemu) 0.17, muon pT 0.63, N_jets 0.28, **N_b 0.046** (Gaussian 0.89 / 0.18 /
  0.67 / 0.36 / 0.03). N_b: data / prediction 0.89 in N_b = 1 (478 vs 535, nonprompt 64% of the bin) and 1.16 in N_b >= 2
  (173 vs 149, ttZ 43%); the nonprompt variations are almost pure normalization and the b-tag proxies cannot move events
  between the bins. 5 observables: one p ~ 0.05 has ~23% probability.
- **Pulls (background-only):** nonprompt_mu -0.15 to -1.12 (constraint 0.67-0.78), nonprompt_el -0.67 to +0.39, ttZ
  normalization +0.08 to +0.50, all others |pull| <= 0.31; MC-stat pulls <= 1.17. Prefers less nonprompt (data / prediction 0.95).
- **Open:** systematic lanes in e e mu (next production: RunSyst for 2E1MU, so b-tag / JES shapes replace the proxies; analyzer
  key kTTZ -> SB name), a second-electron treatment of the electron ID / reco proxies.

## 2026-11-29 (AN Results on the v3 limit inputs, an-writer)

- **Inputs:** SignalRegionStudy b322809, output tag `HcToWABTagEff_v3` = v2 (lumi_2024 1.016) + ConvSF of the final TriLepton production (user 2026-11-29, `LOG_BkgEst.md`), run locally: `results/json/BR/2024/limits.2024[.SR1E2Mu|.SR3Mu].Asymptotic.Baseline[.interp-signal].json` (2026-11-29 11:19), `results/json/points/Baseline/{mc-signal,interp-signal}/`, `fitdiag/`, `impacts_asimov/`, `gof/` (11:21-11:22); `SignalRegion/plots/AN/2024/limits/comparison.txt` (11:19, main repo 8cdeae5). v2 values from `git -C SignalRegionStudy show b322809~1:...`.
- **Limits (v2 -> v3):** Combined exp0 max change 0.51% (MA55 1.899e-6 -> 1.889e-6); exp-2 / exp-1 / exp+1 / exp+2 max 0.24 / 0.17 / 0.59 / 0.00%; SR1E2Mu unchanged; SR3Mu exp0 max 0.84% (MA125 4.612e-6 -> 4.574e-6). `tab:ExpLimits`: MA55 median 1.90 -> 1.89, 68% upper 2.73 -> 2.75; MA125 mu mu mu 4.61 -> 4.57. Ranges unchanged (0.96-2.3e-6 off Z, 5.8e-6 / 3.4e-6 at MA90 / 95, band 41-53% / 29-33%).
- **Comparison table:** MA55 2024 1.90 -> 1.89, ratio 1.16 -> 1.15 (comparison.txt 1.157 -> 1.151). Ratio range 1.06-1.65, median 1.25, 13 of 20 below 1.35, ParticleNet window 1.64-1.81, Baseline-vs-Baseline 1.18-1.27: unchanged.
- **Fine grid:** unchanged at the quoted precision (max 6.94e-6 at MA91-91.5; 0.88-2.44e-6 off Z; neighbour changes 21% / 4%, 10% / 2%; B2G ratio 0.83-1.81 median 1.33, window 1.54-1.96 median 1.73). Interp/MC closure at the 23 points: Combined 0.949-1.051 -> 0.949-1.056 (MA55), so "within 6%, 0.95-1.06" in Result, TmpCnstrct and Summary.
- **Impacts:** same ranking; MA60 nonprompt_mu 0.0721 -> 0.0720, prop_bin max 0.0519 -> 0.0518, MA90 nonprompt_el 0.1010 -> 0.1009. **FitDiagnostics:** constraints and pulls change in the 4th decimal (MA110 nonprompt_mu 0.592 -> 0.591, MA60 b-only pull +1.2364 -> +1.2366). **GoF (Asimov):** toy medians 21.9 / 28.3 / 34.0 / 34.9 -> 22.2 / 27.9 / 34.0 / 34.8, p = 1.
- **Injection:** not rerun (v2 datacards; `SignalRegion/python/plotInjection.py:29-31`); the injected r values (median and +-1 sigma at MA30/60/90/110) are identical in v3 to 4 decimals (stated in `Sections/Result.tex`, `Appendix/Result.tex`).
- **Low-mA fluctuations:** v3 MA30 SR1E2Mu conversion 4.64 +- 4.61 -> 4.63 +- 4.60 (total 9.90 -> 9.89); text values (4.6 +- 4.6, 9.9) unchanged.
- **Mismatches:** (1) `tab:CompareB2G25013` had B2G-25-013 MA50 = 1.54; the JSON value 1.5347e-6 -> 1.53 (fixed). (2) `Figures/SystUnc/2024/MHc130_MA{30,60}_noMCStat.png` were the v2 renderings: resolved, the AN copies are now md5-identical to the v3 PNGs in `SignalRegion/plots/AN/2024/impacts/` (checked 2026-11-30).
- **Open:** CMS-DP-2026-003 bib entry, ttbar xsec reference (user), F-test confirmation, HybridNew, uncertainty breakdown, LEE, ParticleNet. (ttZ-CR GoF: done 2026-11-30 as SB eemu.)

## 2026-11-29 (user decision: ttZ CR as blinded-GoF measurement region, an-writer)

- **Decided (user):** "ttZ region serve as blinded gof region". The ttZ CR (e e mu; renamed SB eemu 2026-11-30) is the measurement region of the blinded GoF test of `docs/CMS/B2G_StatisticsRecommendations.md`. AN `Sections/Result.tex` GoF paragraph states the decision.
- Observable, binning, nuisance model and the saturated GoF with toys: done 2026-11-30 (entries above).

## 2026-11-28 late night (consistency pass, an-writer)

- **tZq SR1E2Mu MA60 pileup-down TODO closed:** from the v2 `shapes.root` (all `shape` / `shape?` entries at MA30/60/90/110), 6 bins of the 1054 distributions have a shape-only change above x2, all tZq or conversion. The x30 bin (59.05-59.51 GeV) has a nominal 0.00031 +- 0.00031 events (one weighted event), down 0.0093, bin background 4.36. Largest absolute change: conversion `CMS_res_e_13p6TeV` down at MA60 SR1E2Mu, 0.078 -> 0.263 of 3.12 (5.9%); the other four <= 0.009 events. Text in `ssec:Impacts`; smoothing / lnN fallback kept as a later-phase TODO.
- **MC-stat count:** Result said 28-39 parameters, SystUnc 28-47. Both right: MA30 has 47 prop_bin parameters (impacts JSON); `collectFitDiag.py` counts only those with a prefit error > 0 (39). Result sentence says so.
- `comparison.txt` and `compare_B2G25013.png` regenerated 21:11 on v2; values unchanged, AN copy md5 equal.

## 2026-11-28 night (impacts and Asimov GoF on v2; AN Results updated, an-writer)

- **Impacts and Asimov GoF on v2** (`runImpacts.sh`, saturated GoF 500 toys; local, v2 datacards, lumi 1.016, MA30/60/90/110; SRS results/json/{impacts_asimov,gof}, files 21:35): leading impacts change by <= 1.1% vs v1, ranking unchanged (MA30: tt cross section 0.0437 first, nonprompt_mu 0.0407; MA60/90/110: nonprompt_mu 0.0721 / 0.1821 / 0.0587 first); GoF statistic 0, p = 1 (Asimov, technical), toy medians 21.9 / 28.3 / 34.0 / 34.9. Impact plots regenerated (`SignalRegion/plots/AN/2024/impacts/`). v3 values: 2026-11-29.
- **AN edited:** `Sections/Result.tex` (`ssec:Impacts` on v2; `ssec:Limits` low-mA unevenness; `ssec:LimitsFineGrid`), `Appendix/Result.tex` (`ssec:appendix_pulls`, `ssec:appendix_injection`, `ssec:appendix_syst_templates`; 5 template figures, 6 injection figures in `Figures/Result/2024/{injection,systematics}/`). An interrupted run had damaged the appendix (zsh heredoc expansion: the b-only pull column of `tab:app-FitDiagConstraints` lost its signs and leading digits); repaired from the fitdiag JSONs.
- **Low-mA unevenness:** cause stated: background-template fluctuations in the 0.4-0.6 GeV core bins (MA25 SR3Mu nonprompt 6.73 +- 2.21 in the peak bin vs 3.83 / 1.91; MA30 SR1E2Mu nonprompt 0.00 / 0.99 +- 0.74 under the peak vs 3.85 / 4.36, conversion 4.64 +- 4.61 from one event; v2 `shapes.root`); no smoothing in this round (user, `LOG_TmpCnstrct.md` 2026-11-28 evening), expected to shrink with 2025; same cause for the fine-grid wiggles.
- **Verified against the files (v2):** `tab:ExpLimits` = `limits.2024[.SR1E2Mu|.SR3Mu].Asymptotic.Baseline.json` at all 23 points; v2 vs v1 (`git show 186d5bd`): exp0 identical, edges <= 0.75 / 0.52 / 0.56 / 1.01%; fine grid 376 keys, interp/mc closure 0.949-1.051 (v3: 0.949-1.056), median 0.992; fitdiag s+b status 0 / covQual 3, constraints nonprompt_mu 0.775 / 0.717 / 0.570 / 0.592, nonprompt_el 0.994 / 0.935 / 0.742 / 0.817, others >= 0.905 (pileup at MA60), mcstat < 0.9 11/39, 22/28, 13/34, 10/34; b-only pulls +1.38 / +0.52 / +1.24 / +0.61 / +0.54 / +0.31 / +0.82 / +0.80; injection: all 20 rows of `tab:app-Injection` match `tests.*.{r_inj,n_ok,r_minus_rinj_gauss,pull_gauss}`.
- **Open:** CMS-DP-2026-003 bib entry (the text cites the LumiRecommendationsRun3 TWiki); F-test confirmation with the Combine contact; later phase: smoothing of background templates after the 2025 extension (user), HybridNew, uncertainty breakdown (6.3). (Impacts on v2, tZq template, GoF region: resolved in the entries above.)

## 2026-11-28 evening (B2G statistics tests, run locally during the KNU downtime)

User: "Do your work locally." Combine runs on the local host in the el9 container (`SignalRegionStudy/scripts/cmssw_local.sh`, CMSSW_16_0_0 + Combine v11.1.0) on the local copy of the v2 templates (`SKNanoOutput/SignalRegionStudy/2024/HcToWABTagEff_v2/`, lumi 1.016). Products in `SignalRegionStudy/results/json/{fitdiag,injection,injection_bkgx10}/mc-signal/` (SRS bc0d4f3); ROOT outputs under each point's `combine_output/` in the local copy (not on /pnfs).
- **FitDiagnostics (pulls) at MA30/60/90/110**, Asimov with r = 1 injected, `--robustFit 1`, strategy 0: **9 s per point** without `--saveShapes --saveWithUncertainties` (option `--no-shapes` of `runFitDiagnostics.sh`). The hours on KNU were the shape saving (numerical Romberg integrals of every morphed shape), not the fit. All fits status 0, covQual 3. r = 1.00 -0.22/+0.24 (MA30), -0.25/+0.27 (MA60), -0.60/+0.62 (MA90), -0.25/+0.27 (MA110). s+b pulls 0 by construction (Asimov). **Constraints:** only the nonprompt shape nuisances are constrained by the SR itself, `nonprompt_mu` 0.77 / 0.72 / 0.57 / 0.59 and `nonprompt_el` - / 0.93 / 0.74 / 0.82 of the prefit width (MA30/60/90/110); every other nuisance >= 0.9 in the s+b fit. b-only fit on the r = 1 Asimov: the injected signal is absorbed by `nonprompt_mu` (+1.38 / +1.24 / +0.31 / +0.82 sigma) and, at MA60, `scale_j` (+0.61); expected, since r = 1 is 2.5-3.7 x the median expected limit. MC-statistics (BB-lite) parameters: 10-22 of 28-39 below 0.9 in the s+b fit. `collectFitDiag.py` -> `<mp>.Combined.fitdiag.json`; `diffNuisances.txt` next to the ROOT file.
- **Signal injection (bias), 4 points x 4 r_inj** (0, and the -1 sigma / median / +1 sigma expected r of `results/json/points`), 500 toys each, generated from the prefit model (`--toysFrequentist --bypassFrequentistFit`; our data_obs is the Asimov background, so the model is data-like by construction, as B2G requires), fitted with FitDiagnostics s+b, r in [-3, 3] ([-5, 5] at MA90), no toy at the boundary. All 16 tests within **pull mean -0.12 to +0.05 and width 0.95-1.07**; r - r_inj means <= 0.013 in r (<= 0.04 at MA90), i.e. < 8% of the r uncertainty. Largest offset MA30 -1 sigma, pull mean -0.12 +- 0.05. **Fit failures (fit_status != 0):** 6.6% / 8.2% / 2.8% / 0.2% at r_inj = 0 (MA30/60/110/90), <= 2.6% otherwise; below the B2G 10% threshold. The failed fits sit at negative r (90-97% of them at MA30/60 r_inj = 0): the low-yield barrier described by B2G.
- **B2G low-yield variant, backgrounds x 10** (rateParam frozen at 10; r_inj = 0; r in [-10, 10], [-25, 25] at MA90): failures drop to 0-1% (500/500, 496, 496, 495 converged), pull mean -0.07 / -0.06 / -0.01 / +0.02, width 0.98 / 0.99 / 1.07 / 1.04 (MA30/60/90/110). Confirms that the r_inj = 0 failures are the zero-yield barrier, not a model problem.
- **Plots** (plotter.py): `SignalRegion/plots/AN/2024/injection[_bkgx10]/`; **+-1 sigma templates of every shape nuisance** `SignalRegion/plots/AN/2024/systematics/MHc130_MA{30,60,90,110}/` (1054 plots, `SignalRegion/python/plotSystShapes.py`) with `summary.txt`. Largest shape-only changes in tZq (MC statistics: SR1E2Mu MA30 `scale_j` up 1.9 in one bin, SR3Mu MA60 `pileup` down 1.8), the nonprompt shape nuisance +21% / -18% normalization at MA110 SR3Mu; 53 `shape?` entries have no templates (conversion in SR3Mu; no effect in Combine).
- **Open:** F-test (to the Combine contact): our F-test chooses the polynomial orders of the signal-model interpolation in mA (DCB parameters and yields vs mA, orders 0-4, up-only ladder, `fit_surface_ftest`); there is no fitted background function; state in the AN and ask at the object review whether a note suffices. Post-fit shapes (`--saveShapes`) only when needed (unblinding), on condor. (Blinded-GoF measurement region: decided 2026-11-29, done 2026-11-30 as SB eemu.)

## 2026-11-28 18:00 (FitDiagnostics on KNU)

- Superseded by 2026-11-28 evening (local FitDiagnostics, 9 s per point without shape saving). On KNU (cluster 2256079, robust Hesse) only MA60 finished (`SKNanoOutput/SignalRegionStudy/2024/HcToWABTagEff_v1/templates/MHc130_MA60/.../Combined/combine_output/fitdiag/`); MA30/90/110 were removed at 18:00 before the KNU downtime.

## 2026-11-28 (B2G statistics recommendations vs the current chain)

Source: `docs/CMS/B2G_StatisticsRecommendations.md` (B2GStatisticsRecommendations TWiki, provided by the user 2026-11-28). Tests the B2G Combine contact asks for at the object review; status as of 2026-11-30:
- **Nuisance pulls** (diffNuisances on FitDiagnostics): done on Asimov (2026-11-28 evening; pulls 0 by construction, constraints informative).
- **Impacts:** done on Asimov, MA30/60/90/110, r range symmetric (no physics bound, as recommended). Post-fit impacts on data at unblinding.
- **GoF:** saturated algorithm (recommended); on Asimov trivial (statistic 0). B2G blinded recipe: fit a measurement region (CR/sideband) with the SR masked (`--channel-masks`, `mask_<SR>=1`), generate toys from the MR post-fit with `--toysFrequentist --bypassFrequentistFit`, compare. Done in SB eemu (2026-11-30) as separate background-only cards.
- **Signal injection (bias) tests:** B2G asks for 3 mass points x injected r in {0, -1 sigma, median, +1 sigma expected} = 12 tests, from a background-only data-like model (blinded: `--toysFrequentist --bypassFrequentistFit`), rMin < 0, fit_status == 0 (< 10% failures), mean/width of r - r_inj and of the pull; for low-yield searches with a bias, rerun with the backgrounds x 10. Done (4 points, 2026-11-28 evening).
- **F-test:** "ask the Combine contacts"; ours is for the polynomial orders of the signal mA interpolation (not a background function); to mention to the contact.
- **Documentation items:** MC-statistics treatment (autoMCStats 5 = Barlow-Beeston lite; bins with stat error > 30% -> lnN fallback, in line with the "< 20-30%" check), vertical template morphing (shape?), profiling; +-1 sigma plots of all shape uncertainties (done 2026-11-28 evening), post-fit pulls and correlations (with FitDiagnostics), impacts for >= 2 mass points (done, 4). PDF/scale: acceptance effects in the limit (done: generator-level normalization keeps the acceptance effect), normalization quoted in the text (tt cross-section lnN, placeholder). Binning by resolution and no empty bins (done: sigma_eff binning, floor).

## 2026-11-28 14:20 (AN Results section written, an-writer)

- **Written** `Sections/Result.tex` (skeleton replaced): method (AsymptoticLimits, Asimov, expected only; the `obs` key of the JSONs is the Asimov value and is not used), B_sig definition and conversion (Eq. BsigConversion of TmpCnstrct, 923.6 pb; no rescaling vs B2G-25-013); `ssec:Limits` (`tab:ExpLimits`, `fig:ExpLimits`, `fig:ExpLimitsChannels`), `ssec:Impacts`, `ssec:Feasibility` (`tab:CompareB2G25013`, `fig:CompareB2G25013`). Figures in `docs/AN-26-267/Figures/Result/2024/`.
- **Sources:** `SignalRegionStudy/results/json/BR/2024/limits.2024[.SR1E2Mu|.SR3Mu].Asymptotic.Baseline.json`; `SignalRegion/plots/AN/2024/limits/comparison.txt` and PNGs; `results/json/impacts_asimov/mc-signal/*.impacts.json`; `results/json/gof/mc-signal/*.gof.json`; binning.json of the local template copy; `configs/chain.json`, `configs/systematics.2024.json`, `scripts/run{Asymptotic,GoF,FitDiagnostics}.sh`.
- **Numbers added:** 68% band +41-53% / -28-33% of the median; channels: e mu mu lower at MA20-70 and >= 100, mu mu mu at MA15 and 75-95; mu mu mu 3.2-4.6e-6 at MA >= 105. Ratio 2024 / B2G-25-013 (Baseline region) 1.06-1.65, median 1.25, 13 of 20 below sqrt(200/109.8) = 1.35; PN window 1.64-1.81; vs B2G-25-013 Baseline interp at MA85/90/95 (1.79, 4.89, 2.70e-6) 1.27/1.18/1.25. MA90 r interval 2.3-2.7 x the other three points.
- **Mismatch (SystUnc):** `ssec:SystImpacts` said nonprompt mu leads "at all four points"; at MA30 the tt cross-section placeholder is first (0.0437 vs 0.0405). Fixed in SystUnc (`LOG_SystUnc.md` 2026-11-28 late night).
- **Minor:** `SignalRegion/python/plotLimits.py` docstring says the brazil plots are "log y"; the layout has `logy: False` (plots are linear).
- **Open:** sigma(tt, 13.6 TeV) = 923.6 pb reference and its uncertainty (`chain.json#signal.ttbar_xsec_source` = TODO; lnN 1.044 placeholder) - user decision (PLAN 6.1). Later phase: HybridNew check, grouped uncertainty breakdown (PLAN 6.3), decomposition of the 2024 / B2G-25-013 ratio (luminosity, cross section, acceptance; PLAN 6.4), ParticleNet in the Z window (PLAN 5), combination (PLAN 6.2), feasibility verdict (PLAN 6.4). (Resolved since: S6 lumi 1.016, `LOG_SystUnc.md` 2026-11-28; uneven limits explained, no smoothing; FitDiagnostics, injection and fine grid done 2026-11-28 evening; GoF region SB eemu.)

## 2026-11-28 (plots of the 2024 Baseline results)

- **Plots** (`SignalRegion/python/plotLimits.py`, `plotImpacts.py`; `Common/Tools/plotter.py` GraphCanvas / ImpactCanvas): `SignalRegion/plots/AN/2024/limits/{brazil_Combined,brazil_SR1E2Mu,brazil_SR3Mu,channels,compare_B2G25013}.{png,pdf}`, `comparison.txt`; `impacts/MHc130_MA{30,60,90,110}[_noMCStat]`.
- **2024 vs B2G-25-013 (Run2+Run3 published expected, raw values):** ratio 1.06-1.65 where B2G-25-013 used Baseline (typically 1.2-1.4), 1.64-1.81 in the ParticleNet window (MA85-95); at MA90 against the B2G-25-013 Baseline interp (4.894e-6) 1.18. The 2024 curve has bumps at MA25 (1.64e-6 vs 1.26 / 1.34 at 20 / 30) and MA40 (2.07e-6).
- **Impacts (Asimov, v1):** nonprompt mu nuisance constrained to 0.57-0.77 (el 0.74 at MA90); the signal carries the tt cross-section lnN (1.044), top impact at MA30 (B_sig is normalized through sigma(tt)); signal QCD scale / PDF impacts negligible; MA30 has 47 MC-stat parameters (28-34 elsewhere). r interval +-0.6 at MA90, +-0.25 elsewhere.
- **Template construction:** MA30 SR1E2Mu core bin 30.29-30.86 GeV has a conversion contribution 4.64 +- 4.61 of a 9.9 background (single heavy-weight MC event; 1.8 / 2.5 in the neighbours); MA60 SR1E2Mu 2.24 +- 1.10 of 4.36 in one bin; MA30 SR1E2Mu binning at the 5-core-bin floor. Cause of the MA25 / MA30 unevenness stated in the AN, no smoothing this round (2026-11-28 night).

## 2026-11-28 (comparison with B2G-25-013)

- **B_sig conversion for 2024 uses the 13.6 TeV sigma(tt) = 923.6 pb (user).** B_sig is a branching ratio and does not depend on the ttbar cross section used for the conversion: the 2024 limits and the published B2G-25-013 limits are compared directly, without rescaling (B2G-25-013 converted its combined r with its own reference, 833.9 pb).
- **Comparison plot (user):** one 1D plot vs mA at mH+ = 130 GeV, 2024 Baseline expected (median, +-1/2 sigma) with the B2G-25-013 Run2+Run3 published expected curve overlaid (ParticleNet in mA 82.5-97.5, Baseline elsewhere; `docs/previous_analysis/ChargedHiggsAnalysisV3/SignalRegionStudyV4/results/json/BR/All/`). The Run3-only previous limits exist only at MA90 and are not shown.

## 2026-11-28 (first Baseline expected limits, 2024)

- **Inputs:** TriLepton production `Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWABTagEff` (HcToWA b-tag map), SignalRegionStudy 307225c, output tag `HcToWABTagEff_v1` (/pnfs `SKNanoOutput/SignalRegionStudy/2024/HcToWABTagEff_v1/`, local copy `SKNanoOutput/SignalRegionStudy/2024/`). Binned shape method of SignalRegionStudyV4, Asimov data_obs (SR blinded), CMSSW_16_0_0 + Combine v11.1.0 on x86_64-v3+ workers. JSONs `SignalRegionStudy/results/json/BR/2024/limits.2024[.SR1E2Mu|.SR3Mu].Asymptotic.Baseline.json`, per point `results/json/points/Baseline/mc-signal/`.
- **Expected 95% CL upper limits on B_sig** (x 1e-6; B = r x 5 fb / (2 sigma(tt) x 0.5456), sigma(tt) = 923.6 pb, source TODO). v1 datacards: `lumi_2024` lnN 1.020 placeholder (replaced by 1.016 in v2, S6 `LOG_SystUnc.md` 2026-11-28); signal tt cross-section lnN 1.044 (placeholder). **Current values:** medians identical in v2; v3 (2026-11-29) changes at the quoted precision only MA55 Combined 1.90 -> 1.89 (68% upper 2.73 -> 2.75) and MA125 SR3Mu 4.61 -> 4.57; v2 band edges within 1.01% of v1.

| mA [GeV] | Combined exp | Combined +-1 sigma | SR1E2Mu exp | SR3Mu exp |
|---|---|---|---|---|
| 15 | 0.96 | 0.64 - 1.48 | 1.54 | 1.46 |
| 20 | 1.26 | 0.86 - 1.88 | 1.82 | 2.00 |
| 25 | 1.64 | 1.14 - 2.38 | 2.34 | 2.46 |
| 30 | 1.34 | 0.91 - 2.01 | 1.72 | 2.50 |
| 35 | 1.57 | 1.09 - 2.31 | 2.13 | 2.52 |
| 40 | 2.07 | 1.48 - 2.98 | 2.62 | 3.55 |
| 45 | 2.00 | 1.40 - 2.87 | 2.38 | 3.62 |
| 50 | 1.70 | 1.19 - 2.47 | 2.11 | 3.06 |
| 55 | 1.90 | 1.33 - 2.73 | 2.34 | 3.43 |
| 60 | 1.87 | 1.31 - 2.69 | 2.42 | 3.06 |
| 65 | 1.75 | 1.24 - 2.52 | 2.46 | 2.58 |
| 70 | 1.94 | 1.37 - 2.77 | 2.69 | 2.83 |
| 75 | 1.96 | 1.40 - 2.82 | 3.00 | 2.62 |
| 80 | 1.76 | 1.24 - 2.52 | 2.83 | 2.31 |
| 85 | 2.27 | 1.61 - 3.23 | 3.41 | 3.12 |
| 90 | 5.78 | 4.14 - 8.12 | 8.76 | 7.67 |
| 95 | 3.39 | 2.43 - 4.82 | 5.08 | 4.61 |
| 100 | 2.23 | 1.56 - 3.17 | 3.04 | 3.35 |
| 105 | 2.03 | 1.43 - 2.89 | 2.69 | 3.22 |
| 110 | 2.00 | 1.40 - 2.89 | 2.54 | 3.43 |
| 115 | 2.11 | 1.47 - 3.04 | 2.54 | 3.91 |
| 120 | 1.89 | 1.30 - 2.79 | 2.11 | 4.61 |
| 125 | 1.96 | 1.37 - 2.88 | 2.23 | 4.61 |

  Combined 0.96-2.3 x 1e-6 except on the Z peak (MA90 5.8, MA95 3.4); both channels contribute comparably.
- **Combine diagnostics (Asimov, r = 1, v1), MA30/60/90/110:** leading impacts MA30 signal tt xsec 0.044, nonprompt mu 0.040, MC stat bins ~0.03, b-tag bc correlated 0.029; MA90 nonprompt mu 0.18, SR3Mu MC stat bins 0.10-0.14, Norm_others 0.10, nonprompt el 0.10, b-tag 0.08, ttZ 0.08 (`results/json/impacts_asimov/mc-signal/`). Rerun on v2 / v3: entries above (changes <= 1.1%, ranking unchanged).
