# Agentic Tooling and Efficiency (ATE) — research charter

Status: owner-requested research direction (2026-12-07); proposed charter, pending review. ATE is a working name, not a novelty or priority claim. No hypothesis below is established by this document.

Source: `research/ate/CHARTER.md` at commit `4bb4f3a72f0dfa1cf643d3e9c0aa916eb4969102`, entered with small edits by CON-01.6, part C. Entry changes no status. "§" and "principle" refer to [FOUNDATIONS.md](../../FOUNDATIONS.md).

## Problems and goals

FP3 and FP4, partly FP6. SG2 and SG4, partly SG6 and SG8.

## 1. Mission and scope

Study the operation of intelligent agents as instrumented computational systems: how their tooling, execution environment, context, memory, orchestration and resource constraints affect correctness, successful completion, reproducibility, safety and total cost.

SRES is a scientific programme for understanding and improving agentic work, not merely a project for producing skills. ATE is a proposed parallel programme within SRES. Its starting problem is the selection and control of agent tools; the programme is not confined to token savings, one provider, one host or one kind of task.

Research objects include native/system tools, MCP and other external interfaces, tool discovery and deferred loading, skills and instruction injection, context and memory management, model routing, subagents, execution loops, session transitions, caching, permissions, isolation, telemetry and resource budgets. Study their interactions, not only individual components. Do not assume that every agent exposes the same categories or that provider-reported metrics are equivalent.

## 2. Research questions

- ATE-Q01: What is the declared, exposed, permitted, reachable and actually invoked tool set of an agent in a given state? How can these sets be measured without relying solely on agent self-report?
- ATE-Q02: Which tools and capabilities are necessary, sufficient or redundant for a specified task family and acceptance contract?
- ATE-Q03: How do tool schemas, descriptions, discovery, deferred loading, skills, memory and instructions affect active context, attention, selection errors and resource consumption?
- ATE-Q04: When do fixed profiles, least-privilege configurations or adaptive tool allocation improve results over default and full-tool configurations? When do they impair recovery, exploration or completion?
- ATE-Q05: How do agent loops, model routing, parallelism, caching, compaction, retries and handoffs affect end-to-end cost and correctness?
- ATE-Q06: What can be independently observed about agent trajectories and resource usage, and what remains inaccessible or provider-dependent?
- ATE-Q07: Which findings transfer across models, hosts, versions and task distributions? What adapter or semantic contract is required?
- ATE-Q08: How do permissions, tool composition, untrusted tool outputs and tool availability failures affect reliability, safety and recovery?

## 3. Candidate formal model

Define a research episode by E = (q, x, m, h, p, T, pi, b, V), where q is a task, x is initial state/evidence, m is the model/version, h is host/version, p is the frozen protocol, T is the candidate tool/capability universe, pi is a tool-exposure and execution policy, b is a resource budget and V is an independently specified acceptance procedure.

For state s, distinguish declared tools D(s), model-exposed tools X(s), permission-allowed tools P(s), effectively callable tools R(s), and observed invocation trace I. These sets are not presumed equal or necessarily nested until host semantics are established. Tool identity, aliases, schemas, capabilities, dynamic discovery and failures require explicit representation. A policy can be static or history-dependent. A trajectory includes state transitions, observations, tool calls, errors, artefacts and termination.

Candidate optimization problem for a specified task distribution and frozen environment: minimize expected end-to-end resource cost C(pi) subject to independently measured correctness, completion and safety constraints. Compare vector costs (tokens, money, wall time, human effort, execution resources) rather than silently converting them into one scalar. Treat unknown costs as unknown. Use a Pareto frontier when competing objectives cannot be justified by a single weighting.

Minimal sufficiency is relative to the task, protocol, budget and acceptance contract, not a universal property of a tool list. Inclusion-minimal, minimum-cardinality and minimum-cost configurations are different notions. For stochastic behavior, any sufficiency claim requires a declared probability target and uncertainty; empirical non-inferiority is not proof of universal sufficiency. Resource savings must not be obtained by skipping required verification or changing V.

The model is provisional. R0/R2 must compare alternatives and establish whether these abstractions are useful before formal claims or implementation.

## 4. Candidate hypotheses (unvalidated)

| ID | Hypothesis | Potential falsifier or adverse case |
|---|---|---|
| ATE-H01 | Task-specific tool exposure can reduce context overhead while preserving independently adjudicated performance. | No savings after caching and discovery; missed capabilities or unacceptable completion loss. |
| ATE-H02 | Deferred or adaptive exposure can outperform a fixed broad tool set under some task/budget distributions. | Discovery cost, wrong tool selection, latency or missing recovery paths erase gains. |
| ATE-H03 | Tool permission and capability separation can reduce unwanted effects without degrading valid work under explicit contracts. | Legitimate work blocked, unsafe equivalent capability remains, or extra retries offset benefits. |
| ATE-H04 | Session continuity based on durable, verified state can reduce repeated context reconstruction. | Semantic loss, stale dependencies, reconciliation overhead or hidden state dependence. |
| ATE-H05 | Instrumented trajectory analysis can identify avoidable resource waste and recurrent failure modes. | Incomplete telemetry, observer effects or misleading attribution prevent valid conclusions. |
| ATE-H06 | Adaptive profiles or routing can improve the quality-cost frontier relative to fixed configurations. | Selection overhead, correlated failures, overfitting or worse tail outcomes. |

These are research candidates, not asserted original discoveries. Seek existing mechanisms in tool selection, retrieval, planning, capability security, least privilege, context engineering, caching, scheduling, agent evaluation, systems observability and human-computer interaction; retain negative results.

## 5. Measurement and evidence

Separate instantaneous context occupancy, maximum context, reserved buffers, cumulative input/output tokens, cached versus uncached input, reasoning tokens where exposed, tool definitions, tool outputs, host execution costs, provider subscription utilization and actual billed charges. Never infer one from another without validated accounting semantics. Record unknown or inaccessible metrics explicitly; do not reverse engineer private accounting by unsupported extrapolation.

Record model/host/tool versions, configuration hashes, task and acceptance-spec revisions, environment, permissions, cache state where observable, run identifiers, repetitions, stopping rules, resource limits, tool availability and errors. Where possible capture event timestamps, tool exposure/discovery/call/failure events, context transitions, verification outputs and artefact provenance. Define denominators and compare both per attempt and per accepted result; count failures, retries and human intervention. Preserve raw evidence separately from derived metrics with privacy controls and authorized retention.

Primary outcomes: independent correctness/acceptance, completion, safety violations and reproducibility. Secondary outcomes: resource consumption, latency, tool-selection precision, retries, recovery, context churn and human effort. Define non-inferiority margins, sample sizes and uncertainty before confirmatory evaluation; include adverse cases, held-out tasks and repeated runs. Do not reward mere agreement, fewer calls or shorter outputs.

## 6. First proposed case: ATE-CS01 — tool exposure in Claude Code

Motivation: an observed usage interface separates active system-tool descriptions, deferred tools, skills, memory, messages and MCP-related context from session/weekly plan utilization. This motivates questions, but is not a controlled observation proving cost or efficiency. No private screenshot, account information, usage figures or raw user traces are included in this public charter.

R0: establish official version-specific meanings of native tools, deferred discovery, permission controls, tool exposure, context accounting and subscription limits. Compare local and cloud hosts separately; do not assume a setting is enforced identically across them. Pin sources and host versions; record inaccessible telemetry. Candidate starting source locators (not verified evidence for any claim in this charter): https://code.claude.com/docs/en/tools-reference ; https://code.claude.com/docs/en/permissions ; https://code.claude.com/docs/en/settings ; https://code.claude.com/docs/en/cli-reference .

Proposed experiment, subject to R0/R2 review and explicit authorization:
- Baseline: unmodified host default configuration; distinguish it from an explicitly broad tool set if supported.
- Interventions: task-specific static profiles (research, formal verification, engineering), and dynamic/deferred exposure if independently controllable.
- Tasks: bounded repository audit, proof-checking/repair and code maintenance with independent acceptance checks, including cases requiring unexpected tools and failure recovery.
- Hold task inputs, model/version, prompts, acceptance contract and budgets fixed where appropriate; separately evaluate matched-budget performance and cost to equivalent accepted outcomes. Isolate cache and session carryover or document residual confounding. Randomize or counterbalance run order where feasible.
- Verify effective exposure and permissions; a configuration entry alone is not evidence of enforcement. Preserve tool traces, context snapshots and available usage measurements; do not treat subscription utilization as token accounting.
- Compare correctness, completion, safety and total cost with uncertainty; report missing telemetry and provider constraints. Reject or narrow optimization claims when quality degrades beyond predeclared margins.

Do not disable verification, isolation or security controls merely to lower overhead. Do not change existing project or global agent settings, run paid experiments, or disclose case traces under this charter alone.

## 7. Programme gates and deliverables

- ATE-R0: literature/technical landscape, source register, tool/capability taxonomy, provider-specific metric semantics, closest prior art, gaps and limitations; independent review.
- ATE-R1: authorized version-pinned case evidence, telemetry feasibility, negative cases and confounders.
- ATE-R2: operational definitions, candidate hypotheses, acceptance contracts, controls, budgets, predeclared evaluation criteria and approved case protocol.
- ATE-R3: precise formal models and obligations where justified, including countermodels and computability/observability limits.
- ATE-A0/A1/A2: reviewed designs, protocols and optional portable tooling/profile adapters; implementation only after authorization and applicable gates.
- ATE-V0/V1: controlled evaluations, held-out transfer tests, independent review and replication where feasible.

First deliverable after owner accepts scope: a bounded R0 brief and primary-source register for ATE-CS01, not an immediate framework implementation. Each gate requires separate acceptance; no gate passes on document existence.

## 8. Interfaces and governance

ARM studies methods of scientific inquiry; ASA studies skill correctness and assurance; ACR studies architectural compensation for model limitations. ATE studies the instrumentation, tool exposure, execution and resource behavior of agents, including their interactions with those programmes. Engineering translates accepted results into implementations. The proposed Research Observatory could consume authorized ATE telemetry and evidence; it is neither a prerequisite nor proof of ATE. Other projects and platforms are potential case environments, not evidence or mandatory dependencies.

Keep all tracks independent: ATE cannot modify their charters, accept their gates or change normative SRES methodology unilaterally. Follow the SRES research workflow, evidence register discipline and author/reviewer/owner separation. Use least privilege, reviewed execution, authorized data, privacy-preserving traces, and versioned configurations. Preserve null and adverse results; distinguish observations, definitions, hypotheses, formal results and empirical results. Do not claim novelty or generality without evidence.

Local decision: the owner requested documenting this direction on 2026-12-07. The working name, formal model, research questions, candidate hypotheses and case design are author proposals awaiting review. This file does not authorize new experiments, expenditure, public disclosure of private evidence, production release, or advancement of any existing research gate.
