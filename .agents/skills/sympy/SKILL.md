---
name: sympy
description: "Use SymPy for exact algebra, calculus, equation solving, symbolic linear algebra and verification of math examples."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/sympy/SKILL.md"
  source-blob: "6eb0e837c3cf88c0b1a8107cfba3cbd18557d9e6"
  adaptation: "belajar local workflow"
---

# SymPy

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Define symbols with applicable real, integer, positive or other domain assumptions. Use `Rational(1, 3)` for exact quantities and substitute approximate inputs only where the model calls for them.
2. Choose a targeted transform such as `factor`, `cancel`, `expand`, `together` or `trigsimp`. Preserve domains and restrictions such as denominators that cannot vanish. Record each transformation on its own line in course material.
3. Use `solveset` for univariate domains, `linsolve` for linear systems and `nonlinsolve` for simultaneous nonlinear systems. Preserve condition sets and check proposed roots in the original expressions.
4. Use `diff`, `integrate` or `limit` with the correct variable and bounds. For a symbolic matrix result verify by multiplication or substitution. Treat a numeric solve as a local numerical check and test residuals.
5. Compute directly from constructed expressions. Do not pass arbitrary text to `sympify` or `parse_expr`. Use LaTeX for presentation and verify course examples with the project scripts.
6. Example for verification: construct `x = symbols("x", real=True)`, solve `solveset(x**2 - 5*x + 6, x, domain=S.Reals)`, and substitute every root back into the original polynomial.

## References

- [Official documentation](https://docs.sympy.org/latest/tutorials/intro-tutorial/index.html)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/sympy/SKILL.md)
