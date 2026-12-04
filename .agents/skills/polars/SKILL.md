---
name: polars
description: "Use Polars expressions and lazy queries for local tabular cleanup, joins, reshaping, grouped aggregation, and pandas migration."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/polars/SKILL.md"
  source-blob: "b72f1b0e334d889023f5524b99379ebe0f9821f1"
  adaptation: "belajar local workflow"
---

# Polars

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Inspect the schema, null conventions and file size. For CSV set schema overrides where inference can lose identifiers or dates. For Parquet, inspect the available columns before collecting data.
2. Use `scan_csv` or `scan_parquet` for local files. Project required columns and push selective filters before joins and expensive expressions. Use `collect_schema()` and `explain()` to understand execution without collecting full results.
3. Use expressions such as `pl.col("value").mean().over("group")` for per-row group statistics, and `group_by("group").agg(pl.len(), pl.col("value").mean())` to reduce rows. Name outputs explicitly when combining expressions.
4. Confirm join key types and intended cardinality. Count duplicate and unmatched keys, and compare input and output row counts. Specify row order explicitly when ordering matters.
5. Keep nulls and floating-point NaN distinct. Test empty groups, duplicate values, null keys, and an input with the identifier `001`. Compare a small lazy result with a hand-worked example before scaling.
6. Materialize only the required result and write to a project-approved path. For a pandas migration compare both values and types, including categorical ordering, dates and missing values.

## References

- [Official documentation](https://docs.pola.rs/user-guide/)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/polars/SKILL.md)
