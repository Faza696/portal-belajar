---
name: statsmodels
description: "Fit and diagnose OLS, generalized linear, discrete outcome, or forecasting models in Python with statsmodels."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/statsmodels/SKILL.md"
  source-blob: "0af65089389b2602e857d503c7874154c6c9de4c"
  adaptation: "belajar local workflow"
---

# Statsmodels

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Decide whether the goal is to estimate a relationship or predict future observations, then define the outcome scale and dependence structure. Specify meaningful reference levels, interactions, offsets and units in advance.
2. Use OLS for an approximately linear conditional mean with continuous outcomes. Use a Binomial GLM for probabilities or a Poisson GLM for counts with an exposure offset when justified. Check dispersion before choosing an alternative count model.
3. Build the analysis frame explicitly and use `missing="raise"` while developing a model to catch accidental omissions. Record any filtering and its row count.
4. For `import statsmodels.formula.api as smf`, fit a local model with `smf.ols("outcome ~ predictor + C(group)", data=analysis, missing="raise").fit()`. Inspect residuals versus fitted values, leverage, influence and the design matrix. Choose a covariance estimator appropriate to the sampling design, such as HC3 for independent heteroskedastic errors or cluster-robust covariance for groups with adequate independent units.
5. For ARIMA/SARIMAX use a time-ordered holdout and compare to a naïve baseline. Distinguish in-sample fit, predictive intervals and parameter uncertainty.
6. Report the formula, response units and link, sample size, covariance assumptions, diagnostics and uncertainty intervals. Back-transform coefficients only when interpretation calls for it.

## References

- [Official documentation](https://www.statsmodels.org/stable/user-guide.html)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/statsmodels/SKILL.md)
