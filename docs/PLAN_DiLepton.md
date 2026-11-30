# PLAN: DiLepton analyzer for 2024 (phase 2.2)

Goal: check every object and its corrections in the dimuon and electron-muon control regions with 2024 data, using
SKNano 2.0 at KNU. The reference is the production C++ analyzer of B2G-25-013 (old SKNano `Analyzers/src/DiLepton.cc`,
`DiLeptonBase.cc`; the old `PyAnalyzers/DiLepton.py` is outdated and not used). Written 2026-11-24.

**Status: done.** Productions DIMU / EMU (TrigDZ) and ZEE (TrigSF) with all corrections in Central (lepton ID SFs
2026-11-26, trigger SFs 2026-11-27): data/MC DIMU 0.992, EMU 0.957, ZEE 0.983; plots `DiLepton/plots/AN/2024/`
(`PLAN_Plotting.md`); findings in `LOG_ObjectID.md`, `LOG_Trigger.md`. Open: PU modelling (residual nPV shift).

## Final design

| Item | B2G-25-013 (old `DiLepton.cc`) | 2024 |
|---|---|---|
| Flags | `RunDiMu`, `RunEMu`, `RunSyst` (+ `RunNoJetVeto`) | same, plus `RunZEE` (Z->ee check) |
| Data | DiMu: DoubleMuon/Muon/Muon0/Muon1; EMu: MuonEG | DiMu: Muon0, Muon1; EMu: MuonEG; periods C-I incl. I_v2 |
| Triggers | DiMu: `Mu17_TrkIsoVVL_Mu8_TrkIsoVVL_DZ_Mass3p8`; EMu: `Mu23_TrkIsoVVL_Ele12_..._DZ` OR `Mu8_TrkIsoVVL_Ele23_..._DZ` | same |
| Event filters | Run 3 noise filters; event-level jet veto map | JME Run 3 list **plus `Flag_ecalBadCalibFilter`**; event veto with `jetvetomap` and JERC's Run 3 jet selection (SKNano 2.0 `PassJetVetoMap`) |
| Muons | loose/tight HcToWA, pT > 10, \|eta\| < 2.4 | loose: SIP3D < 5; tight unchanged |
| Electrons | loose pT > 10, \|eta\| < 2.5; tight pT > 15; ECAL gap removed; 2018 HEM veto | same, without HEM; IDs on the v15 custom branches |
| Jets | tight ID (hand-made), pT > 20, \|eta\| < 2.5, dR > 0.4 to loose leptons | JME `jetid.json` **AK4PUPPI_Tight**, same kinematics |
| b jets | DeepJet medium | UParT Medium (D1) |
| MET | PUPPI, re-Type-I corrected for jets, muons, electrons | same |
| DiMu | 2 tight = 2 loose muons, 0 loose e, trigger, pT > 20/10, OS, m(mumu) > 50 | same |
| EMu | 1 mu + 1 e (tight = loose), trigger, (pT_mu > 25 & pT_e > 15) or (pT_mu > 10 & pT_e > 25), OS, dR > 0.4, >= 2 jets, >= 1 b jet | same |
| Weights | MCweight x lumi x prefire x PU x topPt x mu/e RECO x mu/e ID x trigger x PUJetID (x btag 1a in EMu) | MCweight x lumi x PU x e RECO (POG) x our lepton ID SFs x our trigger SFs x btag 1a (EMu). No prefire, no PUJetID in Run 3; top pT as a lane (D3) |
| Systematics | event loop: JetRes, JetEn, ElectronRes, ElectronEn, MuonEn, UnclusteredEn; weights incl. `<syst>_NotImplemented` lanes | event loop: + MuonRes; weights: PileupReweight, ElectronRecoSF, ID and trigger SFs, BtagSF (EMu only); `_NotImplemented` lanes kept |
| Output | `{DIMU,EMU}/{lane}/...`, cutflow, jet eta-phi | same layout and names |

Implementation: `HcToWABase : AnalyzerCore` (our lepton IDs as a per-object bitmask, electron custom branches read as
required columns; SKNano 2.0's built-in `HcToWA*` IDs not used; b-tag method-1a event weight) and `DiLepton :
HcToWABase`. Weight factors evaluated once per event for nom/up/down; event-loop variations rebuild only what changes;
histograms booked once per (channel, lane).

**Z->ee check (`RunZEE`, decided 2026-11-24):** EGamma0/1, `HLT_Ele30_WPTight_Gsf`, two OS tight electrons, m(ee)
around the Z; same simulation; official EGM trigger / ID / reco SFs as proxies, which appear only in this validation
region (stated in the AN).

## Decisions (user, 2026-11-24)

- **D1:** UParT Medium.
- **D2:** MC normalization `sign(genWeight) x xsec / sumSign`, as in B2G-25-013 (`MCweight(usesign=true)`).
- **D3:** ttbar data/MC with and without top pT reweighting as a dedicated weight lane (`TopPtReweight_Applied`); no
  top pT reweighting in the analysis.
- **D4 (from the JME/JERC pages in `docs/CMS/`):** add `Flag_ecalBadCalibFilter` for 2024; jet veto map as JERC Run 3;
  jet ID for analysis jets: Tight (user).
- **D5:** no lumi mask in the analyzer; the golden JSON was applied in the NanoAODv15 production.
- **D6:** module `HcToWA_Analyzers` in branch `HcToWA_Run3` (now on GitHub, see `CLAUDE.md`).
