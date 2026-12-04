---
name: simpy
description: "Build bounded discrete-event models with SimPy, test scheduling and resources, and summarize independent replications."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/simpy/SKILL.md"
  source-blob: "951601caa5bc475d2e3eadc3f2c11e2eaf59ed0c"
  adaptation: "belajar local workflow"
---

# SimPy

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. Define clock units, events, resource capacities, queues, initial state, termination and outcomes. Specify whether the model represents a finite scenario or long-run behavior.
2. Use `simpy.Environment()` with generator processes that yield events. A queueing customer can request a `simpy.Resource` in a context manager, wait by yielding the request, and yield `env.timeout(service_duration)` while using the resource.
3. Use bounded run conditions and test the event boundary explicitly. Inspect simultaneous events, interruptions, resource release and queue capacity with a deterministic trace before adding random arrivals or service times.
4. Collect waiting time at service entry and utilization as the time integral of resource occupancy divided by elapsed capacity-time. Distinguish customer-level and time-weighted statistics.
5. Use independent random seeds for replications. Document warm-up or initial conditions, run length, and censored or unfinished jobs. For independent replications, compute uncertainty across replication-level estimates.
6. Validate simple deterministic and edge cases by hand. Report sensitivity to uncertain assumptions and describe how well model inputs reflect the actual process.

## References

- [Official documentation](https://simpy.readthedocs.io/en/latest/)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/simpy/SKILL.md)
