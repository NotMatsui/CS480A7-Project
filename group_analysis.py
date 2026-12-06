"""
Purpose of this script is to conduct a Mann-Whitney U-test on The weekdays group (M-F) and the weekend group (Sat, Sun) to see
if the delays are different

"""
import pandas as pd
import numpy as np
from scipy.stats import mannwhitneyu
import json

df = pd.read_json("analysis_ready_csv/analysis_ready.csv", lines=True)
df["created_at"] = pd.to_datetime(df["created_at"], utc=True)
df["weekends"] = df["created_at"].dt.dayofweek >= 5

# This function will calculate the median for a measure for 1 PR
def per_pr_median(measure):
    if isinstance(measure, list):
        vals = [x for x in measure if x is not None and x > 0]
        return np.median(vals) if vals else np.nan
    return measure

for col in ["commit_delay", "feedback_delay_comments", "feedback_delay_reviews"]:
    df[f"{col}_pr_median"] = df[col].apply(per_pr_median).astype(float)

MEASURES = ["TTFR", "commit_delay_pr_median", "feedback_delay_comments_pr_median", "feedback_delay_reviews_pr_median"]
pvals = []

res = {}
res["null hypothesis"] = "The distributions of per-PR delays are the same for pull requests opened on weekends and on weekdays"

for m in MEASURES:
    # drop empty, nan, none, etc
    weekdays = df.loc[~df["weekends"], m].dropna()
    weekends = df.loc[df["weekends"], m].dropna()

    u, p = mannwhitneyu(weekends, weekdays, alternative="two-sided")
    cliffs_delta = 2 * u / (len(weekends) * len(weekdays)) - 1
    pvals.append(p)

    res[m] = {}
    res[m]["N weekdays"] = len(weekdays)
    res[m]["N weekends"] = len(weekends)
    res[m]["median_weekdays"] = f"{weekdays.median()/3600:.1f}h"
    res[m]["median_weekends"] = f"{weekends.median()/3600:.1f}h"
    res[m]["U"] = f"{u:.0f}"
    res[m]["p"] = f"{p:.2e}"
    res[m]["Cliff's delta"] = f"{cliffs_delta:.3f}"

with open("mannwhitneyresults.json", "w", encoding="utf-8") as resfile:
    json.dump(res, resfile, indent=4)
