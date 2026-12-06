<!-- Author: Blaise Albis-Burdige | https://blaiseab.com | Creator of subway-access -->

> **Note from Blaise:** This case study is an example of more advanced statistical analysis using the [subway-access](https://github.com/random-walks/subway-access) library and the NYC open data ecosystem. The central question is almost comical: do accessibility initiatives actually increase equity if the elevator is never running? On a more serious note, the answer turned out to be less dramatic than the first version of this study claimed. A scoring bug (fixed in subway-access 0.6.0) made some busy stations look almost permanently broken. With uptime averaged per elevator, a handful of stations have fragile service, but most of the gap comes from stations that have no accessible route at all.

# Accessibility Change Over Time

Research pipeline that analyzes how ADA station upgrades track against neighborhood demographics across all five NYC boroughs.

**[Read the full case study (CASESTUDY.md)](CASESTUDY.md)** for formal methods, APA-formatted results, model diagnostics, and a complete reference list.

---

## TL;DR for researchers

4,717,140 New Yorkers (55.4%) reside in census tracts with no ADA-accessible subway station within 800 m. Only 157 of 493 stations (31.8%) are ADA-accessible (MTA, April 2026). Queens bears the largest absolute gap: 1,752,073 residents at a mean distance of 1,966 m from the nearest accessible station, corroborating Baghestani et al. (2024) who independently identified Queens as the most underserved borough using a gravity-index methodology.

Elevator reliability matters at a few stations. Averaged per elevator over the 10 months of availability data (May 2025--February 2026), 7 of the 157 accessible stations were below 95% uptime, led by 42 St-Port Authority Bus Terminal (74.9%). Reliability weighting lowers Manhattan's tract coverage from 77% to 76% and system-wide coverage from 38.9% to 38.3%. (The first version of this study reported 49 stations, 0.0% uptime at 59 St-Columbus Circle, and a Manhattan drop to 71%; all three came from a bug that summed outage minutes across every elevator and escalator at a station.)

Tract demographics explain little of the variation in access. OLS regressions of coverage status and log straight-line distance on disability, senior, and poverty rates (*N* = 2,317, standard errors clustered by NTA) have *R*² of .026 and .043. Higher-poverty tracts are, if anything, closer to an accessible station (*b* = −2.21 on log distance, *P* < .001); higher-senior tracts are slightly farther (*b* = 0.88, *P* = .03). An earlier regression of the gap score on these rates (*R*² = .202) was withdrawn because the gap score is built from the same rates. Global Moran's *I* shows spatial clustering of gap scores (*I* = .23, *z* = 40.87, *P* < .001), part of which is expected because coverage is defined by 800 m discs around stations.

**Key limitations.** The 800 m Euclidean catchment overstates walking coverage (no street-network routing). ACS 2023 five-year estimates are now three years stale. The DiD panel uses a partially sourced upgrade timeline: 101 of 157 stations (64.3%) have dates traced to MTA press releases, Capital Program records, and news coverage; the remaining 56 use approximate dates because Key Station Program completion records are not publicly available. A FOIL request for the full schedule and an outcome variable (ridership, property values) are needed before strong causal claims can be made. Significant Moran's *I* values mean the NTA-clustered standard errors are likely still too small; spatial HAC corrections are recommended.

---

## What this means (plain English)

Two-thirds of NYC subway stations have no elevator or ramp. If you use a wheelchair, push a stroller, or can't do stairs, those stations don't exist for you.

**4.7 million people**---more than the entire population of Los Angeles---live in census tracts with no accessible station within 800 m as the crow flies. Real walking routes are longer. Queens is the worst-off borough by far: 1.75 million residents with no accessible station nearby.

Broken elevators make this worse at a few stations. Port Authority Bus Terminal's elevators were out about a quarter of the time over ten months, and six other stations were below 95%. Across the system, though, elevator downtime is a small part of the problem compared with the stations that have no elevator at all.

The gap is not explained by neighborhood demographics in any simple way: poorer tracts are, on average, slightly closer to an accessible station, and tracts with more seniors slightly farther. Gap tracts do cluster geographically, which suggests upgrades targeted at specific corridors could close more of the gap than spreading them evenly.

## About this example

This example is part of the [subway-access](https://github.com/random-walks/subway-access) library. It demonstrates:

- **Multi-source data integration** --- MTA station catalog, elevator outage history, ACS demographics, and census tract geometries, all fetched programmatically from public APIs.
- **The `subway_access.factors` pipeline** --- composable factor evaluation (NeedScore, Coverage, GapScore, ReliabilityWeightedCoverage, etc.) over every census tract in a single pass.
- **Temporal panel construction** --- building a balanced tract × year panel dataset for difference-in-differences estimation using `subway_access.temporal`.
- **Spatial analysis** --- distance-based spatial weights, Moran's *I*, and the framework for SAR panel models via `libpysal`.
- **Auto-generated reporting** --- the pipeline produces a full markdown report with 15 figures, 6 tables, and 3 supplementary analyses.

### Project structure

```
accessibility-change-over-time/
├── main.py                        # Entry point --- run this
├── CASESTUDY.md                   # Formal case study (APA style)
├── README.md                      # You are here
├── reports/
│   ├── accessibility-change-report.md   # Auto-generated report
│   ├── figures/                         # All 15 figures (PNG)
│   └── supplementary/
│       ├── correlation-analysis.md      # Pearson/Spearman, VIF, OLS
│       ├── model-specification.md       # DiD/SAR equations, balance tests
│       └── spatial-diagnostics.md       # Moran's I, weights summary
├── artifacts/
│   ├── panel-dataset.csv          # 16,219 tract × year observations
│   └── borough-summary.csv       # Borough-level summary stats
├── casestudy/
│   ├── sections/                  # Case study source sections (00--07)
│   └── combine.sh                # Assembles CASESTUDY.md from sections
└── cache/                         # Cached API responses (gitignored)
```

## Reproducing the analysis

**Prerequisites:** Python 3.12+, [uv](https://docs.astral.sh/uv/)

```bash
# Install dependencies
uv sync

# Run the full pipeline (fetches live data from MTA + Census APIs)
uv run python main.py

# Subset to specific boroughs
uv run python main.py --boroughs Manhattan,Brooklyn

# Reuse cached data (skip API calls)
uv run python main.py --skip-download

# Generate CSVs only, skip figures and report
uv run python main.py --no-publish-report
```

Running `uv run python main.py` regenerates all figures, tables, artifacts, and the auto-generated report from live API data. Cached responses in `cache/` can be reused with `--skip-download` for faster iteration.

### Output artifacts

| Path | Description |
| :--- | :--- |
| `reports/accessibility-change-report.md` | Auto-generated report (15 figures, 6 tables) |
| `reports/supplementary/*.md` | Correlation, model spec, and spatial diagnostics |
| `artifacts/panel-dataset.csv` | Geographic panel dataset (2,317 tracts × 7 periods) |
| `artifacts/borough-summary.csv` | Borough-level summary statistics |
| `reports/figures/figure-{1..15}-*.png` | All figures |

### Rebuilding the case study

The formal case study is assembled from modular sections:

```bash
bash casestudy/combine.sh   # Combines sections/00-07 into CASESTUDY.md
```

`CASESTUDY.md` has since been edited directly (Appendix D, the engine audit, exists only there), so running `combine.sh` as-is drops content. Merge the sections first.

## Further reading

- **[Full case study](CASESTUDY.md)** --- formal APA-style write-up with abstract, literature review, methods, results, discussion, and references.
- **[Auto-generated report](reports/accessibility-change-report.md)** --- all tables and figures with brief interpretation.
- **[Correlation analysis](reports/supplementary/correlation-analysis.md)** --- Pearson/Spearman matrices, VIF, OLS regressions of coverage and distance on demographics.
- **[Model specification](reports/supplementary/model-specification.md)** --- DiD and SAR panel equations, identifying assumptions, balance tests.
- **[Spatial diagnostics](reports/supplementary/spatial-diagnostics.md)** --- Moran's *I*, spatial weights, clustering interpretation.
