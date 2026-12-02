# PLAN: plotting library and scripts (2024)

Goal: one shared plotting library, `Common/Tools/plotter.py` in this repository, used by every plotting script. It has
two style modes, one for the AN and one for private talks, and is written for the single 2024 era. Written 2026-11-24
from a survey of the ChargedHiggsAnalysisV3 plotting scripts (103 active files with diverging label modes, CMS-mark
positions, lumi headers, legends, colours, ratio titles and headroom; `ComparisonCanvas` never set the log scale;
`import plotter` had side effects; nothing knew 2024).

**Status: done** (2026-11-24, extended with the later modules). `cmsstyle` 0.5.0 in `NanoV15` locally and on KNU;
`Common/Tools/{plotter,histutils,test_plotter}.py`, `config/plotting/{eras,groups,systematics_DiLepton}.json`;
DiLepton scripts `DiLepton/python/{plot,cutflow,plotZPeak,plotJetVetoMap}.py`. Overflow is not folded by default; a
histkey can ask for it with `"overflow": true`.

## Design

### Layout in this repository

```
Common/Tools/plotter.py      styles, era registry, canvases, colours, output paths
Common/Tools/histutils.py    loading, grouping, systematic envelope, correlated total (port of HistoUtils)
Common/Tools/test_plotter.py toy histograms drawn in every canvas and style
config/plotting/eras.json    era -> lumi (/fb), CoM (TeV), data streams; 2024 only for now
config/plotting/groups.json  group -> member aliases, colour, legend label, stack position
config/plotting/systematics_<Analyzer>.json  lanes per channel, (up, down), shape or rate
<Module>/configs/histkeys.json  per-histogram axis titles, ranges, rebinning, log scale
<Module>/python/plot*.py     thin scripts: parse arguments, load, call one canvas
```

The modules follow the analyzers: `DiLepton/` first, later `MeasTrigEff/`, `MeasFakeRate/`, `TriLepton/`, `SignalRegionStudy/`. Paths are resolved from the repository root (found from `plotter.py`'s location), never from the working directory.

### Style modes

One argument everywhere, `--style {an,pw}` (default `an`). The canvas decides "data" vs "simulation" from whether a data histogram is drawn, so no script sets label text.

| | `an` (analysis note) | `pw` (private talks) |
|---|---|---|
| Mark | "CMS" (font 61) | "Private work" + "(CMS data)" / "(CMS simulation)" (font 52), no CMS logo text |
| Extra text | "Work in progress"; simulation-only plots: "Simulation Work in progress" | none |
| Header | "109.8 fb^{-1} (13.6 TeV)"; shape-only plots: "(13.6 TeV)" | same |
| Format | PNG | PDF |
| Output | `<Module>/plots/AN/2024/<channel>/<lane>/<histkey>.png` | `<Module>/plots/PW/2024/<channel>/<histkey>.pdf` (Central only) |

- The label is set on every draw, and `SetCmsText` is restored afterwards, so no global state leaks between plots.
- Placement follows the V3 standard: iPos 11 for both modes (the custom `cmsPosX/Y` was only for the paper mark).
- `paper` and `preliminary` presets can be added later with one table entry each; they are not needed for the feasibility study.

### One layout (from the V3 standard, applied to both modes)

- Legend `(0.650, 0.545, 0.970, 0.870)`, text 0.036; signal legend `(0.650, 0.270, 0.970, 0.515)`, text 0.034, header "(m_{H^{+}}, m_{A}) [GeV]", colours `#d81b60, #2ca02c, #000000, #0099b4`, width 3.
- Caption: bold region over the lepton flavours, size 0.063 at (0.22, 0.75).
- Ratio: "Data / Pred.", band "Stat.+Syst." (hatch 3004, colour 12), range [0.5, 1.5] unless the histkey says otherwise.
- Headroom 1.6 (×1.4 for η plots, as in V3); `logy` really sets the log scale.
- Data points: `dataErrorX0` for equal-width bins, `maxDigits = 3`.
- Axis titles follow one convention: `m(...)`, `p_{T}^{miss}`, `#mu_{1}`.

### Colours and stack order by group

One table in `config/plotting/groups.json`, so the role mapping cannot drift between scripts:

| Group | Colour (`PALETTE_LONG`) | Used in |
|---|---|---|
| Nonprompt / DY (Z) | [0] blue, top of the stack | SR / DiLepton |
| Diboson (VV) | [1] orange | both |
| $\ttbar$X / $\ttbar$ (TT) | [2] red | both |
| Conversion / W | [3] grey | SR / DiLepton |
| Other / single t (ST) | [4] purple, bottom | SR / DiLepton |

Stack order (bottom to top) and legend order come from the same table. The paper group names (Diboson, $\ttbar$X, Nonprompt, Conversion, Other) are the SR labels; the DiLepton CR keeps Z, W, TT, ST, VV.

### Canvases

| Canvas | For | Notes |
|---|---|---|
| `StackCanvas` | data vs stacked prediction + signals, ratio, band | port of `ComparisonCanvas`, logy fixed |
| `ShapeCanvas` | normalized shapes with optional ratio to a reference | port of `KinematicCanvas(WithRatio)`; the corrected vs uncorrected and with/without-correction comparisons (Z->ee peak, top pT, `_NotImplemented` lanes) |
| `Map2DCanvas` | 2D maps | jet eta-phi before/after the veto map (JERC asks for these in the AN), later efficiency and SF maps |
| `EffCanvas` | TGraphAsymmErrors with data/MC ratio | trigger and ID efficiencies; replaces the 4 MeasTrigEff copies |
| `GraphCanvas`, `ImpactCanvas` | limit / pull graphs, impacts | SignalRegionStudy plots (B2G-25-013 paper limit-plot conventions) |

### Inputs

- **Source:** SKNano 2.0 outputs, `<output>/<Analyzer>/<flags>/2024/<sample>.root`, histograms at `{channel}/{lane}/{histkey}`. 
- **Where plots run:** locally, in `NanoV15`. The histogram files are synced from KNU `/pnfs/knu.ac.kr/data/cms/store/user/choij/SKNanoOutput/` to the local `SKNanoOutput/` (a local disk, `/mnt/SKNanoOutput_Run3`), so the AN figures are made next to the AN. Only histogram files are synced.
- **Samples to groups:** aliases from `config/sample_aliases_2024.json` and groups from `config/plotting/groups.json`.
- **Systematics:** the envelope (per bin, max(|up|, |down|), added in quadrature to stat) and the correlated total, ported from `HistoUtils`, with one era. `_NotImplemented` lanes are read like any other lane.

### DiLepton plot layout (user, 2026-11-26)

`DiLepton/plots/AN/2024/<channel>/Central/` = the current production (`PRODUCTION` in `plot.py`) with every correction
applied, full band; `<channel>/No<Factor>/` = one correction removed (`<Factor>_NotImplemented`: NoMuonIDSF,
NoElectronIDSF, NoElectronRecoSF, NoBtagSF, NoPileupReweight, NoElectronTrigSFProxy, ...), MC stat band;
`<channel>/TopPtReweight_Applied/` (optional correction not in Central); `<channel>/corrections.txt` = total data/MC
per set. `plot.py --channel all --all-lanes` finds the lanes in the production. Purpose: the AN defines the dilepton
control regions first and shows in each object section what its correction does.

## Decisions

- **P1 (decided):** AN-mode simulation-only plots are labelled "CMS Simulation Work in progress".
- **P2 (decided):** plots run locally in `NanoV15`, on histogram files synced from KNU into the local `SKNanoOutput/`.
- **P3 (decided):** ratio title "Data / Pred." in both styles, as in the V3 paper-style plots (`TriLepton/python/paper_plotting.py:64`); V3's private-work "Obs. / Pred." is not used.
- **P4 (decided, user 2026-12-02):** the frame of every plot (canvas, CMS label and "Work in progress" layout, colors,
  layout constants, size) comes only from `Common/Tools/plotter.py`; scripts never override it. The information text
  (caption, text lines, legend labels, axis titles and ranges, element positions) may be set per plot through cfg keys.
  Rules and the figure-update procedure: `.claude/skills/an-conventions/references/plotting.md` (IDs P1-P6, I1-I5);
  `scripts/check_plots.py` of that skill audits the scripts and finds stale AN figure copies.
