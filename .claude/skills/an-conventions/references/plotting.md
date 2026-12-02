# Plotting rules for AN-26-267 figures

These rules apply to every figure of the AN and to any change made to a figure. They have two parts:
- **The frame** is the same for every plot and belongs to the central plotter (`Common/Tools/plotter.py`). The frame covers the canvas, the CMS label, the colors, the layout and the size.
- **The information text** describes one plot and may be set per plot.

The rules apply from the user's decision of 2026-12-02. The design behind them is in `docs/PLAN_Plotting.md`, and the AN-specific choices are in `criteria.md` [AN-3], [AN-4].

Why the split: the AN has more than 400 figures from 17 scripts. A frame fixed in one place stays consistent through every regeneration, and a style change (for example the PAS "Preliminary" preset) is one edit. The information text differs from plot to plot, so it stays with the plot.

## P: Fixed by the central plotter (never overridden in a plotting script)

| ID | Rule | Check |
|---|---|---|
| P1 | **Canvases.** Every figure is drawn with a plotter canvas: `StackCanvas`, `ShapeCanvas`, `EffCanvas`, `GraphCanvas`, `ImpactCanvas` or `Map2DCanvas`. A script never builds its own `TCanvas`, `cmsCanvas`, pad or matplotlib figure. If a plot needs something the plotter lacks, the plotter gets a new canvas or a new cfg key, tested in `Common/Tools/test_plotter.py`, so that every script can use it. | `check_plots.py` |
| P2 | **CMS label.** The `an` style draws "CMS" + "Work in progress", or "CMS Simulation Work in progress" when no data are drawn. The canvas decides this from the data it is given. The luminosity / √s header comes from `config/plotting/eras.json`, and is "(13.6 TeV)" alone for shape-only plots. A script never sets the label text, the extra text, the header, or the label position (`iPos`). Never "Preliminary" or a bare "CMS" in the AN. | `check_plots.py`, look |
| P3 | **Size and frame.** The canvas size (square), pad split, margins, fonts, axis title and label sizes, tick lengths and marker sizes are the plotter's. A script never sets them. | `check_plots.py` |
| P4 | **Colors.** Backgrounds use `PALETTE_LONG` by role, through `config/plotting/groups.json`, with the stack order of that table. Signals use `SIGNAL_COLORS`, line width 3, unfilled. The uncertainty band is hatch 3004 in color 12. A script takes colors only from these, by group or index, never a new hex value or a ROOT color constant. Line styles and marker shapes (`ROOT.kDashed`, `kOpen...`) are free, because they keep a figure readable in black and white (PG L554). | `check_plots.py` |
| P5 | **Layout constants:** legend and signal-legend text sizes, caption size, default headroom, ratio title "Data / Pred.", band label "Stat.+Syst.", ratio range [0.5, 1.5] by default. | `check_plots.py`, look |
| P6 | **Output.** `plotter.save` writes `<Module>/plots/AN/2024/...` (PNG) for `--style an` and `<Module>/plots/PW/2024/...` (PDF) for `--style pw`. The AN copies the AN-style PNG into `docs/AN-26-267/Figures/<Section>/2024/...`, under the same file name. | `check_plots.py` |

A frame defect (a wrong label, an overlapping header, a bad size) is fixed in `plotter.py`, for all plots at once. That is a change to shared code: report it with the plots it affects, and do not edit `plotter.py` from a convention pass.

## I: Information text (may be set per plot, through cfg keys only)

| ID | What | How | Rules |
|---|---|---|---|
| I1 | **Caption and text lines:** the region or channel, the mass point, the fit stage, a selection, a quoted value such as a p-value. | `cfg["caption"]`, `cfg["text"]`, `cfg["textPos"]` | Keep it minimal. A plot carries what identifies it, and the rest goes in the AN caption (user, plot style). ROOT TLatex with the same symbols as the text macros (`m(#mu^{+}#mu^{-})`, `m_{H^{+}}`, `m_{A}`). No "Preliminary". Eras and Run 2 / Run 3 are allowed [AN-2]. |
| I2 | **Legend entries:** group labels, signal header, data and band labels. | `groups.json` labels, script label arguments, `cfg["signalHeader"]`, `cfg["dataLabel"]`, `cfg["bandLabel"]` | Paper process names: "Nonprompt", "Conversion", "Diboson", "$t\bar{t}$X", "Other" (not "Others"). The band label states what the band is ("Stat.+Syst.", "Stat.", "MC stat."). Signal labels give the mass point "(130, 90)" under the header "(m_{H^{+}}, m_{A}) [GeV]". |
| I3 | **Axes:** titles, ranges, rebinning, log scale, headroom. | `<Module>/configs/histkeys.json`, `cfg["xTitle"]`, `cfg["yTitle"]`, `cfg["rTitle"]`, `xRange`, `yRange`, `rRange`, `rebin`, `logy`, `yHeadroom` | The units go in brackets, `p_{T} [GeV]` (PG L532). The y title is "Events / 5 GeV" for fixed bins and "Events / bin" for variable bins (PG L534, L538). Multiplicities get integer ticks. |
| I4 | **Positions** of the legend, caption and text. | `cfg["legend"]`, `cfg["signalLegend"]`, `cfg["textPos"]` | Move them only so that nothing overlaps (the CMS label, the header, the data, the axis values). Sizes stay the plotter's. |
| I5 | **Lines and markers drawn for the content:** mass-window lines, a threshold, a reference value. | `cfg["vlines"]`, `cfg["vlineColor"]` | The line must exist if the AN caption names it, and vice versa ([B2G] Greg Fig. 5). |

## Updating a figure

1. **Find the source.** The `%% src:` line above the figure names the module plot (`local:<Module>/plots/AN/2024/...png`) and the script. If it does not, run `check_plots.py --figures` to match the AN copy to a module plot, then find the script that writes that output (grep the module's `python/plot*.py` for the category).
2. **Look at the plot.** Open the PNG with the Read tool and check it against `criteria.md` F1-F6 and the rules above.
3. **Change only the information text,** through the cfg keys of I1-I5, in the script or in `histkeys.json` / `groups.json`. If the fix is in the frame (P1-P6), report it instead.
4. **Regenerate locally:**
   ```bash
   ~/micromamba/bin/micromamba run -n NanoV15 python3 <Module>/python/<script>.py --style an [its arguments]
   ```
   - The arguments are those of the src line, or the script's docstring.
   - Inputs are read from the local mirror (`SKNanoOutput/` = `/mnt/SKNanoOutput_Run3`) or from result JSONs. Never start KNU jobs for a figure. If the inputs are not local, report it.
   - Run the PW style too (`--style pw`) when the script makes it, so that the two stay in step.
5. **Look at the new PNG** and confirm the change and that nothing else moved.
6. **Copy it into the AN** (`docs/AN-26-267/Figures/...`, the same name as before). Update that figure's `%% src:` line with the date and, if it carries one, the new md5. This is the one comment-line edit a convention pass makes.
7. **Caption:** if the information text moved between the plot and the AN caption, update the caption so that the two agree (C2, I5).
8. **Report:**
   - the scripts and config files changed (they are in ChargedHiggsAnalysisV4, committed by the main session, never by the skill);
   - the figures regenerated;
   - the frame defects reported.
