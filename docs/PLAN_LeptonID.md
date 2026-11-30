# PLAN: lepton ID scale factors for 2024 (phase 2.3)

Goal: measure the data/MC efficiency and scale factor of our tight muon and electron IDs with tag and probe in Z -> ll,
for 2024, and apply them in the analysis. Written 2026-11-24 from a survey of the B2G-25-013 measurement; findings in
`LOG_ObjectID.md`.

**Status: measured and applied** (production fits of all 7 configs 2026-11-25; POG working points agree with the
official 2024 SFs, muons to ~3e-4, electrons ~0.5-0.9%; electron uncertainty by the EGM 2024 rule,
`combineElectronEGM.py`, `sf_egm.root`; applied in DiLepton (LepIDSF production 2026-11-26) and TriLepton).
Pending (user): review of the SF maps (`LeptonID/plots/AN/2024/`, step 5) and the final ID-SF check in the DiLepton
regions (step 6); the tnp_tamsa results stay on /d0 until then, then go to /pnfs `SKNanoOutput/TnP/2024/`.

## B2G-25-013 Run 3 (reference)

Private RooFit framework **tnp_tamsa** (`choij1589/tnp_tamsa`, branch `TopHNT-Run3`; KNU `/d0/scratch/choij/tnp_tamsa`),
configs `TopHNT_Muon_Run3_v0.py`, `TopHNT_Electron_Run3_v1.py`. Only the **tight** ID was measured, as one step
covering ID, isolation and impact parameters; the SF is applied to tight leptons only. Reconstruction SFs from the
POGs (electrons: EGM RECO; muons: none in Run 3). Muon ntuples from SKNano `MuonTnPProducer` (NanoAOD), electron
ntuples from the EGM TnPTreeProducer (MiniAOD: e.g. `dr03TkSumPt` filled at all pT, while NanoAOD has 0 below 35 GeV).
Fit: gen-matched MC template (x) Gaussian, RooCMSShape background, pass and fail fitted separately; per systematic set
the largest deviation, sets in quadrature with stat. AN-25-154: `Sections/ObjectID.tex:96-103` (electrons), `:206-211`
(muons).

## Design for 2024 (ntuples from our NanoAODv15, user 2026-11-24)

- **Producers in `HcToWA_Analyzers`:** `MuonTnPProducer` (port of the old one, same branch names; double-muon leg
  flags kept for phase 2.4) and `ElectronTnPProducer` (new; tag = tight electron matched to the single-electron
  triggers; the probe carries every input of our ID, so the numerator is the analysis ID computed by the same code as
  `HcToWABase`). One entry per tag-probe pair; gen matching and `pair_gen_mass` for the MC templates; genWeight and PU
  weight stored.
- **Format:** tnp_tamsa ported to NanoV15, reads the RNTuples directly (legacy RooFit backend; validated against CMSSW
  ROOT 6.26) (`LOG_Computing.md` 2026-11-25).
- **Samples:** data Muon0/Muon1 and EGamma0/EGamma1, periods C-I; MC DYto2Mu/DYto2E 2Jets amcatnloFXFX and 4Jets
  madgraphMLM (MLL 50).
- **Application:** correctionlib JSON loaded by `HcToWABase`; tight-lepton SF with nominal/up/down as lanes
  `MuonIDSF` and `ElectronIDSF`.

## Measurement setup: the POG 2024 central measurements (user, 2026-11-24)

**Muons** follow the MUO 2024 medium-pT measurement (`docs/CMS/MUO/MUO_MediumPt_SFs_2024_20250519.pdf`, summary in `docs/CMS/MUO/README.md`), with our tight ID as the numerator over TrackerMuons:

| | 2024 (MUO central setup) | change from B2G-25-013 Run 3 |
|---|---|---|
| Tag | tight ID, pT > 26, PF iso (dR 0.4) < 0.2, matched to IsoMu24, \|dxy\| < 0.2, \|dz\| < 0.5, pair_probeMultiplicity, !probe_isDuplicated | adds !probe_isDuplicated |
| Probe | TrackerMuons with the same IP cuts (MUO probes general tracks; ID WPs are measured over TrackerMuons) | same |
| Binning | signed eta [-2.4, -2.1, -1.6, -1.2, -0.9, -0.3, -0.2, 0.2, 0.3, 0.9, 1.2, 1.6, 2.1, 2.4] x pT [10, 15, 20, 25, 30, 40, 50, 60, 120, 200] | 13 signed eta bins instead of 4 \|eta\| bins |
| Signal | MadGraph LO DY template (x) Gaussian | nominal MC MadGraph LO (as before) |
| Background | RooCMSShape | same |
| Fit | 70-110 GeV, 80 mass bins | 80 instead of 100 bins |
| Systematics | tag iso < 0.3 / < 0.1; mass bins 160 / 40; mass range 75-115 / 65-105; alternative signal template amc@NLO DY; alternative background exponential | no Crystal Ball alternative; the alternative MC is the alternative signal (in tnp_tamsa it swaps the whole simulation, template and MC efficiency, as B2G-25-013's altmc; user 2026-11-24); window shifted by 5 GeV instead of +-3 |

The 2024 MC: MadGraph LO = DYto2Mu 4Jets madgraphMLM (MLL 50), amc@NLO = DYto2Mu 2Jets amcatnloFXFX (MLL 50).

**Electrons** follow the EGM 2024 electron ID measurement (`docs/CMS/EGM/EGM_EleID_SFs_2024_20250704.pdf`, summary in `docs/CMS/EGM/README.md`), with our tight ID as the numerator over reconstructed electrons:

| | 2024 (EGM central setup) | change from B2G-25-013 Run 3 |
|---|---|---|
| Tag | OR of HLT_Ele32_WPTight_Gsf, HLT_Ele115_CaloIdVT_GsfTrkIdT, HLT_Photon200 (all in the 2024 files); cut-based tight ID; pT > 35 GeV, \|eta\| < 2.5; opposite charge; **tag outside the ECAL gap** 1.4442 < \|eta_SC\| < 1.566 (user 2026-11-24, as B2G-25-013; EGM does not veto it) | was pT > 32, mT(tag, MET) < 45, tag MVA iso for low-pT probes |
| Probe | NanoAOD electron, pT > 10 GeV, \|eta\| < 2.5, dR(tag, probe) > 0.1 | dR cut new |
| Binning | eta_SC [-2.5, -2.0, -1.566, -1.4442, -0.8, 0, 0.8, 1.4442, 1.566, 2.0, 2.5] x pT [10, 20, 35, 50, 70, 100, 200, 300]; above 300 GeV the 200-300 SF with an uncertainty growing linearly to 1 TeV; the two gap columns are not fitted (our ID rejects the gap; left at 0 in `efficiency.root`, set to 1 in the JSON, never looked up) (user 2026-11-24) | pT 50-70 and 70-100 split (was 50-100) |
| MC | DYto2E 2Jets MLL-50 amcatnloFXFX; DYto2E 4Jets MLL-50 madgraphMLM (LO) produced as a separate alternative-MC cross-check, not in the systematic set (user 2026-11-24) | nominal amc@NLO (as before) |
| Fit | EGM framework model: MC template (x) Gaussian, RooCMSShape background (as tnp_tamsa's nominal) | - |
| Systematics | alternative signal fit, alternative background fit (data) | no alternative MC, tag pT or window variations |

Above 100 GeV EGM uses pT(ll)-binned DYto2L samples that are not converted at KNU; we measure 100-200 and 200-300 with the inclusive sample and extrapolate above 300 GeV as EGM proposes (L8).

## Decisions (user)

- **L1 (2026-11-24):** ntuples from our 2024 NanoAODv15 with SKNano 2.0 producers; the old `MuonTnPProducer.cc` is the
  starting point.
- **L2 (POG setups):** muons MadGraph LO (4Jets MLM) nominal, amc@NLO (2Jets FxFx) alternative; electrons amc@NLO
  (DYto2E 2Jets MLL-50) only.
- **L3:** MC templates and efficiencies weighted with genWeight x PU weight, for both leptons (B2G-25-013 muons used
  genWeight only).
- **L4 (revised 2026-11-25):** SFs measured and applied in the scale/smear-corrected pT, with the corrected pair mass in
  the fits (`*_cor` ntuple fields); replaced the 2026-11-24 choice of the uncorrected NanoAOD pT.
- **L5 (EGM setup):** electron tag = OR of Ele32 WPTight, Ele115, Photon200, cut-based tight, pT > 35 GeV (replaced the
  proposal of an Ele30 WPTight tag).
- **L6 (POG setups):** muons tag iso, mass bins, mass range, alternative signal template (amc@NLO), alternative
  background; electrons: the EGM 2024 uncertainty rule (alternative signal and background fits; no altMC, user
  2026-11-25, `LOG_ObjectID.md`).
- **L7 (POG setups):** muons signed eta (13 bins) x pT (9 bins); electrons eta_SC (10 bins) x pT [10, 20, 35, 50, 70,
  100, 200, 300] (L8).
- **L8:** electron pT bins [10, 20, 35, 50, 70, 100, 200, 300] GeV, all from the inclusive DYto2E 2Jets MLL-50 sample.
  Above 300 GeV the 200-300 SF with an uncertainty growing linearly to 1 TeV (EGM 2024 prescription). Statistics
  (Z->ee, 2024): ~600k data / ~300k effective MC probes in 100-200, ~40k / ~20k in 200-300. Share of e-mu electrons:
  11.3% in 100-200, 0.9% in 200-300, 0.14% above 300 GeV.
