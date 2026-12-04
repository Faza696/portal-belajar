---
name: scientific-visualization
description: "Design and review accessible scientific figures for reports or publication, with explicit uncertainty, missingness and export validation."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/scientific-visualization/SKILL.md"
  source-blob: "44ea38c24fb5015535254bfd9b5ae9a856195408"
  adaptation: "belajar local workflow"
---

# Scientific Visualization

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Identify the comparison, audience and target format. Plan panels and axes so the reader can locate the evidence. Use the appropriate target venue's public specification if preparation for that venue was requested.
2. Choose a graphical encoding based on measurement scale. Show independent observations when possible, distinguish measured variation from uncertainty in an estimate, and explain omitted values or broken axes.
3. Keep region masks visible and use a separate missing-data color when rendering heatmaps. For signed deviations use a meaningful zero or reference center. Avoid inferring significance from overlapping or non-overlapping intervals without the corresponding analysis.
4. Check perceptual contrast, font size and color vision accessibility. Use direct labels or redundant visual encodings. Provide a caption that states what each mark and interval represents and identifies the data source.
5. Work with local plotting libraries and a scoped figure style. Set output dimensions, format, axes units and resolution deliberately. Inspect the resulting image or document at actual size and compare selected plotted values to the source.
6. Record the chart data, script, environment, units, summary definitions and output dimensions so another reviewer can reconstruct the figure.

## References

- [Official documentation](https://matplotlib.org/stable/users/explain/figure/figure_intro.html)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/scientific-visualization/SKILL.md)
