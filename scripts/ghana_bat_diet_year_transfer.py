#!/usr/bin/env python3
"""Exploratory year-transfer of two published Ghana bat diet margins.

Source: Amponsah-Mensah et al. (2019), Ecology and Evolution 9:5683–5693,
doi:10.1002/ece3.5150, Table 3, https://pmc.ncbi.nlm.nih.gov/articles/PMC6540702/
Data transcribed from the public article, not the original Dryad workbook.
Blank entries within sampled months are treated as no recorded occurrence (0);
the three unsampled months are excluded, never imputed. These are separately
reported occurrence percentages, not compositional shares or intake.
No new biological source is downloaded by this script.
"""
import json
from statistics import mean

MONTHS = {2014: (1,2,3,4,5,6,7,8,11,12),
          2015: (2,3,4,5,6,7,8,9,10,11,12)}
TABLE3 = {
    "ficus": {2014: (31,2.7,26,32,8.3,4,29,24,45,51),
              2015: (6,64,75,6.3,18,52,35,12,39,47,22)},
    "flowers": {2014: (41,79,0,0,0,0,5.8,33,4.3,26),
                2015: (0,0,0,0,0,0,0,0,0,13,62)},
}

def dry(month):
    # Approximate calendar boundary described in the original paper.
    # April is transitional; this is a descriptive comparator, not rainfall.
    return month >= 11 or month <= 4

def replay():
    common = sorted(set(MONTHS[2014]) & set(MONTHS[2015]))
    if common != [2,3,4,5,6,7,8,11,12]:
        raise ValueError("Unexpected paired calendar support")
    folds = []
    for channel, by_year in TABLE3.items():
        for year, values in by_year.items():
            if len(values) != len(MONTHS[year]) or not all(0 <= x <= 100 for x in values):
                raise ValueError("Unexpected source margins")
        for train, test in ((2014,2015),(2015,2014)):
            training = dict(zip(MONTHS[train], by_year[train]))
            testing = dict(zip(MONTHS[test], by_year[test]))
            records = []
            for m in common:
                records.append(dict(month=m, observed=testing[m],
                                    annual=mean(training.values()),
                                    same_month=training[m],
                                    season=mean(v for k,v in training.items() if dry(k) == dry(m))))
            mae = {k: mean(abs(p["observed"]-p[k]) for p in records)
                   for k in ("annual","same_month","season")}
            folds.append(dict(channel=channel, train=train, test=test,
                              n=len(records), mae_pp=mae, records=records))
    aggregate = {c: {k: mean(f["mae_pp"][k] for f in folds if f["channel"]==c)
                     for k in ("annual","same_month","season")}
                 for c in TABLE3}
    return dict(status="EXPLORATORY_PUBLISHED_TABLE_ONLY", common_months=common,
                source_doi="10.1002/ece3.5150", source_table=3,
                dryad_doi="10.5061/dryad.8sk41pc", original_workbook_opened=False,
                folds=folds, aggregate_mae_pp=aggregate,
                claim_limits=["one species, one colony, two years",
                              "no sample-size weighting or independent replication",
                              "separate marginal frequencies, not biomass or energy",
                              "post-hoc selection of two focal channels",
                              "no measured fruit/flower resource predictor or bat SDM"])

if __name__ == "__main__":
    print(json.dumps(replay(), indent=2, sort_keys=True))
