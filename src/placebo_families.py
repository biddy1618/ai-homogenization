"""Placebo-calibrated break test for the Table 3 measures (families 11, 13, 14).

Same procedure as ``robust_break.py`` (family 8), applied to each subject measure:

* family 13 (embedding topics, all 30): ``within_cosine`` (up), ``comp_jsd_r`` (up), ``eff_topics_r`` (down)
* family 14 (Stack Exchange tags, 26 SE): ``within_tag_cosine`` (up), ``tag_jsd_r`` (up), ``eff_tags_r`` (down)
* family 11 (same question, 26 SE): ``within_question_cosine`` (up)

For each measure and specification (linear / quadratic underlying trend), the HAC t-statistic of the
2022Q4 slope change is signed so that positive = the direction Table 3 counts, and compared with the
pooled signed t-statistics of matched placebo breaks (pre-2022Q4 data only, as many post-break
quarters as the real break). Calibrated one-sided p = share of placebo t >= real t; Benjamini-Hochberg
over sources. The "nominal" column reproduces the standard count (HAC p < 0.05, right direction).

Note: the ``*_jsd_r`` series measure distance from the pooled pre-ChatGPT mix, so the reference itself
spans the placebo window; their placebo rates are indicative.

Outputs: ``artifacts/summary/data/table3_placebo.csv`` (per source) and ``table3_placebo_summary.csv``.

    python src/placebo_families.py
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from statsmodels.stats.multitest import multipletests

from paths import ALL_SOURCES, ARTIFACTS, source_dir, summary_dir
from robust_break import fit_break
from significance import CHATGPT_QUARTER, _q_ord

ALPHA = 0.05
MIN_SIDE = 8
MEASURES = [  # (family, label, file, column, direction)
    ("13", "converge", "13_topic_decomposition.csv", "within_cosine", 1),
    ("13", "mix shifts", "13_topic_decomposition.csv", "comp_jsd_r", 1),
    ("13", "fewer subjects", "13_topic_decomposition.csv", "eff_topics_r", -1),
    ("14", "converge", "14_tag_topics.csv", "within_tag_cosine", 1),
    ("14", "mix shifts", "14_tag_topics.csv", "tag_jsd_r", 1),
    ("14", "fewer subjects", "14_tag_topics.csv", "eff_tags_r", -1),
    ("11", "converge", "11_same_question.csv", "within_question_cosine", 1),
]
SPECS = ("linear", "quad")


def series(folder: str, fname: str, col: str):
    f = source_dir(folder, ARTIFACTS) / "data" / fname
    if not f.exists():
        return None
    d = pd.read_csv(f)
    if col not in d:
        return None
    d = d.dropna(subset=[col])
    d["_t"] = d["quarter"].map(_q_ord)
    d = d.sort_values("_t")
    return d["_t"].to_numpy(), d[col].to_numpy(dtype=float)


def main() -> None:
    t_real = _q_ord(CHATGPT_QUARTER)
    rows, plac = [], []
    for fam, label, fname, col, sign in MEASURES:
        for folder, corpus, cog in ALL_SOURCES:
            s = series(folder, fname, col)
            if s is None:
                continue
            t_all, y_all = s
            n_post = int((t_all >= t_real).sum())
            pre = t_all < t_real
            t, y = t_all[pre], y_all[pre]
            if n_post < 4 or pre.sum() < 2 * MIN_SIDE:
                continue
            cands = [b for b in range(int(t.min()), t_real)
                     if (t < b).sum() >= MIN_SIDE and (t >= b).sum() >= MIN_SIDE and b + n_post <= t_real]
            for spec in SPECS:
                r = fit_break(t_all, y_all, t_real, spec)
                rows.append({"family": fam, "measure": label, "column": col, "corpus": corpus,
                             "cog_load": cog, "spec": spec, "t_signed": sign * r["t"],
                             "slope_change": r["slope_change"], "p_hac": r["p_hac"],
                             "nominal_sig": bool(sign * r["slope_change"] > 0 and r["p_hac"] < ALPHA)})
                for b in cands:
                    w = t < b + n_post
                    pr = fit_break(t[w], y[w], b, spec)
                    plac.append({"family": fam, "measure": label, "spec": spec, "corpus": corpus,
                                 "t_signed": sign * pr["t"],
                                 "nominal_sig": bool(sign * pr["slope_change"] > 0 and pr["p_hac"] < ALPHA)})
    res, pl = pd.DataFrame(rows), pd.DataFrame(plac)

    out, summ = [], []
    for (fam, label, spec), r in res.groupby(["family", "measure", "spec"], sort=False):
        p = pl[(pl["family"] == fam) & (pl["measure"] == label) & (pl["spec"] == spec)]
        pt = p["t_signed"].to_numpy()
        r = r.copy()
        r["p_cal"] = [(1 + (pt >= tv).sum()) / (1 + len(pt)) for tv in r["t_signed"]]
        r["p_cal_bh"] = multipletests(r["p_cal"], method="fdr_bh")[1]
        r["sig_cal"] = r["p_cal"] < ALPHA
        r["sig_cal_bh"] = r["p_cal_bh"] < ALPHA
        out.append(r)
        se = r["cog_load"] != "external"
        hi, lo = r["cog_load"] == "high", r["cog_load"] == "low"
        summ.append({
            "family": fam, "measure": label, "spec": spec, "n_sources": len(r),
            "placebo_false_rate": float(p["nominal_sig"].mean()), "n_placebo": len(p),
            "nominal": int(r["nominal_sig"].sum()),
            "calibrated": int(r["sig_cal"].sum()), "calibrated_bh": int(r["sig_cal_bh"].sum()),
            "cal_high_low_ext": f"{int(r.loc[hi, 'sig_cal'].sum())}/{int(r.loc[lo, 'sig_cal'].sum())}"
                                f"/{int(r.loc[~se, 'sig_cal'].sum())}",
            "cal_sites": ", ".join(r.loc[r["sig_cal"], "corpus"]),
        })
    res = pd.concat(out, ignore_index=True)
    summ = pd.DataFrame(summ)
    d = summary_dir(ARTIFACTS) / "data"
    res.to_csv(d / "table3_placebo.csv", index=False)
    summ.to_csv(d / "table3_placebo_summary.csv", index=False)
    pd.set_option("display.width", 250)
    pd.set_option("display.max_colwidth", 120)
    print(summ.drop(columns="cal_sites").to_string(index=False))
    print()
    for _, s in summ[summ["spec"] == "quad"].iterrows():
        print(f"[{s['family']} {s['measure']}, quad] calibrated: {s['cal_sites'] or '-'}")


if __name__ == "__main__":
    main()
