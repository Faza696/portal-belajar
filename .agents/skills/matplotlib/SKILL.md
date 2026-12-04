---
name: matplotlib
description: "Create precise static Matplotlib figures with explicit axes, color normalization, subplot layout and export settings."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/matplotlib/SKILL.md"
  source-blob: "d85bd0d9aab3f9be3240a0530100481cbaa194d6"
  adaptation: "belajar local workflow"
---

# Matplotlib

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Choose marks appropriate to the data and identify the message of each panel. Show units, dependence and uncertainty. Use a common scale when the reader needs to compare panels.
2. Start with `fig, ax = plt.subplots(layout="constrained")`. Call methods on the intended axes. Use explicit tick formatting, units, legend order and normalizations. Treat a log scale or missing-data color as a reporting choice.
3. Use a sequential map for ordered magnitudes and a diverging scale centered at a meaningful reference for deviations. Check color contrast, grayscale and whether markers or line styles convey the same distinction.
4. For headless scripts use the Agg backend before importing pyplot. Save from the figure handle, for example `fig.savefig(path, dpi=200)` for raster output. Use SVG or PDF when vector output suits the destination. Choose deliberate physical dimensions and close the figure when done.
5. Open the exported output at its target display size. Check axes, fonts, legend, clipping and units against the underlying values. Provide alternative text or an accompanying data table when appropriate.

## References

- [Official documentation](https://matplotlib.org/stable/users/explain/quick_start.html)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/matplotlib/SKILL.md)
