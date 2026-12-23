# Agentic Guarantee Science (AGS) — research charter

Status: owner-approved direction (2026-12-07); detailed charter and research candidates proposed for review. AGS is a working name, not a claim of priority or an established discipline.

Source: `research/ags/CHARTER.md` at commit `e71e410162bc9946f7d821d4b1a375d422c855b8`, entered with small edits by CON-01.6, part C. Entry changes no status. "§" and "principle" refer to [FOUNDATIONS.md](../../FOUNDATIONS.md).

## Question, problems and goals

Which guarantees are possible for agentic systems, under which assumptions, and where are their limits?

FP1 and FP5, partly FP3 and FP4. SG2, SG3 and SG5. Correctness as a topic is held by FP1 and belongs to no one direction (D-043).

## 1. Mission

Develop a general scientific and mathematical account of the guarantees that can be specified, established, enforced, composed, preserved and refuted for intelligent agentic systems. The central question is not whether a model is generally intelligent, but which properties of agentic activity and its outcomes can be justified, under which assumptions, by which mechanisms, and within which limits.

AGS is a cross-cutting research direction alongside ARM, ASA, ACR and ATE. It does not replace or subordinate them, authorize interference in their work, or make their continuation contingent on AGS completion.

## 2. Research object

Study agents, whole agentic systems, execution trajectories, accepted outputs, external effects, specifications, acceptance mechanisms, interacting components, environments and evolving configurations. Include deterministic and stochastic, symbolic and learned, single- and multi-agent, human-agent and hybrid systems. Do not presume that correctness is a universal binary property of all possible tasks.

Distinguish substantive correctness relative to an adequate specification from specification compliance, valid formal proof, empirical reliability, human approval, process integrity and successful task completion. A correct answer does not imply a safe execution; a safe execution does not imply a correct answer; valid rejection of incorrect outputs does not imply that a correct output is ever produced.

## 3. Research questions

- AGS-Q01: How should task-relative correctness, specifications, environmental assumptions, and acceptance predicates be defined, and how can specification adequacy itself be assessed?
- AGS-Q02: Which guarantees concern results, actions, traces, intermediate state, external effects, termination, progress, resources or epistemic claims? Which implications between them hold or fail?
- AGS-Q03: Which guarantees can be proved independently of an untrusted generator and which depend on model behavior, interfaces, environment or trusted mechanisms?
- AGS-Q04: Under which conditions do local guarantees compose into system-level guarantees, including interference, concurrency and shared state?
- AGS-Q05: How can guarantees survive changes to models, skills, tools, protocols, memory, environment and learned policies? When must they be re-established?
- AGS-Q06: How should deterministic, conditional, probabilistic and statistical guarantees be distinguished and related? What assumptions, uncertainty and distribution shifts constrain them?
- AGS-Q07: How can invalid acceptance, unsafe actions, failure to complete, specification errors, vacuity and broken assumptions be detected or prevented?
- AGS-Q08: Which guarantees are impossible, undecidable, unobservable or computationally/resource infeasible under precisely defined models?
- AGS-Q09: How can formal proofs, runtime enforcement, testing, empirical evidence and accountable human review contribute to a traceable assurance argument without conflating their meanings?
- AGS-Q10: How can guarantee strength, verification cost, coverage and residual risk be compared across task families and agent architectures?

## 4. Initial research axes

1. Semantics and specification: operational models, trace properties, task contracts, correctness of acceptance and specification adequacy.
2. Verification and enforcement: deductive verification, model checking, proof-carrying artefacts, monitors, guarded transitions and fail-closed acceptance.
3. Composition and transformation: assume-guarantee reasoning, refinement, interference, distributed agents and preservation under reconfiguration.
4. Probabilistic and empirical assurance: reliability bounds, calibration, uncertainty, repeated trials and distribution shift.
5. Limits: computability, complexity, partial observability, trusted computing base, adversarial environments, vacuity and incomplete specifications.
6. Evidence and applications: proof-to-implementation traceability, independent adversarial review, case studies and reproducible evaluations.

The axes are an initial organization, not a claim of completeness.

## 5. Candidate starting model

See [FOUNDATIONS.md](FOUNDATIONS.md) of AGS. The initial formal object is a parameterized transition system with explicit task, environment, specification, acceptance and trusted-base semantics. Separate universal safety of accepted results from existence of a successful trace, inevitable completion and resource-bounded completion. No theorem or universal guarantee is asserted by this charter.

## 6. Interfaces with existing SRES directions

| Direction | Primary object | Interface with AGS |
|---|---|---|
| ARM | Methods of inquiry | Supplies epistemic and research-process requirements; may use or challenge formal guarantee notions |
| ASA | Agent skills and their declared/enforced contracts | Supplies skill-level defects and repair evidence; may test compositional guarantee hypotheses |
| ACR | Architecture/model interaction and compensation | Studies a specific family of system guarantees under generator replacement and resource constraints; AGS develops general semantics and limits. A general statement is formulated once, in AGS; ACR cites and specializes it |
| ATE | Instrumentation, execution and resource efficiency | Studies configuration and resource effects; AGS may specify properties to preserve when optimizing |
| Engineering | Implementation of supported results | May realize reviewed guarantee mechanisms, verification adapters or experimental artefacts |
| Research Observatory (proposed) | Experimental observation and evidence | May supply authorized traces and measurements; observation alone cannot prove universal properties |
| Research Landscape (proposed) | Related work and source mapping | Supplies leads for prior-art review; no automatic claim of novelty |

Each direction retains its own charter, scope, decisions, evidence and acceptance gates. AGS may propose shared terminology and contracts through reviewed interfaces, not impose them unilaterally. Neither AGS nor any other direction is a mandatory prerequisite for unrelated approved research. External projects remain independent.

## 7. Programme governance

Follow SRES research workflow and separate author, reviewer and owner acceptance. Freeze statements and assumptions before confirmatory tests; preserve countermodels and negative results. Distinguish proof of an abstraction, refinement to implementation, verification of a concrete artefact and empirical evaluation. Record trusted bases, environmental conditions, exclusions and unresolved obligations. Do not label an unproved, admitted or externally assumed obligation as closed. No implementation, experiments, resource expenditure, private-data access, upstream action or new gate advancement follows from the charter alone.

[ROADMAP.md](ROADMAP.md), [R0_BRIEF.md](R0_BRIEF.md) and [FOUNDATIONS.md](FOUNDATIONS.md) are candidate drafts, entered unchanged from the source commit (SRES-D055). Entry changes no status and authorizes no work. Where they differ from this charter, the charter governs.
