# ASA-H00 — Fundamental hypothesis of information uncertainty and system stability

- Version: 0.1 (2026-12-20)
- Type: overarching research hypothesis (formal, causal and empirical research programme)
- Scientific status: proposed; no universal law or validated general result
- Governance status: owner requested registration as the unifying hypothesis of ASA-H01–H04; detailed formulation and scope remain subject to independent review and owner acceptance; execution not authorized
- Origin: owner discussion on physical and systemic consequences of information uncertainty and the need for architectural assurance; AI-assisted formulation
- Constituent hypotheses: [ASA-H01](ASA-H01.md), [ASA-H02](ASA-H02.md), [ASA-H03](ASA-H03.md), [ASA-H04](ASA-H04.md)
- Evidence: [preliminary source register](SOURCES.md) and the conditional arguments and proposed validation in the constituent records; no new experiment, mechanized theorem or independent scientific verdict

## Fundamental hypothesis

> Information uncertainty in agentic systems can propagate through their control actions into digital and physical systems, affecting the stability of those systems. Architectural organization of agentic systems can constrain the propagation of this uncertainty and preserve specified system invariants independently of uncertainty in individual components, within explicitly established conditions.

The scientific problem is to characterize the mechanisms, conditions and limits of transfer, accumulation, amplification, attenuation and architectural compensation of uncertainty in agent-mediated systems.

This extends the motivating problem beyond validating individual agent outputs: the object is the behavior and assurance of the systems in which agents participate, including the downstream effects of accepted results, actions, and interactions. It is a candidate foundation for ASA research, with potential interfaces to wider SRES directions, not an adopted scientific law or unilateral extension of any charter.

## Scientific interpretation

1. **Information to action:** uncertainty, error or unwarranted confidence in claims, observations and interpretations can alter subsequent decisions. This causal channel must be established, rather than inferred merely from message volume or stochastic generation.
2. **Action to system:** uncertain or incorrect actions can change state trajectories, propagate to other components, compound under feedback, or violate specified invariants. Depending on the dynamics and available controls, the effect can also be negligible, canceled or attenuated.
3. **Architecture to assurance:** independently justified, soundly enforced constraints, verification and feedback can separate an untrusted component's behavior from the guarantees of the system within a declared admissible uncertainty and fault class. Deterministic instruments are important candidates, but determinism alone is not correctness, and probabilistic assurance must state its error bounds and assumptions.
4. **Exploration and regulation:** useful diversity can be preserved within enforced constraints; whether a particular balance improves robust performance is a separate testable question, not a requirement for equal quantities of uncertainty and determinacy.

## Constituent hypotheses and division of work

| Record | Role in ASA-H00 |
|---|---|
| [ASA-H01](ASA-H01.md) | Investigates the epistemic source and reuse of unsupported information; distinguishes evidence acquisition from generation. |
| [ASA-H02](ASA-H02.md) | Investigates causal propagation and amplification of uncertainty/errors in digital and cyber-physical states. |
| [ASA-H03](ASA-H03.md) | Investigates compensation, invariant preservation and generator-independent assurance subject to explicit assumptions. |
| [ASA-H04](ASA-H04.md) | Investigates the task-dependent tradeoff between exploratory diversity and enforceable constraints under finite resources. |

ASA-H00 is the parent scientific hypothesis, not a fifth coequal intervention or a conjunction asserting that all four constituent claims are true. Each constituent retains its own statement, scope, evidence and falsifiers. Evidence for one does not automatically support the others or establish the umbrella claim.

## Candidate analytical framework and research obligations

For a reviewed system class, distinguish an information/observation state, the agent decision policy, actual mediated actions, system/environment transitions, and a property of traces. Specify the probability law or fault/uncertainty set, the causal relation, time horizon, information access, and the complete action boundary. Distinguish a property of accepted results, safety/invariance, stability in a specified control-theoretic sense, recovery and useful completion.

The research programme must identify:

- a nontrivial system and task class where input/agent uncertainty has measurable causal effects on consequential outcomes, beyond ordinary output variability;
- regimes of propagation, attenuation or amplification, including shared dependencies and feedback; specify the uncertainty measure, units and intervention model before comparing;
- conditions under which a guard, verifier, robust controller, capability boundary or other assurance mechanism preserves a specified property for all admissible generator behaviors and disturbances (or bounds its violation probability in a declared probabilistic model);
- the limits imposed by observability, model and specification adequacy, timing, complete mediation, trusted-base integrity, interference, feasibility, resource cost and successful completion.

Formal invariant preservation must be proved separately from any dynamical stability claim. Quantification over uncertainty is bounded by the declared fault/environment assumptions; it is not immunity to arbitrary faults. No hard guarantee follows merely from an empirical reduction in errors. If acceptance is always denied, or the agent cannot affect the system, apparent safety does not count as evidence of useful compensation. Require nonvacuity and a predeclared completion/performance floor for empirical comparisons.

## Disconfirmation and validation

The broad possibility claim is a research orientation; confirmatory evidence must address precise, scoped propositions derived from the constituent records. Seek countermodels in which uncertain information produces no change in action, corrective dynamics absorb disturbances, deterministic decisions systematically fail, guarantees fail under correlated faults or bypasses, or safety mechanisms prevent useful work. A counterexample within a claimed universal domain refutes that claim; null controlled results narrow or refute the corresponding empirical prediction. Do not change domains retrospectively to evade adverse evidence.

Start with the source review and formalization of a bounded set of synthetic, independently adjudicable digital or simulated control systems. Compare with established robust-control, runtime-assurance, formal verification and constrained-search approaches. Freeze the class, threat/uncertainty model, controls, task-specific property, success and harm thresholds, budget and stopping rules before authorized confirmatory evaluation. Preserve unsupported or contrary findings and separate theory, implementation and observation.

In particular, neither Shannon entropy, thermodynamic entropy, semantic error nor uncertainty of a belief is interchangeable with the others. No universal law of compensation between determinism and indeterminism, general increase of physical entropy from AI-generated content, or claim of scientific priority follows. Any thermodynamic extension would require its own physical model, observables and energy/information accounting.

## Relationship to SRES research directions

ASA studies the skill/tool contracts, evidence and enforcement interfaces through which this question becomes observable; [ASA charter](../CHARTER.md) and [roadmap](../ROADMAP.md) remain authoritative. ACR already studies architectural compensation and generator/model independence; AGS studies general guarantee semantics and limits; ARM studies epistemic methods and ATE studies tool/measurement mechanisms. See the [portfolio interfaces](README.md#interfaces-and-boundaries). The parent hypothesis must complement, not duplicate or supersede, their existing claims. The [SRES register](../../hypotheses/REGISTER.md) preserves its parent/constituent status. No ASA gate, new research direction, cross-track integration, implementation, deployment or experiment is accepted or authorized by registration.
