---
name: networkx
description: "Model and analyze local graphs with NetworkX, including paths, connectivity, centrality and readable visualization."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/networkx/SKILL.md"
  source-blob: "148367741e1b568eb9a8838931beb7786738e373"
  adaptation: "belajar local workflow"
---

# NetworkX

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Define what nodes, edges, direction, parallel edges and edge attributes represent. Use `Graph`, `DiGraph`, `MultiGraph` or `MultiDiGraph` to preserve the intended structure.
2. Load a trusted local edge list or construct a small graph from verified records. Decide how to retain isolated nodes and resolve duplicate edges. Preserve identifier types.
3. Separate cost or distance attributes from similarity weights. For positive distances use `nx.shortest_path(graph, source, target, weight="distance")` and report disconnected pairs explicitly. Choose an algorithm that supports the available weight properties.
4. Select directed or undirected connectivity correctly. State normalization, whether edges were weighted, and how self-loops and isolates were treated when reporting centrality or clustering.
5. Compare structures with size and density in mind. Use a seeded reproducible layout for visualization, explain the encodings, and avoid interpreting layout coordinates as measurements.
6. Validate node and edge counts and at least one path or component on a small hand-checkable case before processing the complete graph.

## References

- [Official documentation](https://networkx.org/documentation/stable/tutorial.html)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/networkx/SKILL.md)
