---
name: scikit-learn
description: "Build local scikit-learn preprocessing pipelines, baseline models, validation splits and interpretable evaluation for tabular ML."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/scikit-learn/SKILL.md"
  source-blob: "9e26cff8bd282c523b645719c817c1415e0ddb3f"
  adaptation: "belajar local workflow"
---

# Scikit-learn

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Define the prediction target, the independent observation unit, information available at prediction time, and the practical metric. Set a simple baseline before choosing a complex estimator.
2. Split before fitting data-dependent transforms. Use stratification for independent classification rows when each class has enough examples. Use groups for repeated units and chronological splits for forecasting.
3. Put imputation, encoding and scaling in a `ColumnTransformer` and put it with the estimator in a `Pipeline`. Use `OneHotEncoder(handle_unknown="ignore")` when unseen categories are expected. Fit transformations inside each validation fold.
4. Tune using training folds only. Keep the final holdout sealed until the pipeline and decision threshold are fixed. Report cross-validation dispersion and compare final performance with the baseline.
5. Choose metrics that match the consequence of errors. For imbalance report class counts and appropriate class-sensitive metrics, and state the operating threshold. Evaluate probability calibration before using scores as probabilities.
6. Record split strategy, seeds, preprocessing and versions. Use authorized local or synthetic data. Keep saved models local and only load serialized models from trusted sources.

## References

- [Official documentation](https://scikit-learn.org/stable/common_pitfalls.html)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/scikit-learn/SKILL.md)
