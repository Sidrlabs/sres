# Research programmes and related projects

Status: initial source-located inventory, 2026-12-07. Descriptions summarize publicly indexed primary sources; no independent efficacy claim. Source IDs refer to [SOURCE_REGISTER](SOURCE_REGISTER.md). Track tags are preliminary SRES interfaces.

## Programmes, initiatives and communities (P)

| ID | Initiative | Publicly described focus | SRES interfaces | Next inspection |
|---|---|---|---|---|
| P01 | Agent Sciences Research Initiative | Organization and supervision of agent systems; Agent Management Science proposal; Shepherd execution infrastructure | ACR, ATE, Observatory, ARM | Inspect AMS definitions and Shepherd artefacts; compare actual interventions with ACR/ATE |
| P02 | SAgE — Science of Agent Evaluation, Princeton | Evaluation methodology, evaluation trends and research-agent capabilities | ARM, ATE, ASA | Extract evaluation taxonomy, cost controls and validity limits |
| P03 | MIT NANDA / AGNI | Agent discovery, interoperability, coordination, trust and networked environments | ACR, ATE, Engineering | Inspect discovery and attestation contracts, threat models |
| P04 | METR | Agent capability evaluation, research-engineering benchmarks and task-duration measures | ARM, ATE, ACR | Inspect sampling, human baselines, uncertainty, contamination and domain limits |
| P05 | IFAAMAS / AAMAS | Established scientific community for autonomous agents and multi-agent systems | All research tracks as relevant | Search proceedings and historical work by mechanism, not just LLM terminology |
| P06 | Sakana AI — AI Scientist / Agentic Scientist | Scaffolds for scientific workflows and agent-assisted research | ARM, ACR, Engineering | Review evaluation, failed outputs, scientific acceptance and human involvement |
| P07 | Sakana AI — Recursive Self-Improvement Lab | Research on improvement of AI systems and research automation | ARM, ACR | Separate empirical results from programme aims; inspect safeguards and held-out evaluations |
| P08 | Exgentic / Open Agent Leaderboard | Cross-agent/model evaluation and cost reporting | ACR, ATE, Observatory | Inspect adapters, comparator fairness and trajectory format |

Sources: P01 [S01,S02]; P02 [S04,S05]; P03 [S08]; P04 [S09,S10,S11]; P05 [S12,S13]; P06 [S14,S15]; P07 [S16]; P08 [S21,S22].

## Related artefacts and papers (A)

These are not all independent research programmes. Preserve the distinction between a paper, benchmark, software, specification and programme.

| ID | Work | Type | Relevance | Source |
|---|---|---|---|---|
| A01 | Shepherd | Proposed/advertised experimental infrastructure | Inspectable and revisable agent execution; Observatory comparison | S01 |
| A02 | AI Agents That Matter | Research paper/project | Cost-controlled evaluation, joint accuracy/cost, benchmark validity | S06 |
| A03 | Holistic Agent Leaderboard (HAL) | Evaluation infrastructure | Agent/task outcomes and cost; reusable evaluation comparison | S07 |
| A04 | Automated Design of Agentic Systems (ADAS) | Paper and code | Automated construction of agent architectures; ACR comparator | S17 |
| A05 | SkillsBench | Benchmark and paper | Skills versus no-skills comparison; ASA/ATE efficacy evaluation | S18 |
| A06 | SkillTrustBench | Security-scanner benchmark | Malicious-skill detection; ASA security subset | S19 |
| A07 | AgentSight | Paper and software | System-level agent observability using eBPF; Observatory/ATE candidate instrument | S20 |
| A08 | AI Harness Engineering | Preprint | Runtime substrate for foundation-model agents; ACR/ATE conceptual comparator | S23 |
| A09 | OpenTelemetry GenAI conventions / instrumentation | Specification-related technical material | Span and attribute vocabulary for agent/tool calls and token accounting | S24,S25 |
| A10 | RE-Bench / METR research engineering evaluation | Benchmark | Research-engineering tasks and human comparator | S11 |

No tool is approved for SRES deployment by inclusion. In particular, SkillTrustBench is a security-scanner benchmark, not evidence of general skill correctness; AgentSight visibility is conditional on instrumentation and environment; OpenTelemetry is not a source of inaccessible provider billing or private model reasoning.
