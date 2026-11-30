#!/bin/bash
# Fit tests in the e e mu sideband SB_eemu (cards from SignalRegion/python/sbEEMu.py), local Combine:
#   SRS_BINDS=/mnt/SKNanoOutput_Run3 bash SignalRegionStudy/scripts/cmssw_local.sh 'bash ../SignalRegion/scripts/runSBeemu.sh [obs ...]'
# Per observable: text2workspace; MultiDimFit background-only (r = 0 frozen; fit result with pulls and constraints);
# GoodnessOfFit saturated on data and on NTOYS frequentist toys (B2G: toys from the post-fit model, --toysFrequentist),
# in NSEED seeds. Outputs in SKNanoOutput/SignalRegionStudy/2024/SB_eemu/<obs>/.
set -e
BASE=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)/SKNanoOutput/SignalRegionStudy/2024/SB_eemu
NTOYS=${NTOYS:-100}
NSEED=${NSEED:-5}
OBS=${*:-"pair_mass trilep_mass nonZLep_pt jets_size bjets_size"}
FR="--freezeParameters r --setParameters r=0"
for o in $OBS; do
    cd $BASE/$o
    text2workspace.py datacard.txt -o ws.root > t2w.log 2>&1
    # background-only fit with the covariance (pulls, constraints): MultiDimFit (FitDiagnostics hangs in its Hesse
    # step with the frozen POI of the dummy signal)
    combine -M MultiDimFit -d ws.root $FR -n .bonly --algo none --saveFitResult --robustHesse 1 > fit_bonly.log 2>&1
    combine -M GoodnessOfFit -d ws.root --algo saturated $FR -n .gof.data > gof_data.log 2>&1
    for s in $(seq 1 $NSEED); do
        combine -M GoodnessOfFit -d ws.root --algo saturated $FR -n .gof.toys -t $NTOYS -s $((1000 + s)) \
            --toysFrequentist > gof_toys_$s.log 2>&1 &
    done
    wait
    echo "$o done"
done
