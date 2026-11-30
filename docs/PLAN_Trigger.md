# PLAN: trigger efficiencies and scale factors for 2024 (phase 2.4)

Goal: measure the efficiencies of the dimuon and e-mu triggers of the analysis in 2024 data and simulation, build the
per-event trigger SF, check it with a closure test, and apply it in DiLepton and TriLepton. Reference: B2G-25-013
(AN-25-154 `Sections/Trigger.tex`, `Appendix/Trigger.tex`; old SKNano `MeasTrigEff.cc`, `ClosDiLepTrigs.cc`,
`MyCorrection.cc`; V3 `MeasTrigEff/python/`). Written 2026-11-25.

**Status: done 2026-11-27** (TrigDZ production: all closure checks pass; DiLepton data/MC DIMU 0.992, EMU 0.957,
ZEE 0.983; `LOG_Trigger.md`). Later: trilepton closure (signal, WZ).

## What is reproduced

| Item | B2G-25-013 (Run 3) | 2024 |
|---|---|---|
| Paths | DiMu: `Mu17_TrkIsoVVL_Mu8_TrkIsoVVL_DZ_Mass3p8`; EMu: `Mu8_TrkIsoVVL_Ele23_CaloIdL_TrackIdL_IsoVL_DZ` OR `Mu23_TrkIsoVVL_Ele12_..._DZ` | same |
| Factorisation | per-object legs x pairwise filters (DZ, Mass3p8); SF = eff(data)/eff(MC) per event | same |
| Dimuon legs | Mu17 / Mu8 by tag and probe on Z->mumu, IsoMu24 tag, fit | same, from our muon TnP ntuples (filter bit 4 + trigger-object pT), tnp_tamsa |
| e-mu legs | reference-trigger method, cut and count, MC TTto2L2Nu powheg | same, new analyzer `MeasTrigEff` (bits 5 / 6 + trigger-object pT) |
| Pairwise filters | DZ, Mass3p8 from path-decision ratios, inclusive | same; one inclusive number each |
| Uncertainty in the fit | flat 2% / 3% from the closure | from the measurements, closure as a check (T3) |

NanoAODv15 filter bits give one bit per trigger class, so legs are separated only by the trigger-object pT, and DZ /
Mass3p8 have no bit of their own (path ratios). The e-mu L1 seeds need an EG object, so e-mu legs cannot come from
Z->mumu or Z->ee probes.

## Decisions (user)

- **T1 (2026-11-25):** per-event efficiency from per-object leg probabilities and the path logic, as a true OR of the
  paths (nesting within an object, independence between objects). e-mu: eps = [M23 E12 + M8 E23 - M23 E23] x eps_DZ
  with M_x = 1 - prod(1 - m_x,i), E_x likewise; dimuon: one muon passes Mu17 and a different one Mu8, x eps_DZ x
  eps_Mass3p8 (includes the mu mu mu case missing from the AN-25-154 formula). SF = eps_data / eps_MC.
- **T2 (2026-11-25, revised 2026-11-26):** e-mu legs and pairwise filters: statistical only (Clopper-Pearson for data,
  weighted binomial for MC); the alternative MC (DY) for reference only (no TTLL amc@NLO for 2024). Non-prompt
  contamination and reference-trigger bias as checks, assigned only if significant (none assigned). Dimuon legs: the
  ID-SF fit systematics.
- **T3 (2026-11-25, revised 2026-11-26): one nuisance per trigger SF** (dimuon, e-mu): data efficiencies of all legs
  and pairwise filters up/down with the MC efficiencies down/up, coherent in all bins. **No closure term** (user,
  2026-11-26; replaced the closure term in quadrature of 2026-11-25): the MC closure is a check that must pass within
  the uncertainty from the measurements; the pairwise (DZ) filters carry the spread of their binned SFs as
  uncertainty. DiLepton lanes `DblMuTrigSF`, `EMuTrigSF` (Up/Down).
- **T4 (2026-11-25):** legs binned in the scale/smear-corrected pT (as the ID SFs) and looked up with `Pt()`.
- **T5 (2026-11-25):** electron leg = trigger object with bit 6 AND bit 0 and pT > 12 / 23 GeV; the electron-leg
  denominator requires the IsoMu24 tag muon to pass the muon leg of the same path.
- **T6 (2026-11-25, revised 2026-11-26):** each pairwise filter (dimuon DZ, e-mu DZ) as one inclusive number from
  path-decision ratios; binned versions as a check (their spread is the uncertainty, T3). Values in
  `HcToWA_Analyzers/data/2024/Trigger/`.
- **T7 (2026-11-25):** muon legs referenced by `HLT_Ele30_WPTight_Gsf` (EGamma0/1, electron bit 18, offline pT > 32 GeV);
  electron legs by `HLT_IsoMu24` (Muon0/1, muon bit 3, pT > 24, offline pT > 26 GeV).
- **C_data = C_MC (2026-11-26):** the event-level factor C = eps(path) / eps(path | IsoMu24) is assumed equal in data
  and MC; the dimuon closure is checked on the IsoMu24 subset, the inclusive closure and C_MC are reported.
- e-mu binning as in `Trigger/python/measEMuEff.py` (2026-11-26). No trigger matching in the analysis (2026-11-25).
