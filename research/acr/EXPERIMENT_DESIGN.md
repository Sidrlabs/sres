# ACE-01 — candidate controlled experiment

Status: discussion design, not preregistered, not executed, not funded. No sample size, thresholds, model list, architecture implementation or spending approved.

## Design
Cross predeclared model versions (at least strong and weaker, classified independently of test outcomes) with architecture variants:
- A0: baseline task and ordinary tools.
- A1: fixed specification, protocol and decomposition.
- A2: diagnostic verifier feedback and recovery loop.
- A3: full versioned evidence, state, checkpoints, enforced invariants and independent acceptance gates.
All cells share the same independent final evaluator, task content, information available under the declared intervention, and success definition. Optional non-model enumerator control only on effectively enumerable tasks. Freeze each variant and access permissions. Use paired tasks, repeated isolated runs, randomized execution order where feasible, and hold out tasks/model versions. Add feedback-only, retry/compute-matched, decomposition-only and state-handoff ablations as feasible. Account for stronger-model or human work embedded in architecture; prohibit answer leakage.

Initial task classes: fixed Rocq goals, proof repair, redundant premises, semantic mismatch with expert-adjudicated reference contracts; later long-horizon handoff, counterexamples and research episodes only with credible external assessment. Use independently validated seeded faults and natural faults; avoid relying exclusively on synthetic defects or tasks from model training.

## Estimands and decision criteria
Primary: correct complete success within a frozen budget (include timeouts/crashes/abstentions as non-success). Model sensitivity D_b and minimum performance L_b as defined in FOUNDATIONS. For fixed strong/weak pair, difference-in-differences Delta=(Q_s0-Q_w0)-(Q_s3-Q_w3); report also absolute spread in case rankings reverse. Require positive weak-model improvement, prespecified performance floor, no unacceptable strong-model degradation, and practically meaningful margin with uncertainty. Compare weak+architecture to strong+baseline through a separate predeclared noninferiority test. Set margins and target power before confirmation. No conclusion from a non-significant difference alone.
Secondary: false acceptance conditional on acceptance (report denominator and unconditional invalid acceptance), coverage/abstention, detection precision/recall, localization accuracy, repair success, regressions, verified-progress retention, recovery cost and human intervention. Report costs and failures for every attempt, not just successes.
Analyze paired or hierarchical task/run effects, confidence intervals and interaction; distinguish exploratory and confirmatory analysis. Specify multiplicity, stopping rules and missing-data policy in ACR3. No adaptive scoring after seeing results.

## Resource controls
Record elapsed time, tokens by input/output/reasoning where available, calls/retries, tool CPU and memory, verification cost, storage, monetary cost, human/other-model work and amortized scaffold preparation. Use explicit budget regimes (e.g. equal money, equal tokens, equal wall time) and sensitivity/Pareto analysis; do not assume these are equivalent. Unknown telemetry remains unknown.

## Reproducibility
Pin task versions, model IDs/settings (unknown identity excludes confirmatory model comparisons), architecture/environment versions, verifier and contract hashes, seeds where supported, commands, isolated traces and final evaluator output. Keep final oracle immutable and inaccessible except declared feedback. Log actual accepted/rejected outputs and all deviations. Separate authors, evaluator and owner. Publish only authorized evidence; confidential evidence requires approved custody.
