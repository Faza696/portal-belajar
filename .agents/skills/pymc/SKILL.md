---
name: pymc
description: "Build and diagnose local Bayesian models with PyMC, predictive checks, sensible priors and transparent uncertainty."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/pymc/SKILL.md"
  source-blob: "7fe1b3f1942fe27962162ab13193aa47dbce48b9"
  adaptation: "belajar local workflow"
---

# PyMC

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Define the target quantity, measurement scale, observation hierarchy and what prediction should generalize to. Write the likelihood and priors with reasoning in the original units.
2. Simulate prior predictive values on a small synthetic setup. Check whether they imply plausible values on the observed scale and cover realistic variability.
3. Fit a simple identifiable model before adding hierarchy or nonlinear structure. Use multiple chains with recorded seeds. For weakly identified hierarchies consider non-centered parameterization and scale inputs deliberately.
4. Examine rank-normalized R-hat, effective sample size, Monte Carlo error, divergences, tree depth and parameter relationships. Repair posterior geometry or revisit the model when diagnostics fail.
5. Run posterior predictive checks that match the decision, including groups, tails, and variability. Use a meaningful held-out unit when evaluating predictions, and inspect Pareto-k diagnostics when using PSIS-LOO.
6. Report priors, likelihood, sampler settings, diagnostic outcomes, posterior summaries with uncertainty, and sensitivity to reasonable alternative assumptions. Check the installed PyMC and ArviZ API versions before adapting example code.

## References

- [Official documentation](https://www.pymc.io/projects/docs/en/stable/learn/core_notebooks/pymc_overview.html)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/pymc/SKILL.md)
