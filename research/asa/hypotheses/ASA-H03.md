# ASA-H03 — Architectural compensation of consequential agent uncertainty

- Version: 0.1 (2026-12-20)
- Type: conditional formal / empirical research hypothesis
- Scientific status: proposed
- Parent hypothesis: [ASA-H00](ASA-H00.md) (unifying research hypothesis; this record retains independent evaluation)
- Governance status: registered for owner and reviewer consideration; execution not authorized
- Origin: owner discussion on why agents should not be left without deterministic tools; AI-assisted formulation
- Dependencies: [ASA-H02](ASA-H02.md), [shared definitions](README.md), S04/S08–S10 in [sources](SOURCES.md); ACH-T1, ACH-H1/H2, AGS-PO01/02/03/07, ASA-Q02/Q03
- Evidence: elementary conditional arguments and existing assurance approaches; no ASA implementation or validated generalization

## Hypothesis

For a declared class of agent-controlled tasks requiring hard safety or acceptance invariants, in which admissible untrusted generators may propose actions that violate those invariants, an architecture that admits actions without adequate invariant enforcement cannot guarantee preservation for the entire generator class. Complete mediation by a sound, independently justified assurance mechanism can make preservation independent of generator choice within that class, subject to its environment, timing, integrity, capability and specification assumptions.

The empirical extension is that a concrete guarded architecture can reduce violations or false acceptance under model substitution or uncertain input while meeting a predeclared nontrivial completion floor and resource budget relative to unguarded and ordinary review-based baselines.

## Candidate proof obligations

Let S be the safe state set, A(x) admissible actions at state x, W(x,u) allowed disturbances and f the complete transition relation. In a precise finite or hybrid model, require each initial state to lie in S, and require every enabled transition, including failure, timeout, fallback and interference, to preserve S:

$$
\forall x\in S,\ \forall u\in A(x),\ \forall w\in W(x,u):\ f(x,u,w)\in S.
$$

If these assumptions hold and all actual effects follow these transitions, induction gives safety over finite traces. If a reachable state admits a violating action, an admissible generator can select it, and an admissible successor falls outside S, then a universal safety claim over that generator/environment class fails. This necessity argument is relative to that model and quantification; it does not require every component of the assurance mechanism to be deterministic.

For acceptance, require checked result/task/evidence identity, soundness of the acceptance predicate, complete mediation, integrity of the trusted base and binding of verification to actual effects. Separate result correctness from execution safety, progress, completion, cost and specification adequacy. The argument is elementary, consistent with ACH-T1 and AGS's candidate proof obligations; it is not proposed as a new theorem or proof of a deployed system.

## Tools and possible mechanisms

Deterministic, independently specified checkers, formal proof kernels, constraint validators, resource/permission controls and state-machine guards are natural candidates for dependable boundaries. Mere access to a calculator, a checker or a skill does not establish enforcement, correctness or coverage. A non-deterministic system can also be safe if all its admissible decisions preserve the invariant; a probabilistic checker may justify a bounded-error guarantee, not an unconditional hard guarantee unless stronger conditions apply. A trusted controller can consist of more than software tools. A deterministic generator can violate an invariant.

Runtime assurance, proof-carrying code and robust control are relevant prior art (S08–S10). The intended research target is whether agent skill/tool interfaces and assurance architecture supply effective, observable, composable protection at justified cost; novelty remains open.

## Proposed tests

Begin with a reviewed model of a bounded skill or synthetic task with a versioned invariant and independent oracle. Baselines: unconstrained agent, instruction-only constraints, post-hoc review, conventional enforced checker/guard; proposed treatment: complete mediation, fail-closed behavior, independently bound evidence and safe fallback or recovery. Match accessible information, effort and hardware, and vary generator identity, input noise, tool availability and benign disturbances. Test bypass, stale/mismatched artifact, false checker result, invalid specification, interference, irreversible-effect abstraction and unavailable fallback. Measure false acceptance, unsafe effects, bypass coverage, correct completion per attempted task, reachability, recovery and total cost; reject-all is an explicit adverse baseline.

## Disconfirmation and limits

A reachable bypass or counterexample within the assumed model refutes the applicable hard claim; an unchecked refinement or false premise blocks transfer to implementation rather than proving safety. If independent enforcement yields no meaningful safety benefit or fails the completion/cost floor relative to a conventional guard, reject or narrow the empirical claim. Do not equate fewer unsafe accepted outputs with improved success. Where all admissible effects are inherently safe, compensating machinery is unnecessary. No universal requirement of deterministic tools for every possible agent, no general model-independence of success, and no stage or deployment authorization are asserted.
