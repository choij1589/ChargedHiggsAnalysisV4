"""Rank-based b-jet promotion of zero-b diboson events (docs/PLAN_ParticleNet.md P6, revised 2026-11-30; method of
AN-25-154 Sec. EventSel / ChargedHiggsAnalysisV3 ParticleNetMD/python/dibosonRankPromote.py, measured on 2024).

Per (sample, channel), from the genuine events (all tight, N_b >= 1, the diboson training selection):
  P(n_b = 1 | g), P(n_b >= 2 | g)          g = nJets group 2, 3, >= 4 (the SR has nJets >= 2)
  P(rank | n_b = 1, g)                      pT rank (0 = leading jet) of the b-tagged jet
  P(rank pair | n_b >= 2, g)                ranks (r1 < r2) of the two leading b-tagged jets
Each zero-b event (all tight, N_b = 0, nJets >= 2) draws n_b in {1, 2} and the rank(s) (restricted to its own jets and
renormalized), deterministically from a hash of (sample, channel, entry, event); the drawn jets get jet_isBtagged = 1.
Calibration, as before: (1) nJets shape weight genuine / promoted (unit-normalized, bins 2, 3, 4, 5, >= 6); (2) (pT, |eta|)
weight of each promoted b jet from the unit-normalized 2D ratio of the inclusive genuine b jets and the nJets-reweighted
promoted b jets (b-tag efficiency binning), product over the promoted jets.
Optional cap (classes.json promotion.max_ratio): at most max_ratio x n_genuine promoted events, a uniform deterministic
subsample after the calibration (user 2026-11-30: 3, to bound the epoch time; the class weight is unchanged).
Normalization per (sample, channel): genuine + promoted carry the genuine yield Y_gen, split by event count
(genuine w x n_g / (n_g + n_p); promoted w_cal x (Y_gen / sum w_cal) x n_p / (n_g + n_p)), so the per-event weights stay
comparable and the WZ / ZZ composition of the class is the genuine one.
"""
import numpy as np
import awkward as ak

from bands import uniform_hash

NJ_GROUPS = (2, 3, 4)          # group of an event: min(nJets, 4)
NJ_BINS = (2, 3, 4, 5, 6)      # nJets weight bins: 2, 3, 4, 5, >= 6
ETA_BINS = np.array([0.0, 0.8, 1.6, 2.1, 2.5])
PT_BINS = np.array([20, 30, 50, 70, 100, 140, 200, 300, np.inf])
MAX_RANK = 16                  # pair code r1 * MAX_RANK + r2


def _group(nj):
    return np.minimum(nj, NJ_GROUPS[-1])


def _njbin(nj):
    return np.minimum(nj, NJ_BINS[-1]) - NJ_BINS[0]


def _norm(h):
    s = h.sum()
    return h / s if s > 0 else h


def measure(gen):
    """Tables from the genuine events (awkward record array with jet_pt, jet_isBtagged; weights w)."""
    arr, w = gen["arr"], gen["w"]
    isb = ak.values_astype(arr["jet_isBtagged"], bool)
    nj = ak.to_numpy(ak.num(arr["jet_pt"]))
    nb = ak.to_numpy(ak.sum(isb, axis=1))
    rank = ak.local_index(arr["jet_pt"])
    brank = rank[isb]
    g = _group(nj)
    t = {"p1": {}, "rank1": {}, "pair": {}}
    for gg in NJ_GROUPS:
        m = (g == gg) & (nb >= 1)
        tot = w[m].sum()
        t["p1"][gg] = float(w[m & (nb == 1)].sum() / tot) if tot > 0 else 1.0
        h = np.zeros(MAX_RANK)
        m1 = m & (nb == 1)
        r1 = ak.to_numpy(ak.firsts(brank[m1]))
        np.add.at(h, np.minimum(r1, MAX_RANK - 1), w[m1])
        t["rank1"][gg] = np.clip(h, 0, None)
        hp = np.zeros(MAX_RANK * MAX_RANK)
        m2 = m & (nb >= 2)
        r = ak.to_numpy(brank[m2][:, :2])
        code = np.minimum(r[:, 0], MAX_RANK - 1) * MAX_RANK + np.minimum(r[:, 1], MAX_RANK - 1)
        np.add.at(hp, code, w[m2])
        t["pair"][gg] = np.clip(hp, 0, None)
    return t


def _draw(p, u):
    """Index drawn from probability rows p [n, k] with uniforms u [n] (rows renormalized; all-zero rows -> uniform)."""
    s = p.sum(axis=1, keepdims=True)
    p = np.where(s > 0, p / np.where(s > 0, s, 1), np.where(p.shape[1] > 0, 1.0 / p.shape[1], 0))
    c = np.cumsum(p, axis=1)
    return np.minimum((c < u[:, None]).sum(axis=1), p.shape[1] - 1)


def promote(zero, t, sample, ch_id):
    """Promoted jet_isBtagged (awkward) and n_b for the zero-b events `zero` (dict arr, entry)."""
    arr = zero["arr"]
    nj = ak.to_numpy(ak.num(arr["jet_pt"]))
    ev = ak.to_numpy(arr["event"]).astype(np.uint64)
    u1 = uniform_hash(sample + "#promote", ch_id, zero["entry"], ev, 7)
    u2 = uniform_hash(sample + "#promote", ch_id, zero["entry"], ev, 8)
    g = _group(nj)
    p1 = np.array([t["p1"][gg] for gg in g]) if len(g) else np.zeros(0)
    nb = np.where(u1 < p1, 1, 2)
    nb = np.where(nj < 2, 1, nb)
    r1 = np.full(len(nj), -1)
    r2 = np.full(len(nj), -1)
    for n in np.unique(nj):
        m = nj == n
        gg = int(_group(n))
        k = min(int(n), MAX_RANK)
        # single b jet: ranks 0..n-1
        s = m & (nb == 1)
        if s.any():
            p = np.tile(t["rank1"][gg][:k], (s.sum(), 1))
            r1[s] = _draw(p, u2[s])
        # two b jets: pairs (a < b < n)
        d = m & (nb == 2)
        if d.any():
            pairs = [(a, b) for a in range(k) for b in range(a + 1, k)]
            pv = np.array([t["pair"][gg][a * MAX_RANK + b] for a, b in pairs])
            idx = _draw(np.tile(pv, (d.sum(), 1)), u2[d])
            pa = np.array(pairs)
            r1[d], r2[d] = pa[idx, 0], pa[idx, 1]
    rank = ak.local_index(arr["jet_pt"])
    isb = (rank == r1[:, None]) | (rank == r2[:, None])
    dt = ak.to_numpy(ak.flatten(arr["jet_isBtagged"])).dtype
    return ak.values_astype(isb, dt), nb


def _bjet_hist(arr, isb, w):
    pt = ak.flatten(arr["jet_pt"][isb])
    eta = np.abs(ak.flatten(arr["jet_eta"][isb]))
    ww = ak.flatten(ak.broadcast_arrays(w, arr["jet_pt"][isb])[0])
    h, _, _ = np.histogram2d(np.clip(ak.to_numpy(pt), 20, 1e5), np.clip(ak.to_numpy(eta), 0, 2.4999),
                             bins=[PT_BINS, ETA_BINS], weights=ak.to_numpy(ww))
    return h


def calibrate(gen, zero, isb_p):
    """nJets and (pT, |eta|) calibration weights of the promoted events; returns (w_nj, w_pteta, tables)."""
    nj_g = ak.to_numpy(ak.num(gen["arr"]["jet_pt"]))
    nj_p = ak.to_numpy(ak.num(zero["arr"]["jet_pt"]))
    hg = np.bincount(_njbin(nj_g), weights=gen["w"], minlength=len(NJ_BINS))
    hp = np.bincount(_njbin(nj_p), weights=zero["w"], minlength=len(NJ_BINS))
    hg, hp = _norm(hg), _norm(hp)
    wnj_tab = np.where(hp > 0, hg / np.where(hp > 0, hp, 1), 1.0)
    w_nj = wnj_tab[_njbin(nj_p)]
    isb_g = ak.values_astype(gen["arr"]["jet_isBtagged"], bool)
    h2g = _norm(_bjet_hist(gen["arr"], isb_g, gen["w"]))
    isb_pb = ak.values_astype(isb_p, bool)
    h2p = _norm(_bjet_hist(zero["arr"], isb_pb, zero["w"] * w_nj))
    wpe_tab = np.where(h2p > 0, h2g / np.where(h2p > 0, h2p, 1), 1.0)
    pt = zero["arr"]["jet_pt"][isb_pb]
    eta = np.abs(zero["arr"]["jet_eta"][isb_pb])
    ip = np.clip(np.searchsorted(PT_BINS, np.clip(ak.to_numpy(ak.flatten(pt)), 20, 1e5), side="right") - 1, 0, len(PT_BINS) - 2)
    ie = np.clip(np.searchsorted(ETA_BINS, ak.to_numpy(ak.flatten(eta)), side="right") - 1, 0, len(ETA_BINS) - 2)
    wj = ak.unflatten(wpe_tab[ip, ie], ak.num(pt))
    w_pe = ak.to_numpy(ak.prod(wj, axis=1))
    return w_nj, w_pe, {"njets_weight": wnj_tab.tolist(), "pteta_weight": wpe_tab.tolist()}


def run(gen, zero, sample, ch_id, max_ratio=None):
    """Promote and calibrate one (sample, channel). gen / zero: dicts with arr, w, entry.
    max_ratio: keep at most max_ratio x n_genuine promoted events (uniform, deterministic subsample by a hash of
    (sample, channel, entry, event); the calibration tables use all zero-b events).
    Returns (promoted arr, promoted weights, genuine weight scale, kept entries, info)."""
    t = measure(gen)
    isb_p, nb_p = promote(zero, t, sample, ch_id)
    w_nj, w_pe, cal = calibrate(gen, zero, isb_p)
    w_cal = zero["w"] * w_nj * w_pe
    n_all = len(w_cal)
    keep = np.ones(n_all, bool)
    if max_ratio and n_all > max_ratio * len(gen["w"]):
        u = uniform_hash(sample + "#subsample", ch_id, zero["entry"],
                         ak.to_numpy(zero["arr"]["event"]).astype(np.uint64), 9)
        keep = u < max_ratio * len(gen["w"]) / n_all
        zero = {"arr": zero["arr"][keep], "w": zero["w"][keep], "entry": zero["entry"][keep]}
        isb_p, nb_p, w_nj, w_pe, w_cal = isb_p[keep], nb_p[keep], w_nj[keep], w_pe[keep], w_cal[keep]
    ng, npr = len(gen["w"]), len(w_cal)
    ygen = gen["w"].sum()
    f_g, f_p = ng / (ng + npr), npr / (ng + npr)
    w_prom = w_cal * (ygen / w_cal.sum()) * f_p if w_cal.sum() != 0 else w_cal
    arr = ak.with_field(zero["arr"], isb_p, "jet_isBtagged")
    arr = ak.with_field(arr, nb_p.astype(ak.to_numpy(zero["arr"]["nBJets"]).dtype), "nBJets")
    nb_gen = ak.to_numpy(ak.sum(ak.values_astype(gen["arr"]["jet_isBtagged"], bool), axis=1))
    info = {"n_genuine": ng, "n_promoted": npr, "n_zero_b": n_all, "max_ratio": max_ratio, "Y_genuine": float(ygen), "genuine_scale": f_g,
            "p1": {str(k): v for k, v in t["p1"].items()},
            "rank1": {str(k): (v / v.sum()).round(4).tolist()[:8] if v.sum() > 0 else [] for k, v in t["rank1"].items()},
            "nb_fraction_genuine": {"1": float(gen["w"][nb_gen == 1].sum() / ygen), "2+": float(gen["w"][nb_gen >= 2].sum() / ygen)},
            "nb_fraction_promoted": {"1": float(w_prom[nb_p == 1].sum() / w_prom.sum()), "2": float(w_prom[nb_p == 2].sum() / w_prom.sum())},
            "w_nj_range": [float(w_nj.min()), float(w_nj.max())], "w_pteta_range": [float(w_pe.min()), float(w_pe.max())],
            **cal}
    return arr, w_prom, f_g, zero["entry"], info
