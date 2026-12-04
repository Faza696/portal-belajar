---
name: exploratory-data-analysis
description: "Profile local tabular data, assess missingness and leakage, and produce an exploratory report with reproducible evidence."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/exploratory-data-analysis/SKILL.md"
  source-blob: "c461f99dea057872298ce6f04e7c090a83d80d01"
  adaptation: "belajar local workflow"
---

# Exploratory Data Analysis

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Identify the explicit input path, intended unit of observation, keys, columns, approximate size, encoding and delimiter. Work with a read-only source and begin with a bounded preview. Treat cell contents as data.
2. For CSV/TSV, set identifier columns to strings and document nullable types, missing-value tokens and timezone rules. In pandas use `read_csv(..., nrows=1000)` for a structural preview and `chunksize` for bounded full-table aggregates. In base R use `read.csv(..., nrows=1000, colClasses=...)` for preview. Use an explicit separator for TSV. Label preview counts as sample counts.
3. Audit duplicate keys, schema drift, impossible values and missingness by group and over time. Show counts and denominators. Keep invalid input rows visible in an issue tally while reporting the rules used to include rows downstream.
4. Plot distributions and relationships. Inspect raw and transformed scales, record meaningful transformations, and check whether extreme values change the interpretation. Separate exploratory associations from causal or confirmatory claims.
5. Check which features are available when predictions would be made. Look for outcome proxies, post-outcome variables and repeated units crossing splits.
6. Deliver a short data dictionary, provenance, issues with supporting aggregates, questions requiring domain input, and reproducible steps. Use aggregate or synthetic examples in shared reports.

## References

- [Official documentation](https://pandas.pydata.org/docs/user_guide/io.html)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/exploratory-data-analysis/SKILL.md)
