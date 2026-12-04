---
name: literature-review
description: "Plan and synthesize an academic literature review from public sources or a local bibliography with a reproducible screening record."
metadata:
  source: "https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/literature-review/SKILL.md"
  source-blob: "5178dce6419cee412155e7b9dd523d5b2ef703f5"
  adaptation: "belajar local workflow"
---

# Literature Review

Use existing dependencies and authorized local paths for analysis and exports. If a requested task needs a new dependency, follow the project’s D-drive setup instructions before installing it. Keep course material and private data within the project.

## Workflow

1. State the question, review type, eligibility criteria, date range, sources and primary outcomes. Define whether individual publications or the underlying studies are the unit of evidence.
2. For requested research use public search and source retrieval with generic search terms. Record the database, exact search string, date and result count. A supplied bibliography can be reviewed locally. Verify citations against publisher metadata or DOI records when available.
3. Deduplicate by DOI or normalized title and year, then screen title/abstract and full text against the criteria. Record full-text exclusions and reasons. Track records, retrieved reports and unique studies separately.
4. Extract study design, sample, methods, outcomes, uncertainty, limitations and source pages into a structured table. Group reports that share data. Mark unclear information as unknown and label claims supported only by an abstract.
5. Synthesize by question and method. Compare effect direction, magnitude, precision, comparability and risk of bias. Report contradictions and coverage gaps. Consider pooling only after confirming outcomes, units and dependence support it.
6. Deliver the search and screening log, extraction table, narrative synthesis, and verified references. Make a flow diagram or structured count table when it helps audit the review.

## References

- [Official documentation](https://www.prisma-statement.org/prisma-2020-flow-diagram)
- [Pinned upstream agent skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/4c84072e38c381581b8217a314211d24cc20a4d3/skills/literature-review/SKILL.md)
