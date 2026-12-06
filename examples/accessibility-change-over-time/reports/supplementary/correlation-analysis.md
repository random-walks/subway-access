# Correlation Analysis

*Auto-generated: December 6, 2026*

This supplementary report provides full correlation matrices, multicollinearity diagnostics, and OLS regressions of coverage status and distance on demographic predictors.

## Pearson correlation matrix

| | Disability | Senior | Poverty | Need score | Gap score | Distance (m) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Disability** | 1.000 | 0.180*** | 0.702*** | 0.763*** | 0.223*** | -0.112*** |
| **Senior** | 0.180*** | 1.000 | -0.114*** | 0.678*** | 0.402*** | 0.130*** |
| **Poverty** | 0.702*** | -0.114*** | 1.000 | 0.629*** | 0.154*** | -0.215*** |
| **Need score** | 0.763*** | 0.678*** | 0.629*** | 1.000 | 0.417*** | -0.052* |
| **Gap score** | 0.223*** | 0.402*** | 0.154*** | 0.417*** | 1.000 | 0.424*** |
| **Distance (m)** | -0.112*** | 0.130*** | -0.215*** | -0.052* | 0.424*** | 1.000 |

*Significance: \* p < 0.05, \*\* p < 0.01, \*\*\* p < 0.001*

![Figure 11](../figures/figure-11-correlation-heatmap.png)

## Spearman rank correlation matrix

| | Disability | Senior | Poverty | Need score | Gap score | Distance (m) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Disability** | 1.000 | 0.219*** | 0.693*** | 0.727*** | 0.187*** | -0.151*** |
| **Senior** | 0.219*** | 1.000 | -0.095*** | 0.653*** | 0.365*** | 0.126*** |
| **Poverty** | 0.693*** | -0.095*** | 1.000 | 0.563*** | 0.099*** | -0.255*** |
| **Need score** | 0.727*** | 0.653*** | 0.563*** | 1.000 | 0.365*** | -0.064** |
| **Gap score** | 0.187*** | 0.365*** | 0.099*** | 0.365*** | 1.000 | 0.686*** |
| **Distance (m)** | -0.151*** | 0.126*** | -0.255*** | -0.064** | 0.686*** | 1.000 |

Spearman correlations are robust to non-linear monotonic relationships and outliers. Agreement with Pearson results indicates linear association is a reasonable approximation.

## Variance inflation factors (VIF)

| Variable | VIF |
| :--- | ---: |
| disability_rate | 2.28 |
| senior_rate | 1.17 |
| poverty_rate | 2.24 |

All VIF values are below 5 (max = 2.28), indicating no problematic multicollinearity among the demographic predictors.

## Bivariate scatter plots

![Figure 12](../figures/figure-12-gap-vs-poverty-scatter.png)

![Figure 13](../figures/figure-13-gap-vs-disability-scatter.png)

## OLS regressions: access outcomes on demographic predictors

Model: `outcome = b0 + b1*poverty_rate + b2*disability_rate + b3*senior_rate`, standard errors clustered by NTA (259 clusters).

The outcomes are coverage status and distance, which do not contain the predictors. Earlier versions regressed the gap score on these rates; because the gap score is the mean of the same three rates for uncovered tracts, that model was partly circular and has been removed.

### Outcome: No accessible station within 800 m (0/1, linear probability)

N = 2,317, R² = 0.0260, Adj. R² = 0.0247, F = 8.14 (p < 0.001)

| Variable | Coefficient | SE | z | p-value | |
| :--- | ---: | ---: | ---: | ---: | :--- |
| const | 0.6368 | 0.0392 | 16.24 | < 0.001 | *** |
| poverty_rate | -0.4757 | 0.2913 | -1.63 | 0.103 |  |
| disability_rate | -1.4109 | 0.5277 | -2.67 | 0.008 | ** |
| senior_rate | 0.4075 | 0.1988 | 2.05 | 0.040 | * |

### Outcome: log(straight-line distance to nearest accessible station, m)

N = 2,317, R² = 0.0432, Adj. R² = 0.0420, F = 11.56 (p < 0.001)

| Variable | Coefficient | SE | z | p-value | |
| :--- | ---: | ---: | ---: | ---: | :--- |
| const | 6.8913 | 0.0722 | 95.44 | < 0.001 | *** |
| poverty_rate | -2.2072 | 0.5323 | -4.15 | < 0.001 | *** |
| disability_rate | -0.3676 | 0.9498 | -0.39 | 0.699 |  |
| senior_rate | 0.8805 | 0.3989 | 2.21 | 0.027 | * |

Clustering by NTA allows for correlation between tracts in the same neighbourhood but not across NTA borders, so the standard errors may still be too small given the spatial autocorrelation reported in the spatial diagnostics.
