# Accessibility Change Over Time

*Report generated: December 6, 2026*

| | |
| :--- | :--- |
| **Boroughs** | Manhattan, Brooklyn, Queens, Bronx, Staten Island |
| **Stations & ADA status** | MTA Open Data, fetched April 5, 2026 |
| **Outage observation window** | May 2025 – February 2026 (10 months of data) |
| **Demographics** | ACS 5-year estimates, 2023 vintage (survey period 2019–2023) |
| **Census tract boundaries** | 2020 vintage (nyc-geo-toolkit) |
| **Tracts analyzed** | 2,317 |
| **Panel periods** | 7 (2017–2023) |

---

## What this means for New Yorkers

- **4,717,140 New Yorkers** (55% of the city) live in tracts with no ADA-accessible subway station within 800 m (straight-line).
- Only **157 of 493 stations** (32%) are wheelchair-accessible. If you use a wheelchair, cane, stroller, or have trouble with stairs, two-thirds of stations are off-limits.
- **Queens** has the largest gap: 1,752,073 residents without accessible station coverage.
- Even among accessible stations, **7 have elevators down more than 5% of the time**. 42 St-Port Authority Bus Terminal had just 75% uptime (May 2025 – February 2026).

## Table 1. System-wide snapshot

| Metric | Value |
| :--- | ---: |
| Subway stations | 493 |
| ADA-accessible stations | 157 (32%) |
| Census tracts analyzed | 2,317 |
| Tracts with accessible coverage | 901 (39%) |
| Tracts in accessibility gap | 1,416 (61%) |
| Population in gap tracts | 4,717,140 |
| Total study population | 8,507,596 |

## Table 2. Borough comparison

![Figure 1](./figures/figure-1-coverage-by-borough.png)

| Borough | Stations | ADA | Tracts | Covered | Gap pop | Avg dist |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Manhattan | 151 | 61 | 309 | 238 (77%) | 361,154 | 584 m |
| Brooklyn | 169 | 43 | 800 | 326 (41%) | 1,467,660 | 1,007 m |
| Queens | 82 | 26 | 723 | 159 (22%) | 1,752,073 | 1,966 m |
| Bronx | 70 | 21 | 360 | 167 (46%) | 690,126 | 980 m |
| Staten Island | 21 | 6 | 125 | 11 (9%) | 446,127 | 2,983 m |

![Figure 2](./figures/figure-2-gap-population.png)

## Geographic distribution

![Figure 4](./figures/figure-4-choropleth-gap-score.png)

The gap score map (Figure 4) shows where high-need tracts lack accessible stations. Darker red areas have both high demographic need and no accessible station within 800 m (straight-line).

![Figure 5](./figures/figure-5-choropleth-coverage-status.png)

The binary coverage map (Figure 5) shows the stark geographic divide: blue tracts have at least one accessible station within 800 m (straight-line), red tracts do not.

## Reliability analysis

Nominal coverage counts any ADA station within the catchment. Reliability-weighted coverage discounts by uptime: a station with 50% elevator uptime provides 0.50 effective coverage.

![Figure 3](./figures/figure-3-reliability-nominal-vs-effective.png)

### Table 3. Most fragile accessible stations

| Station | Borough | Uptime | Outage (min) |
| :--- | :--- | ---: | ---: |
| 42 St-Port Authority Bus Terminal | Manhattan | 74.9% | 438,763 |
| Church Av | Brooklyn | 86.9% | 45,111 |
| Cortlandt St | Manhattan | 92.3% | 200,948 |
| 3 Av-149 St | Bronx | 92.9% | 61,830 |
| World Trade Center | Manhattan | 93.4% | 58,052 |
| Court Sq | Queens | 94.4% | 74,067 |
| Times Sq-42 St | Manhattan | 94.8% | 68,689 |

*7 accessible stations system-wide had <95% uptime during the May 2025 – February 2026 observation window.*

## Temporal panel

![Figure 6](./figures/figure-6-coverage-progression.png)

### Table 4. Coverage progression

| Year | Covered tracts | Rate | Covered pop |
| :--- | ---: | ---: | ---: |
| 2017 | 402 | 17.4% | 1,667,570 |
| 2018 | 430 | 18.6% | 1,751,294 |
| 2019 | 484 | 20.9% | 1,976,433 |
| 2020 | 614 | 26.5% | 2,549,087 |
| 2021 | 674 | 29.1% | 2,797,941 |
| 2022 | 725 | 31.3% | 3,048,894 |
| 2023 | 831 | 35.9% | 3,519,151 |

## Treatment vs control

Treatment: tracts that gained an accessible station during the panel window (831 tracts). Control: tracts with no accessible station coverage in any period (1,486 tracts).

![Figure 7](./figures/figure-7-treatment-vs-control-balance.png)

### Table 5. Balance check

| Variable | Treatment | Control | Diff | Cohen's d | p-value | |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Disability rate | 0.0491 | 0.0390 | +0.0102 | 0.286 | < 0.001 | *** |
| Senior rate | 0.1503 | 0.1622 | -0.0119 | -0.143 | < 0.001 | *** |
| Poverty rate | 0.0743 | 0.0563 | +0.0181 | 0.284 | < 0.001 | *** |
| Need score | 0.0912 | 0.0858 | +0.0054 | 0.131 | 0.003 | ** |
| Population | 3,519,151 | 4,988,445 | | | | |

*Welch's t-test (unequal variance). Cohen's d: |d| < 0.2 negligible, 0.2–0.5 small, 0.5–0.8 medium, > 0.8 large.*

**Key finding:** Treatment tracts have modestly higher need scores than control tracts, suggesting ADA upgrades are reaching higher-need neighborhoods -- the right direction for equity. However, the imbalance also means a naive comparison would overstate the accessibility benefit; the DiD specification with fixed effects is essential for causal identification.

## Diagnostic checks

![Figure 8](./figures/figure-8-need-score-distribution.png)

The need score distribution (Figure 8) is right-skewed, which is expected: most tracts have moderate need, while a tail of high-need tracts drives the accessibility gap. The median is below the mean, confirming the skew.

![Figure 9](./figures/figure-9-distance-decay.png)

The distance decay curve (Figure 9) illustrates the binary catchment rule: coverage is total within 800 m and zero beyond it by construction, so the figure shows the definition rather than validating it. Street-network walking distances are longer than straight-line distances.

![Figure 10](./figures/figure-10-gap-vs-distance-scatter.png)

The gap-distance scatter (Figure 10) shows that gap scores increase with distance from the nearest accessible station, as expected. Larger dots (higher population) appear across all distance ranges, meaning high-population tracts are affected at every distance -- not just at the periphery.

### Table 6. Summary diagnostics

| Statistic | Need score | Distance (m) | Gap score |
| :--- | ---: | ---: | ---: |
| N | 2,317 | 2,317 | 1,346 |
| Mean | 0.0878 | 1353 | 0.0900 |
| Median | 0.0849 | 995 | 0.0853 |
| Std dev | 0.0411 | 1255 | 0.0367 |
| Skewness | 0.73 | 2.31 | 1.34 |
| Kurtosis (excess) | 2.41 | 6.12 | 4.24 |
| Jarque-Bera | 769.9 (p < 0.001) | 5672.3 (p < 0.001) | 1408.2 (p < 0.001) |
| Min | 0.0000 | 20 | 0.0001 |
| Max | 0.3336 | 8499 | 0.3336 |

**Spatial weights:** 2,317 units, 2,315 with neighbors (2 km threshold), mean 47.9 neighbors per unit.

## Correlation and equity analysis

![Figure 11](./figures/figure-11-correlation-heatmap.png)

The correlation heatmap (Figure 11) reveals the structure of association among demographic and accessibility variables. See the [full correlation analysis](./supplementary/correlation-analysis.md) for Pearson and Spearman matrices with p-values, VIF diagnostics, and OLS regression results.

![Figure 12](./figures/figure-12-gap-vs-poverty-scatter.png)

![Figure 13](./figures/figure-13-gap-vs-disability-scatter.png)

**Equity regressions** (NTA-clustered SEs). No accessible station within 800 m (0/1, linear probability): R² = 0.026; poverty_rate b = -0.476 (p 0.103), disability_rate b = -1.411 (p 0.008), senior_rate b = 0.408 (p 0.040). log(straight-line distance to nearest accessible station, m): R² = 0.043; poverty_rate b = -2.207 (p < 0.001), disability_rate b = -0.368 (p 0.699), senior_rate b = 0.881 (p 0.027). Demographics explain little of the variation in access. See [correlation analysis](./supplementary/correlation-analysis.md) for full tables.

### Spatial autocorrelation summary

| Variable | Moran's I | z-score | p-value | |
| :--- | ---: | ---: | ---: | :--- |
| Gap Score | 0.2271 | 40.87 | 0.001 | ** |
| Need Score | 0.1991 | 33.91 | 0.001 | ** |
| Disability Rate | 0.2757 | 48.92 | 0.001 | ** |

See [spatial diagnostics](./supplementary/spatial-diagnostics.md) for full spatial weights summary and interpretation.

### Geographic comparison

![Figure 14](./figures/figure-14-gap-vs-poverty-map.png)

![Figure 15](./figures/figure-15-gap-vs-disability-map.png)

## Model specification

The panel dataset supports difference-in-differences (DiD) estimation:

```
Y_it = alpha + beta * Treatment_it + gamma * X_it + delta_i + tau_t + epsilon_it
```

| Symbol | Description |
| :--- | :--- |
| Y_it | Outcome: population change, demographic composition, or housing cost |
| Treatment_it | 1 if tract *i* has an accessible station by period *t* |
| X_it | Time-varying covariates: disability rate, senior rate, poverty rate |
| delta_i | Tract fixed effects (absorb time-invariant tract characteristics) |
| tau_t | Period fixed effects (absorb city-wide trends) |
| beta | **Causal estimate:** effect of gaining an accessible station |

For spatial dependence, extend to SAR panel:

```
Y_it = rho * W * Y_it + beta * X_it + delta_i + tau_t + epsilon_it
```

Where *W* is the row-standardized distance-based spatial weights matrix (2,317 units, mean 47.9 neighbors).

## Policy implications

1. **Scale of the problem.** 4,717,140 New Yorkers live in tracts with no accessible station within 800 m (straight-line). This is not a marginal issue -- it affects more people than the entire population of most US cities.

2. **Borough inequity.** Queens alone accounts for 1,752,073 residents in gap tracts. The outer boroughs bear a disproportionate burden of inaccessibility.

3. **Reliability matters at a few stations.** 7 accessible stations had fragile elevator service (<95% equipment-averaged uptime). Across most of the system, reliability weighting moves tract coverage by about a percentage point or less; the coverage gap comes mainly from stations that have no accessible route at all. This analysis does not estimate the effect of maintenance or capital funding.

4. **Treatment targeting is directionally correct.** Tracts that have gained accessible stations have modestly higher disability and poverty rates than those that have not, suggesting the MTA's Capital Program is reaching higher-need areas. However, the gap remains enormous and the pace must accelerate.

## Supplementary analyses

- [Correlation analysis](./supplementary/correlation-analysis.md) — full Pearson and Spearman matrices, VIF, equity OLS regression
- [Model specification](./supplementary/model-specification.md) — DiD assumptions, balance tests with p-values, enhanced diagnostics
- [Spatial diagnostics](./supplementary/spatial-diagnostics.md) — Moran's I, spatial weights summary, clustering interpretation

## Methodology

**Data sources:**
- MTA Subway Station Catalog (Open Data NY, Socrata API)
- MTA Elevator & Escalator Availability History (May 2025 – February 2026)
- American Community Survey 5-year estimates, 2023 vintage (survey period 2019–2023)
- NYC census tract boundaries (nyc-geo-toolkit, 2020 vintage)

**Accessibility model:**
- Catchment: 800 m straight-line (Euclidean) radius, derived from a 10-minute walk at 80 m/min; no street-network routing
- A tract is "covered" if its centroid falls within any accessible station's catchment
- Need score = mean(disability_rate, senior_rate, poverty_rate)
- Gap score = need_score for uncovered tracts, 0 for covered tracts

**Limitations:**
- Straight-line distance overstates coverage relative to actual walking routes
- Panel uses current ACS estimates repeated across vintage years (production would use actual multi-year ACS)
- Upgrade timeline is 64% sourced from public records; a FOIL request for Key Station Program dates would complete the remaining 36%
- First-and-last-mile barriers (stairs, curb cuts, sidewalk condition) are not captured

**Reproducibility:** `python main.py` regenerates all figures, tables, and this report from live API data.
