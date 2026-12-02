# Source this file (bash or zsh) to work with ChargedHiggsAnalysisV4 in a terminal:
#   source setup.sh
# Activates the NanoV15 environment (Python 3.14, ROOT 6.40) and sets WORKDIR and PYTHONPATH, so that
# `python3 <Module>/python/<script>.py`, `import plotter` and `root` work from any directory.
# Local (Fedora): ~/micromamba/envs/NanoV15. KNU login nodes: /d0/scratch/choij/micromamba_envs/envs/NanoV15.

if [ -n "$ZSH_VERSION" ]; then
    _src="${(%):-%x}"
    _shell=zsh
else
    _src="${BASH_SOURCE[0]}"
    _shell=bash
fi
export WORKDIR="$(cd "$(dirname "$_src")" && pwd)"

case "$(hostname)" in
    *knu*)
        export MAMBA_ROOT_PREFIX=/d0/scratch/choij/micromamba_envs
        _mamba=/d0/scratch/choij/micromamba_bin/micromamba
        ;;
    *)
        export MAMBA_ROOT_PREFIX="$HOME/micromamba"
        _mamba="$HOME/micromamba/bin/micromamba"
        ;;
esac

if [ -x "$_mamba" ]; then
    eval "$("$_mamba" shell hook -s "$_shell")"
    micromamba activate NanoV15
else
    echo "setup.sh: micromamba not found at $_mamba" >&2
fi

case ":$PYTHONPATH:" in
    *":$WORKDIR/Common/Tools:"*) ;;
    *) export PYTHONPATH="$WORKDIR/Common/Tools${PYTHONPATH:+:$PYTHONPATH}" ;;
esac

echo "WORKDIR=$WORKDIR, env $(basename "${CONDA_PREFIX:-none}"), $(root-config --version 2>/dev/null | sed 's/^/ROOT /')"
unset _src _shell _mamba
