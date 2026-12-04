---
name: seaborn
description: "Create Seaborn distribution, categorical, relationship and faceted plots with deliberate aggregation and uncertainty."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/seaborn/SKILL.md"
  source-blob: "89aafe0b2b051e017f7340b76c57e37b1d39de0a"
  adaptation: "belajar local workflow"
---

# Seaborn

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Use a local long-form data frame with one observation per row and meaningful column names. Build a small synthetic frame for examples.
2. Use `histplot` or `ecdfplot` for distributions, `scatterplot` for relationships, and a faceted figure when groups need their own panels. For bounded or discrete data consider whether smoothing would imply impossible values.
3. Set `hue_order`, category order and bin boundaries when comparing data across plots. Use palettes that also work with distinct marker or line styles.
4. For `lineplot` or `barplot`, specify the estimator and interval explicitly. Describe the interval in the caption. When showing repeated-unit trajectories use `units="unit_id", estimator=None` in `lineplot` and consider a separate summary based on the actual independent units.
5. Use `ax=` for axes-level functions and the returned figure or grid for figure-level functions. Examine exported plots at the intended size. Report missing-data treatment and show sample sizes where they affect interpretation.

## References

- [Official documentation](https://seaborn.pydata.org/tutorial.html)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/seaborn/SKILL.md)
