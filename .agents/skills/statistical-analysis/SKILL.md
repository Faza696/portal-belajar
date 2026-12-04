---
name: statistical-analysis
description: "Choose and report statistical tests, effect sizes, uncertainty intervals, and sample size calculations for educational and research datasets."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/statistical-analysis/SKILL.md"
  source-blob: "4ea7453a12e63f0dbc31d7a47ed41fe3ff4c4c1a"
  adaptation: "belajar local workflow"
---

# Statistical Analysis

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Write the research question, target quantity, analysis unit, grouping, pairing, treatment assignment, and primary comparison before inspecting results.
2. Check sample counts, exclusions, missingness and measurement units. Use the design to decide whether rows are independent, paired, clustered, or ordered.
3. Use a Welch t test for an independent two-group mean contrast when appropriate. Use a paired t test on within-pair differences for matched units. For categorical counts check expected counts before choosing a chi-square or exact test. For more than two groups define the contrast family and multiplicity adjustment before interpreting pairwise results.
4. Plot the observations and inspect model residuals, variance patterns, influential points, and repeated measures. Use diagnostics together with the study design. Document any prespecified robust or sensitivity analyses.
5. Report the contrast and units, estimate, confidence interval, test statistic, degrees of freedom if available, sample sizes, exact p-value, adjustment, and limitations. Use power calculations to plan a future design or sensitivity analysis based on a scientifically meaningful effect.

For independent numeric groups in R, use `t.test(x, y, var.equal = FALSE)` for Welch's test. For paired data align observations by identifier first, then use `t.test(x, y, paired = TRUE)`. In Python use `scipy.stats.ttest_ind(x, y, equal_var=False)` or `scipy.stats.ttest_rel(x, y)` as appropriate. Define missing-value handling in advance. Verify course calculations with the project Python verification scripts and retain the intermediate steps in the explanation.

## References

- [Official documentation](https://www.itl.nist.gov/div898/handbook/eda/eda.htm)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/statistical-analysis/SKILL.md)
