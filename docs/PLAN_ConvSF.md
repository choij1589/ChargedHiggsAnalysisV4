# PLAN: conversion background and its scale factor for 2024 (phase 3.4)

Goal: measure the conversion scale factor (ConvSF) per channel in a Z gamma control region with the 2024 data, as
B2G-25-013 did per era, with the 2024 objects, corrections and nonprompt estimate. Written 2026-11-27 from a survey of
AN-25-154, B2G-25-013 and the V3/SKNanoAnalyzer code (paths relative to `docs/previous_analysis/`).

**Status: done.** ConvSF measured on the final TriLepton production and used for the limits of this round (user,
2026-11-29): e mu mu 0.758 +- 0.078, mu mu mu 0.946 +- 0.126 (replaced the first-production values 0.759 / 0.947
accepted 2026-11-27). e e mu ZG region measured 2026-11-30: 0.648 +- 0.151. Details in `LOG_BkgEst.md`. Open: which SF
applies to e e mu (user); next iteration: the DYGto2LG comparison (C1 (b)) with a DY overlap removal on the parent
photon of the conversion pair.

## What is reproduced, and what changes

| Item | B2G-25-013 (AN-25-154) | 2024 |
|---|---|---|
| Definition | internal conversions (gamma* -> ll, virtuality < (4 GeV)^2; muons ~100% internal) and external conversions (electrons) (`AN-25-154/Sections/BkgEst.tex:405`) | same |
| Samples | DY 2J + TTG (no WWG in Run 3) | DY 2J + TTG nominal, DYGto2LG cross-check (C1) |
| Truth matching | >= 1 tight lepton of type 4/5 or -5/-6 (`AnalyzerCore.cc:1667-1708`); no veto | GetLeptonType port, with a veto (C2) |
| Control region | ZG1E2Mu / ZG3Mu (`PromptAnalyzer.py:684-772`) | same selection on the 2024 objects (C3) |
| Formula | SF = (N_data - N_nonconv) / N_conv on m(3l) | same; cross sections of `config/xsec_2024.csv` |
| Uncertainty | stat (+) nonprompt (+) theory, only the up shift | stat (+) nonprompt (Total_Up / Total_Down rates) (+) theory, up and down (C4) |
| Numbers | e mu mu 0.51-0.75, mu mu mu 0.53-1.13 per era | one value per channel |
| Use | central SF on the conversion template, lnN per channel | same |

Known mismatches in the old analysis, not carried over: the CR conversion filter tested only DYJets / TTG
(`PromptAnalyzer.py:661`); the AN says leptons from hadrons are removed from the conversion samples, the code only
requires one conversion lepton; the nonprompt and theory components used only |up - central| (`measConvSF.py:335, 354`).

## Decisions (user, 2026-11-27)

- **C1 samples: (c)**, DY 2J + TTG nominal (as B2G), DYGto2LG + TTG with a DY overlap removal as the cross-check. TTG
  stitched on the generator photon pT (inclusive < 100, PTG100 100-200, PTG200 > 200 GeV; the 2024 samples overlap).
  The cross-check does not hold as built (DY internal conversions double counted, `LOG_BkgEst.md` 2026-11-27); the
  comparison with a fixed overlap removal is deferred to the next iteration (user).
- **C2 truth matching: GetLeptonType port with a veto**: an event of a conversion sample is kept only if >= 1 tight
  lepton is of type 4, 5, -5 or -6 and no other lepton is of type -1 to -4 (hadronic origin or unmatched), as the B2G
  AN text describes; same filter in SR and CR for DY, TTG and DYGto2LG; prompt MC unfiltered.
- **C3 ZG CR selection: the B2G selection, unchanged** (3 tight leptons, no extra loose, MET < 40 GeV, N_b = 0, off-Z
  pair(s), |m(3l) - 91.2| < 10 GeV, trigger-safe cuts) on the 2024 objects; no extra diagnostics ("the conversion
  background is a small part of the background").
- **C4 uncertainty: stat (+) nonprompt (+) theory, larger of up/down per component**, one lnN per channel, channels
  uncorrelated. Theory from the B2G Run 3 xsecErr (ggZZ 15%, ttZ 7.5%, ttW 12%, ttH 10%, tZq 3.5%), 50% fallback,
  except WZ: MATRIX NNLO scale (+) PDF, 1.6%, and ZZ: MATRIX nNNLO scale (+) PDF, 4.2%.
- **C5 MC corrections: the DiLepton weights** (PU, electron reco SF, our ID SFs, trigger SF T1, b-tag 1a); no top pT,
  no muon reco SF, no WZ N_jet SF. Their uncertainties do not enter the ConvSF (as B2G).
- **C6 scope: (a)**, one C++ TriLepton analyzer for SR, ZG CR and WZ CR ("no reason to use python"); **the SR data stay
  blinded throughout the feasibility study**.
