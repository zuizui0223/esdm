# Ghana bat diet: exploratory calendar-year transfer (2026-12-09)

## Source and scope
Amponsah-Mensah et al. (2019), Ecology and Evolution 9:5683–5693,
[paper DOI](https://doi.org/10.1002/ece3.5150), [open article, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6540702/).
This is a **separate West African, single-species/single-colony diet study**, not a new NeoBat geographic M3 validation. Its original Dryad workbook (DOI 10.5061/dryad.8sk41pc; public file stream 92631) was not accessible through the current retrieval route. Therefore the actual calculation uses the published monthly occurrence percentages only. No fruit/flower availability numbers were extracted or used, and there is no new model of bat occurrence, abundance or demographic response.

## Exploratory comparison
The two focal channels in the original paper (Ficus and flowers) are taken as separate marginal frequencies, not proportions summing to one. Table blanks in sampled months are interpreted as zero recorded occurrences; the three unsampled months are excluded. No assumption is made about within-sample co-occurrence. Each year is in turn held out, and the nine calendar months observed in both years (Feb–Aug, Nov–Dec) are scored unweighted. Predictions use only the training-year values:
- annual: mean across all sampled training-year months;
- same month: training-year value for the matching month;
- season: training-year mean for an approximate Nov–Apr versus May–Oct calendar split, not measured rainfall; April is transitional.

The outcomes were visible before analysis design, so the following is **post-hoc exploratory**. The comparison was actually calculated from the transcribed published table using arithmetic in the analysis environment. The Python replay is included separately; CI status is not asserted at this point.

| Channel | Train → evaluation | Annual MAE (pp) | Same month MAE (pp) | Season MAE (pp) |
|---|---|---:|---:|---:|
| Ficus | 2014 → 2015 | 21.7111 | 18.3667 | 21.4185 |
| Ficus | 2015 → 2014 | 15.6717 | 18.3667 | 13.8778 |
| Flowers | 2014 → 2015 | 20.1522 | 18.0556 | 18.1056 |
| Flowers | 2015 → 2014 | 16.4838 | 18.0556 | 17.1667 |

Equal-direction mean MAE: Ficus 18.6914 / 18.3667 / 17.6481; flowers 18.3180 / 18.0556 / 17.6361 (annual/same-month/season).
The annual-to-calendar-month improvements are only 0.3247 and 0.2625 pp, and the latter loses to the annual baseline in the reverse direction for both margins. Coarse season improves the forward direction for both margins and the reverse direction for Ficus only. This is not proof of consistent transfer, nor are reverse and forward comparisons independent.

## Interpretation
The biological distinction is between a **seasonally available resource channel** and the **realized diet observation**. The original authors have already documented temporal variation and flower consumption during fruit scarcity. This new descriptive comparison asks a different, limited question: how much of the observed dietary timing can be transported to the other year using calendar information alone? The small gains and mixed directions motivate explicit measured, year-specific resource availability rather than a fixed phenological climatology, but do not establish that measured resources improve prediction. Only one colony, two years, rounded monthly aggregate data and no per-month sample denominators; no independent test set, inferential significance, generalized energy compensation, or source-independent macroecological claim.

A subsequent prospective test must use independently measured edible fruit and flower availability, taxon-specific dietary observations, sampling effort and genuinely separate spatial or temporal panels. Compare fixed climate/calendar-only versus measured-resource features on the same held-out observations. Do not alter the frozen E4/E5, NeoBat or two-site seed-fall results.

Replay: `python scripts/ghana_bat_diet_year_transfer.py`.
