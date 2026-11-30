# PLAN: nonprompt-lepton background for 2024, fake rates and closure (phases 3.1-3.3)

Goal: measure the tight-to-loose (fake) rates of muons and electrons in 2024 data and simulation, define their
uncertainty from variations of the measurement (not from the closure), and test the method with an MC closure whose
pass/fail criterion is fixed before it is run. Written 2026-11-25. References: B2G-25-013 (AN-25-154
`Sections/BkgEst.tex` 6.1; old SKNano `MeasFakeRateV4.cc`, `ClosFakeRate.cc`, `TriLeptonBase.cc:75-107`; V3
`MeasFakeRateV4/python/`, `docs/CLOSURETEST.md`); CWR review of B2G-25-013,
`~/Sync/Documents/Paper/B2G-25-013/Reviews/CWR/forNextIteration.md` items 6-8.

**Status: done 2026-11-27** (`LOG_BkgEst.md`): analyzers `MeasFakeRate`, `ClosFakeRate`, skim `Skim_FakeRate`; rates
`MeasFakeRate/results/2024/{mu,el}/`, `fakerate_HcToWA.json` (installed in `HcToWA_Analyzers/data/2024/FakeRate/`);
closure mu mu mu PASS, e mu mu FAIL in the yield test (1.084 +- 0.079, 1.07 sigma; shape PASS), kept for the
feasibility study (user). Next iteration (user, after the limits): eps_p treatment, prompt subtraction of the fake
rates.

## What is reproduced, and what changes

| Item | B2G-25-013 (MeasFakeRateV4) | 2024 |
|---|---|---|
| Method | tight-to-loose fake factors, eps_p = 1: w = -prod(-f/(1-f)) over loose-not-tight leptons | same (F4) |
| IDs | HcToWA tight / loose (Run 3 loose) | `HcToWABase` kLoose / kTight (muon loose SIP3D < 5, user 2026-11-24; electron loose SIP3D < 6) |
| Measurement region | exactly one loose lepton, no other veto lepton; away jet (tight ID, pT > 40 GeV, dR(l, j) > 0.7); MET < 25 and MT < 25 GeV | same |
| Triggers | mu: Mu8/Mu17_TrkIsoVVL; e: Ele8/12/23_CaloIdL_TrackIdL_IsoVL_PFJet30, by pTcorr | same (Muon0/1, EGamma0/1) |
| Prescales | prompt MC scaled per (trigger, ID) to the data Z yield | same, scale from a bounded MT template fit (below) |
| Prompt subtraction | data - scale x (W, DY, tt, single top, VV) MC | same groups (W 2J FxFx, DY 2J FxFx, TT powheg, ST, WW/WZ/ZZ pythia) |
| Binning | pTcorr = pT (1 + max(0, miniIso - 0.1)); mu {10,12,14,17,20,30,50,100,200} x \|eta\| {0,0.9,1.6,2.4}; e {15,17,20,25,35,50,100,200} x \|eta_SC\| {0,0.8,1.479,2.5} | same, electron \|eta_SC\| edge 1.444 (F7) |
| MC rates | QCD Mu/EM/bcToE-enriched and TTJJ, by mother-jet flavour | QCD Mu/EM/bcToE and TTto2L2Nu / TTtoLNu2Q powheg (information) |
| Uncertainty in the fit | lnN 10-40% per era and channel from the tt MC non-closure | measurement variations propagated to the SR (F1); closure = pass/fail (F3) |

The electron trigger-emulation track isolation `dr03TkSumPt` is 0 below 35 GeV in NanoAODv15, so it acts only above
35 GeV (user, 2026-11-24, `LOG_ObjectID.md`); it gives the rise of the electron rate at 35-100 GeV, consistent
because it is the same in the measurement and application regions.

**StatComm comment (R07-010):** a closure test is pass/fail; the non-closure is not the systematic uncertainty. Here:
the rate uncertainty is built from the measurement (statistics, prompt normalization, away-jet pT, b-tag
requirement), each variation a full set of rates applied to the application region; the closure is run once with
the final method and the F3 criterion. Outcome 2026-11-27: e mu mu fails (A) at the margin; kept for the feasibility
study (user), "estimate prompt subtraction method as open item" for the next revision round (replaces the plan rule
"a failure leads to a method revision" for this round).

## Decisions (user)

- **F1 (2026-11-27):** one shape nuisance per lepton flavour (`CMS_..._nonprompt_mu`, `CMS_..._nonprompt_el`), shared by
  the e mu mu and mu mu mu channels: up/down templates from the rates central +- the bin-by-bin total uncertainty
  (stat (+) PromptNorm (+) AwayJet (+) BTag; JSON syst `Total_Up` / `Total_Down`), coherent over the rate bins.
- **F2 (2026-11-27):** no transfer correction in the feasibility study; data rates with the bin-by-bin uncertainty. The
  flavour split of QCD and tt MC is kept as information (`MeasFakeRate/plots/AN/2024/FakeRate/flavour_*`). No top pT
  reweighting in the prompt MC.
- **F3 (2026-11-27):** MC closure in tt (TTLL + TTLJ powheg Skim_TriLep skims) per channel, with the QCD-MC rates. Pass
  only if both hold: (A) yield: |N_obs / N_pred - 1| < sigma_total (MC statistics (+) the relative rate variations);
  (B) shape: chi2 in the fit variable (m(mumu) for e mu mu; both pair masses for mu mu mu), bins merged to
  n_eff >= 10, covariance = MC statistics + each rate variation fully correlated; p > 0.05.
- **F4 (2026-11-27): option (a)**, eps_p = 1, quantified by the generator-matched split of the closure only (prompt
  LNT share 1.4% e mu mu, < 0.1% mu mu mu vs rate uncertainty 7.2% / 11.3%); the prompt loose-to-tight efficiency is
  not measured. The prompt-rate treatment goes to the next iteration (user, 2026-11-27).
- **F5 (2026-11-25, prompt normalization; no floor):** prompt scale per (path, ID) from the MT template fit bounded to
  the Z-window scale s_Z +- 30%, uncertainty |s_fit / s_Z - 1| (user 2026-11-27; replaced the Z-window scale with the
  W-region transfer in the uncertainty, since the W region is contaminated). Z region: path fired, exactly two OS
  leptons of the flavour passing the ID, away jet, |m(ll) - 91.2| < 15 GeV. No 15% floor.
- **F6 (2026-11-25):** `Skim_FakeRate` (one prescaled fake-rate path fired and >= 1 lepton candidate) on the data PDs and
  the QCD MC only; prompt MC unskimmed; written to /pnfs SKNanoSkim.
- **F7 (2026-11-27):** V4 pT bins; electron |eta_SC| edges {0, 0.8, 1.444, 2.5} (the ID's barrel/endcap boundary); the
  highest pT bins not merged; a pT bin whose rate goes negative after the prompt subtraction takes the rate of the
  previous (lower) pT bin of the same |eta| row.
- **F8 (2026-11-27):** electrons EMEnriched + bcToE (disjoint: the 2024 EMEnriched fragments veto the bcToE filter);
  muons MuEnriched only.
- **F9 (2026-11-25, revised 2026-11-26):** no trigger-object matching anywhere: not in the fake-rate measurement (NanoAODv15
  stores no trigger object for the Mu8/Mu17_TrkIsoVVL legs) and not in the analysis selections. Offline pT cuts above
  the online thresholds, as V4.
