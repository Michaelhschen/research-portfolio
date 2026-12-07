"""Exploratory conditional associations, not causal estimates of AI adoption.

Baseline and sensitivity definitions are explicit below. All published tables are
generated, not copied into prose. No specification is selected by significance.
"""
from pathlib import Path
import json
import itertools
import numpy as np
import pandas as pd
import scipy.stats as st
import statsmodels.formula.api as smf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

def load():
    p = pd.read_csv(ROOT / "data" / "labor.csv", parse_dates=["date"])
    e = pd.read_csv(ROOT / "data" / "exposure.csv")
    p = p.merge(e, on="group", how="left", validate="many_to_one")
    assert p.lm_exposure_2019_z9.notna().all()
    p["time"] = p.date.dt.strftime("%Y-%m")
    p["season"] = p.group + ":" + p.date.dt.month.astype(str)
    p["z"] = p.lm_exposure_2019_z9
    p["post"] = (p.date >= "2022-12-01").astype(int)
    p["treatment"] = p.z * p.post
    p["trend"] = (p.date.dt.year - 2015) * 12 + p.date.dt.month - 1
    return p

def fixed_effect_terms(d):
    """Full-rank parameterization of industry-by-season and date fixed effects.

    Common monthly seasonality is already in unrestricted date fixed effects;
    add only 11 month contrasts for each non-reference industry.
    """
    terms = ["C(time)", "C(group)"]
    for j, g in enumerate(sorted(d.group.unique())[1:]):
        for m in range(2, 13):
            name = f"season_{j}_{m}"
            d[name] = (d.group.eq(g) & d.date.dt.month.eq(m)).astype(float)
            terms.append(name)
    return terms

def fit(data, outcome="log_v_pct", conditional=True, slope=False, weighted=False, trends=False):
    cols = [outcome, "treatment", "z"] + (["log_u_pct"] if conditional else [])
    d = data.dropna(subset=cols).copy()
    formula = outcome + " ~ treatment + " + " + ".join(fixed_effect_terms(d))
    if conditional:
        formula += " + " + ("log_u_pct:C(group)" if slope else "log_u_pct")
    if trends:
        # The common linear time trend is already absorbed by date FE.
        for j, g in enumerate(sorted(d.group.unique())[1:]):
            name = "industry_trend_" + str(j)
            d[name] = d.trend * d.group.eq(g)
            formula += " + " + name
    model = smf.wls(formula, data=d, weights=d.total_employment_2019) if weighted else smf.ols(formula, data=d)
    r = model.fit(cov_type="cluster", cov_kwds={"groups": d.group, "use_correction": True}, use_t=True)
    assert np.linalg.matrix_rank(r.model.exog) == r.model.exog.shape[1], "Aliased fixed effects"
    return d, r

def row(name, d, r, outcome, note=""):
    k = "treatment"
    lo, hi = r.conf_int().loc[k]
    return dict(specification=name, outcome=outcome, coefficient=r.params[k], cluster_se=r.bse[k],
                descriptive_p_value=r.pvalues[k], ci95_low=lo, ci95_high=hi,
                implied_percent_difference=100*np.expm1(r.params[k]),
                n=int(r.nobs), industry_clusters=d.group.nunique(),
                from_date=d.date.min().strftime("%Y-%m"), to_date=d.date.max().strftime("%Y-%m"),
                fixed_exposure_scale="one SD across nine strict-private groups (population SD)", note=note)

def wild_bootstrap(d, r):
    """Exhaustive restricted Rademacher wild-cluster bootstrap-t, CR1 SE.

    At 9 clusters the p-value is coarse; this is a sensitivity diagnostic, not
    a remedy for few-cluster leverage, nonparallel trends or exposure selection.
    This implementation is unweighted and baseline-only.
    """
    X = r.model.exog
    y = r.model.endog
    k = r.model.exog_names.index("treatment")
    X0 = np.delete(X, k, axis=1)
    b0 = np.linalg.lstsq(X0, y, rcond=None)[0]
    fit0 = X0 @ b0
    u0 = y - fit0
    groups, gi = np.unique(d.group, return_inverse=True)
    signs = np.array(list(itertools.product([-1., 1.], repeat=len(groups))))
    Y = fit0[:, None] + u0[:, None] * signs[:, gi].T
    P = np.linalg.pinv(X)
    B = P @ Y
    U = Y - X @ B
    # P[k] = kth row of (X'X)^-1 X'; cluster score expression for theta.
    score = np.vstack([(P[k, gi == g, None] * U[gi == g]).sum(axis=0) for g in range(len(groups))])
    rank = np.linalg.matrix_rank(X)
    correction = len(groups)/(len(groups)-1) * (len(y)-1)/(len(y)-rank)
    original_scores = np.array([(P[k, gi == g] * r.resid.to_numpy()[gi == g]).sum() for g in range(len(groups))])
    original_se = np.sqrt(correction * np.square(original_scores).sum())
    assert np.isclose(original_se, r.bse["treatment"], rtol=1e-9), "Bootstrap and CR1 standard-error conventions disagree"
    ses = np.sqrt(correction * np.square(score).sum(axis=0))
    tstar = B[k] / ses
    tobs = float(r.tvalues["treatment"])
    p = float((np.abs(tstar) >= abs(tobs)-1e-10).mean())
    return dict(method="restricted Rademacher wild-cluster bootstrap-t; exhaustive all sign patterns; baseline unweighted",
                clusters=len(groups), sign_patterns=len(signs), observed_t=tobs, p_value=p,
                caution="Few-cluster sensitivity only, not reliable causal inference or a cure for leverage/pretrends.")

def event_study(base):
    d = base.dropna(subset=["log_v_pct", "log_u_pct"]).copy()
    labels = ["2015-2016", "2017-2018", "2019", "2020", "2021", "2022 Jan-Nov", "2022 Dec-2023", "2024", "2025", "2026 Jan-Aug"]
    def bin_date(t):
        if t.year <= 2016: return labels[0]
        if t.year <= 2018: return labels[1]
        if t.year <= 2021: return str(t.year)
        if t < pd.Timestamp("2022-12-01"): return labels[5]
        if t.year <= 2023: return labels[6]
        if t.year <= 2025: return str(t.year)
        return labels[9]
    d["event_bin"] = d.date.map(bin_date)
    terms, names = [], {}
    for j, label in enumerate(labels):
        if label == "2022 Jan-Nov": continue
        col = "e" + str(j)
        d[col] = d.z * d.event_bin.eq(label)
        terms.append(col); names[col] = label
    f = "log_v_pct ~ log_u_pct + " + " + ".join(fixed_effect_terms(d) + terms)
    r = smf.ols(f, d).fit(cov_type="cluster", cov_kwds={"groups":d.group, "use_correction":True}, use_t=True)
    assert np.linalg.matrix_rank(r.model.exog) == r.model.exog.shape[1]
    rows = []
    for t in terms:
        lo, hi = r.conf_int().loc[t]
        rows.append(dict(period=names[t], coefficient=r.params[t], se=r.bse[t], ci95_low=lo, ci95_high=hi))
    rows.append(dict(period="2022 Jan-Nov", coefficient=0, se=0, ci95_low=0, ci95_high=0))
    tab = pd.DataFrame(rows).set_index("period").loc[labels].reset_index()
    tab.to_csv(OUT/"event_study.csv", index=False)
    # Five preperiod exposure interactions: a diagnostic, not a parallel-trends proof.
    test = r.f_test("e0=0, e1=0, e2=0, e3=0, e4=0")
    result = dict(joint_preperiod_F=float(np.asarray(test.fvalue).item()),
                  descriptive_p=float(np.asarray(test.pvalue).item()), df_num=float(test.df_num), df_denom=float(test.df_denom),
                  reference="January-November 2022", clusters=int(d.group.nunique()),
                  caution="Coarse time-bin diagnostic; small-cluster p-values. Nonrejection cannot establish parallel trends.")
    (OUT/"pretrend_diagnostic.json").write_text(json.dumps(result,indent=2))
    fig, ax = plt.subplots(figsize=(10,4.8))
    x=np.arange(len(tab)); ax.errorbar(x,tab.coefficient,yerr=[tab.coefficient-tab.ci95_low,tab.ci95_high-tab.coefficient],fmt="o",capsize=3,color="#176b79")
    ax.axhline(0,color="#555555",linewidth=1);ax.axvline(5.5,color="#b65c35",linestyle="--")
    ax.set_xticks(x,tab.period,rotation=35,ha="right");ax.set_ylabel("Log vacancy-rate difference per exposure SD")
    ax.set_title("Exposure gradient changes over time: conditional, not causal",loc="left",fontweight="bold")
    fig.text(.01,.01,"Reference: Jan-Nov 2022. Industry-specific seasonality and month fixed effects; 95% CR1 intervals, only 9 clusters.",fontsize=8)
    fig.tight_layout(rect=(0,.05,1,1));fig.savefig(OUT/"event_study.png",dpi=170);plt.close(fig)
    return result

def run():
    p=load(); base=p[p.strict_private_scope].copy()
    specs=[];d0,r0=fit(base)
    specs.append(row("baseline_strict9",d0,r0,"log_v_pct","Private-scope exposure; full 2015-2026 window; conditional association"))
    jobs=[
        ("include_leisure_scope_proxy",p,{},"Adds exposure group containing some local-government gambling/casino jobs"),
        ("exclude_pandemic_mar2020_nov2022",base[~base.date.between("2020-03-01","2022-11-01")],{},"Drops pandemic/pre-release recovery window"),
        ("end_dec2024",base[base.date<"2025-01-01"],{},"Avoids Jan2025 CPS industry classification change and shutdown"),
        ("start_jan2019",base[base.date>="2019-01-01"],{},"Shorter preperiod"),
        ("industry_specific_u_slopes",base,{"slope":True},"Allows each sector its own log unemployment slope"),
        ("fixed_2019_employment_weights",base,{"weighted":True},"WLS; fixed pre-release industry employment, not contemporaneous weights"),
        ("industry_linear_trends",base,{"trends":True},"Sensitivity to industry-specific linear trends; may absorb slow responses"),
        ("exclude_trade_reconstructed_rate",base[base.group!="trade"],{},"All remaining vacancy rates directly published by JOLTS"),
    ]
    jan=base.copy();jan["treatment"]=jan.z*(jan.date>="2023-01-01")
    jobs.append(("post_jan2023",jan,{},"Alternative first full year start"))
    for v in ["lm_exposure_2018_z9","lm_exposure_2019_direct_only_z9"]:
        alt=base.copy();alt["z"]=alt[v];alt["treatment"]=alt.z*alt.post
        jobs.append((v,alt,{},"Alternative predetermined exposure construction"))
    for name,d,opts,note in jobs:
        dd,r=fit(d,**opts);specs.append(row(name,dd,r,"log_v_pct",note))
    for g in sorted(base.group.unique()):
        dd,r=fit(base[base.group!=g]);specs.append(row("leave_out_"+g,dd,r,"log_v_pct","Original nine-group SD held fixed"))
    # Companion reduced forms avoid conditioning on potentially AI-responsive u.
    for out in ["log_u_pct","log_v_pct","log_hires_per_vacancy","log_hires_thousands","log_vacancies_thousands"]:
        dd,r=fit(base,outcome=out,conditional=False);specs.append(row("reduced_form_"+out,dd,r,out,"No contemporaneous unemployment control; still descriptive"))
    placebo=base[base.date<"2020-01-01"].copy();placebo["treatment"]=placebo.z*(placebo.date>="2019-01-01")
    dd,r=fit(placebo);specs.append(row("placebo_jan2019_pre2020",dd,r,"log_v_pct","All observations predate public ChatGPT release"))
    tab=pd.DataFrame(specs);tab.to_csv(OUT/"specification_results.csv",index=False)
    boot=wild_bootstrap(d0,r0);(OUT/"wild_cluster_bootstrap.json").write_text(json.dumps(boot,indent=2))
    pre=event_study(base)
    # Verify the full-controls FWL equivalence numerically.
    X=r0.model.exog; y=r0.model.endog; j=r0.model.exog_names.index("treatment")
    W = np.delete(X, j, axis=1)
    z = X[:, j]
    zr = z - W @ np.linalg.lstsq(W, z, rcond=None)[0]
    yr = y - W @ np.linalg.lstsq(W, y, rcond=None)[0]
    fwl=float(zr@yr/(zr@zr));assert abs(fwl-r0.params.treatment)<1e-9
    leverage=pd.DataFrame({"group":d0.group,"residualized_treatment_sq":zr*zr}).groupby("group").sum()
    leverage["identifying_variation_share"]=leverage.residualized_treatment_sq/leverage.residualized_treatment_sq.sum()
    leverage.to_csv(OUT/"exposure_leverage.csv")
    e=p.drop_duplicates("group").sort_values("lm_exposure_2019")
    fig,ax=plt.subplots(figsize=(8,5));ax.barh(e.industry,e.lm_exposure_2019,color=["#999999" if not q else "#176b79" for q in e.strict_private_scope]);ax.axvline(0,color="black",lw=.7)
    ax.set_xlabel("Language-model exposure (author score units)");ax.set_title("Fixed 2019 occupational composition",loc="left",fontweight="bold")
    fig.text(.01,.01,"Gray = leisure ownership proxy, excluded from strict-private baseline. Coverage: 88.4-98.8%; not adoption probabilities.",fontsize=8)
    fig.tight_layout(rect=(0,.05,1,1));fig.savefig(OUT/"exposure.png",dpi=170);plt.close(fig)
    meta=dict(baseline=specs[0],wild_cluster=boot,preperiod_diagnostic=pre,FWL_coefficient=fwl,
              interpretation="Retrospective conditional association, not a causal effect of AI or a measure of matching efficiency.",
              specifications_reported=len(tab),raw_or_synthetic="All estimation observations are actual official BLS source rows; no synthetic rows or imputation.")
    (OUT/"results_summary.json").write_text(json.dumps(meta,indent=2))
    print(tab[["specification","coefficient","cluster_se","descriptive_p_value","n","industry_clusters"]].to_string(index=False))
    print(json.dumps({"bootstrap":boot,"preperiod":pre},indent=2))

if __name__=="__main__":run()
