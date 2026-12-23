# ACR-P01 — Architecturally Conditioned Determinacy (ACD)

- Version: 0.1 (2026-12-20)
- Type: candidate scientific and architectural principle; associated formal obligations and empirical research questions
- Scientific status: proposed; not a verified general law or claim of priority
- Governance status: owner requested registration; terminology, formulation and investigation scope remain subject to independent review and owner acceptance
- Origin: owner discussion of physical constraints, quantum uncertainty and the emergence of determinate agent-mediated outcomes; AI-assisted formulation
- Dependencies: [ACR charter](CHARTER.md), [ACH-T1 and ACH-H1–H4](FOUNDATIONS.md#2-claims-register); ASA-H00, ASA-H03, AGS-PO01–PO08 (linked below)
- Review/evidence: independent reviewer not assigned; no new mechanized proof, experiment, or validated implementation

## Principle

> Determinacy of specified properties of a system may be secured by the architecture of its surrounding environment, independently of uncertainty in its individual components, within explicitly established assumptions and constraints.

The motivating question is whether determinate system-level properties can arise without making their generators or decision-making components internally deterministic. A system can allow diverse execution paths while constraining relevant actions, interactions, reachable states and accepted outcomes. Independently enforced architectural constraints, rather than instructions alone, are the object of investigation.

Here *determinacy* is property-relative: a specified predicate or observational equivalence class has the same warranted value over the admitted executions in a defined task and fault model. It is not identity of complete execution traces, equality of every output, omniscience, or elimination of all uncertainty. If the goal has several correct answers, a guarantee of correctness does not imply a unique answer. If the intended property is only probabilistically guaranteed, specify the distribution/fault class and error bound instead of calling it an unconditional invariant.

## 1. From soft instructions to real constraints

Distinguish:

| Mechanism | Role and boundary |
|---|---|
| Instruction or preference | Influences the generator; violation remains possible unless externally enforced. |
| Constraint on admitted actions | A checked, enforced interface excludes, repairs or redirects disallowed effects within its fault model. |
| Independent acceptance | Requires sound verification of the exact task, result, state and evidence before acceptance; it does not by itself protect earlier external actions. |
| Progress and recovery | Information, diagnostics, action capabilities, scheduling or trusted fallback enable continued search and repair; rejection alone does not guarantee success. |

A deterministic tool may be unreliable if its specification, implementation or invocation is wrong. A stochastic component can preserve a hard invariant if every admissible behavior respects it. Real constraints must cover the actions/effects they purport to govern, remain valid at execution time, and be justified relative to the trusted base and environment assumptions.

## 2. Candidate mathematical basis

Use the ACR task and transition semantics in [FOUNDATIONS](FOUNDATIONS.md). Let q be a task, K an admissible generator class, E an environment/fault class, A an architecture, and Tr(A,m,q,E) the nonempty set of admissible maximal traces for m in K. Include terminal success, safe failure, resource exhaustion, nondeterminism, externally visible effects and allowed interference.

For a property P of traces, the candidate hard guarantee is

$$
\forall m\in K,\ \forall t\in\operatorname{Tr}(A,m,q,E):\ P(t).
$$

For an observation or result-class map F, a more specific candidate determinacy property is

$$
\forall m,n\in K,\ \forall t\in\operatorname{Tr}(A,m,q,E),\ \forall u\in\operatorname{Tr}(A,n,q,E):\ F(t)=F(u).
$$

Use the second formula only where unique observation/result class is intended and defined for failure as well as success, or explicitly restrict to successful traces while separately assessing the success denominator. It is stronger than mere correctness in tasks with multiple correct outcomes.

### Elementary conditional deductions (not proposed novel theorems)

If every initial state is in S and every enabled transition, including failures and disturbances, maps S into S, induction ensures state membership in S along each finite prefix. Complete mediation and refinement from abstract to implemented effects remain proof obligations. This does not establish stability in the control-theoretic sense or successful completion.

At a fixed semantics and observation level, let T be the baseline set of admitted traces and T' a nonempty subset of T permitted under an added constraint. Every universally true property of T remains true of T'. This elementary preservation statement is conditional on actual set inclusion. A guard that adds transitions, delays actions, changes scheduling or changes observations may require a proved refinement or projection relation instead of simple inclusion. Restriction can strengthen safety and simultaneously destroy reachability or useful progress.

These deductions articulate the principle and overlap with ACH-T1, conventional invariant reasoning and AGS obligations. The research target is not to rediscover them, but to characterize the additional conditions, costs and limits of obtaining nonvacuous, generator-independent assurance in actual agentic architectures.

### Progress and useful determinacy

A constrained system need not find a correct result. A candidate useful guarantee must specify reachability, successful termination or a resource-bounded success probability in addition to acceptance safety. A well-founded progress measure can help only if admissible substantive transitions decrease it, terminal conditions are correct, and execution of decreasing transitions is ensured under an explicit fairness/availability or bounded fallback condition. Endless rejection, abstention, or a generator that never proposes the required action defeats the stronger claim. Use the performance floor and model-sensitivity measures already defined for ACH-H1–H4.

## 3. Research obligations and limits

- **Control and observability:** which properties can be enforced without trusting the model? For observationally indistinguishable states with incompatible safe-action sets, a common observation-based controller may be impossible. Distinguish uncertainty relevant to the property from irrelevant variation.
- **Minimal trusted architecture:** characterize the smallest sufficient enforcement/verification boundary for the declared property and fault class. Check bypass, stale state, interference, mismatched artefacts, incomplete coverage and unavailable tools. Stronger mechanisms may themselves introduce computational or epistemic burdens.
- **Freedom within constraints:** characterize safe but useful reachable behavior, constraint permissiveness, and the tradeoff between coverage, cost and successful progress. More constraints need not improve substantive results; reject-all is a countermodel to useful compensation.
- **Model independence:** identify which safety guarantees survive arbitrary replacement within K, and which liveness, search, or resource guarantees require generator capabilities. Treat empirical comparisons and formal quantification separately.
- **Refinement and adequacy:** validate that the formal property means what is intended; demonstrate that real effects implement the checked transition model. A valid proof of an inadequate specification is not evidence of substantive correctness.

## 4. Physical motivation — analogy, not derivation

The owner’s observation concerns the possibility that the surrounding environment can constrain uncertain dynamics while retaining freedom within allowed directions. The following are preliminary source-backed analogies and comparators, not physical laws of agent cognition.

- **Quantum uncertainty:** the position–momentum relation bounds the joint dispersions of incompatible observables. It does not say that particles at rest are indefinite while moving particles become definite. Motion is not itself a cure for uncertainty; confinement can increase momentum dispersion. Quantum state evolution and measurement behavior must not be conflated with classical stochastic agent outputs.
- **Decoherence and environment-induced superselection:** system–environment interaction suppresses locally observable coherence between certain states and can select effectively classical, robust states [P02]. This does not show that decoherence alone selects a unique actual measurement outcome or that a software validator is a quantum measurement.
- **Quantum Zeno dynamics:** under specified frequent-projection conditions, quantum evolution can be confined to a chosen subspace while nontrivial dynamics persist there [P03]. Repeated measurements do not universally freeze or stabilize a system. Finite-rate measurement, interaction Hamiltonian and inverse Zeno regimes matter [P04]. A monitored or guarded agent trajectory is a structural analogy, not a quantum process or direct transfer theorem.
- **Cybernetics:** Ashby's law of requisite variety constrains regulatory capacity under stated disturbance/outcome assumptions [P05]. It motivates relevant response diversity, not an equal-and-opposite balance between determinism and randomness.

No physical or informational entropy-conservation law for agentic systems is inferred. A quantum-theoretic or thermodynamic extension requires a separately justified physical model, observables, assumptions, potential counterexamples and reviewed authorization.

## 5. Candidate evaluation and prior art

At ACR0, compare ACR-P01 with existing deductive program verification, reference monitors, proof-carrying code, runtime assurance (Simplex), supervisory control, robust and partially observable control, safe learning/shielding, and constraint-based search. In particular shielded learning is a direct algorithmic comparator [P06]; it is much closer to an implemented guarded agent than the quantum analogies.

At ACR1, derive precise property classes, feedback/acceptance contracts, formal obligations, admissible generator and environment classes, and countermodels. ACR2 mechanization and ACR3–ACR6 evaluation, if later approved, should use the existing ACH hypotheses and [ACE-01 design](EXPERIMENT_DESIGN.md) rather than introducing redundant hypothesis IDs. Compare instruction-only, conventional guard/validator, and proposed architecture with a common independent evaluator; match information, budget and task distribution, vary generator identity and allowed disturbance, record actual bypass/violation rates, completion and costs. Include a conventional constrained search/guard as a strong baseline, and a reject-all adverse case. No experiment or implementation is authorized here.

The research question is whether architecturally conditioned determinacy yields useful transferable design conditions or new formal limits beyond these established mechanisms. If existing theory covers the claim, record equivalence or reuse; do not assert originality based on the analogy or the name.

## 6. Cross-track interfaces

- **ACR:** ACR-P01 motivates and organizes existing ACH-T1 and ACH-H1–H4; their statements and statuses are unchanged. It is a principle, not a fifth empirical ACH hypothesis.
- **ASA:** [ASA-H00](https://github.com/Sidrlabs/sres/blob/a76b835bd33fa66e491db9a3062c03bb7e518fa0/research/asa/hypotheses/ASA-H00.md) concerns propagation of information uncertainty into system behavior; [ASA-H03](https://github.com/Sidrlabs/sres/blob/a76b835bd33fa66e491db9a3062c03bb7e518fa0/research/asa/hypotheses/ASA-H03.md) tests architectural compensation via skill, tool and action interfaces. These are complementary candidates, not evidence of ACR-P01. See the [programme-wide hypothesis register](https://github.com/Sidrlabs/sres/blob/a76b835bd33fa66e491db9a3062c03bb7e518fa0/research/hypotheses/REGISTER.md).
- **AGS:** [candidate mathematical foundations](https://github.com/Sidrlabs/sres/blob/e71e410162bc9946f7d821d4b1a375d422c855b8/research/ags/FOUNDATIONS.md) provide general trace-based guarantee terminology, countermodels and distinct proof obligations. A future reviewed interface could establish shared definitions, avoiding duplicated theories and respecting AGS scope.
- **ARM and ATE:** research method integrity and actual tool/permission behavior supply relevant application questions. Engineering may implement accepted mechanisms only when authorized.

These are references to parallel public branches at pinned revisions. No integration, gate advancement or amendment of another track follows from registration.

## Initial source leads

The following bibliographic records/available abstracts or excerpts were consulted during formulation (2026-12-20); further source-level comparison is an ACR0 obligation. No systematic review or complete full-text inspection is claimed.

| ID | Source and stable locator | Scope |
|---|---|---|
| P01 | OpenStax, *University Physics Volume 3*, [§7.2, The Heisenberg Uncertainty Principle](https://openstax.org/books/university-physics-volume-3/pages/7-2-the-heisenberg-uncertainty-principle). | Educational source: position–momentum relation and free-particle/ wave-packet examples. |
| P02 | W. H. Zurek (2003), *Decoherence, einselection, and the quantum origins of the classical*, Rev. Mod. Phys. 75, 715. [DOI](https://doi.org/10.1103/RevModPhys.75.715). | Review abstract: decoherence, environmental selection and effective classicality; conceptual analogy. |
| P03 | P. Facchi and S. Pascazio (2008), *Quantum Zeno dynamics: mathematical and physical aspects*, J. Phys. A 41, 493001. [DOI](https://doi.org/10.1088/1751-8113/41/49/493001). | Review abstract: confined evolution under frequent projections onto a subspace; conceptual analogy. |
| P04 | P. Facchi, H. Nakazato and S. Pascazio (2001), *From the Quantum Zeno to the Inverse Quantum Zeno Effect*, Phys. Rev. Lett. 86, 2699. [DOI](https://doi.org/10.1103/PhysRevLett.86.2699). | Abstract: transition between inhibited and accelerated decay; limitation of the physical analogy. |
| P05 | W. R. Ashby (1956), *An Introduction to Cybernetics*, [ch. 11, Requisite Variety](https://ashby.info/Ashby-Introduction-to-Cybernetics.pdf), §§11/5–11/11. | Original text excerpt: limits to regulation under explicit assumptions. |
| P06 | M. Alshiekh, R. Bloem, R. Ehlers, B. Könighofer, S. Niekum and U. Topcu (2018), *Safe Reinforcement Learning via Shielding*, AAAI-18, [paper](https://cdn.aaai.org/ojs/11797/11797-13-15325-1-2-20201228.pdf), [preprint](https://arxiv.org/abs/1708.08611). | Abstract/introduction: enforcing a temporal safety specification with a shield; direct computational comparator, scope and convergence assumptions to review. |
| P07 | G. C. Necula (1997), *Proof-Carrying Code*, POPL '97, [paper](https://personal.utdallas.edu/~hamlen/Papers/necula97proofcarrying.pdf). | Initial prior-art lead from existing ASA source register: untrusted producer, independent proof validator and policy. |
| P08 | J. T. Slagel et al. (2024), *A Formal Verification Framework for Runtime Assurance*, [NASA NTRS 20240006522](https://ntrs.nasa.gov/citations/20240006522). | Initial prior-art lead from ASA source register: trusted fallback, runtime intervention and relevant assumptions. |

Sources P01–P06 are preliminary literature motivation from this discussion; P07–P08 are inherited leads to review. Specific theorem assumptions and functional equivalence with this proposal are unresolved.
