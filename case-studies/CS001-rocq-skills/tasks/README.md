# Stage tasks (one at a time)
Read [common instructions](../PLAN.md) and [handoff](../HANDOFF.md). Each task is a standalone scope when combined with these shared instructions. Use exact previous accepted SHA; do not run stages concurrently when evidence depends on predecessor.

| Task | Recommended role |
|---|---|
| [01 architecture](01_ARCHITECTURE.md) | Strong reasoning, fresh context |
| [02 reproduction](02_REPRODUCTION.md) | Strong reasoning + isolated execution |
| [03 contract](03_CONTRACT.md) | Formal methods researcher |
| [04 repair](04_REPAIR.md) | Formal verification engineer |
| [05 review](05_REVIEW.md) | Independent reviewer, preferably different model family |
| [06 upstream](06_UPSTREAM.md) | Repair engineer; owner approval before publication |
| [07 synthesis](07_SYNTHESIS.md) | Scientific researcher, fresh context |

Tasks intentionally do not promise one session per stage if a stage is large. Stage 1 may need multiple batches; stage 5 may require separate reviewer checkpoints.
