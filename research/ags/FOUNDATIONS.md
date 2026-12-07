# AGS — candidate mathematical foundations

Status: proposed exploratory model and proof obligations; not a frozen specification, mechanized theory or verified guarantee. Review alternatives and prior art before adopting any formalism.

## 1. A system and its properties

Let a task instance be q, an environment class E, a system configuration S, a specification C, and a trusted base K. The model S may include generator(s), architecture, tools, protocol, memory, verification/acceptance mechanism, scheduler, human interfaces and environment interaction. Let Tr(S,q,E,K) denote the admissible maximal execution traces under stated assumptions. Explicitly define finite/infinite traces, initial states, nondeterminism, failure, external actions, fairness and resource limits.

A deterministic guarantee of a trace property phi is the proposition:

    Guarantee(S,q,E,K,phi) := forall t in Tr(S,q,E,K), phi(t).

This is semantic notation, not an implementation or a universal guarantee. A guarantee statement must specify the quantified task domain, assumptions, adversary/fault model, property, scope, trusted base, evidence and failure behavior. Require nonempty admissible behaviors and check assumptions for satisfiability; otherwise universal statements may be vacuous.

For an acceptance event Accept(t,k,r) at step k for result r, define a task-relative predicate Correct(q,r). A candidate result-soundness property is:

    forall t in Tr(S,q,E,K), forall k,r,
        Accept(t,k,r) -> Correct(q,r).

Correct may depend on an immutable or explicitly versioned task/environment state; use Correct(q,state_at(t,k),r) where required. A predicate that is impossible to evaluate is not thereby an enforceable acceptance mechanism.

## 2. Separate proof obligations

- AGS-PO01 Result soundness: every relevant acceptance event satisfies the specification.
- AGS-PO02 Execution safety: no reachable transition or external effect violates the defined safety invariant.
- AGS-PO03 Reachability: at least one admissible trace reaches a correct accepted result for the specified solvable task.
- AGS-PO04 Progress and termination: every trace under explicit fairness and environment conditions reaches its specified terminal or progress outcome; distinguish successful termination from safe failure.
- AGS-PO05 Resource-bounded success: specify whether a bound applies to every admissible trace, some trace, or a probability measure over traces; define tokens, time, memory and other costs independently.
- AGS-PO06 Specification adequacy: justify why formal correctness represents the intended task; formal proof alone cannot establish adequacy in an open empirical domain.
- AGS-PO07 Composition and preservation: define interfaces, assumptions, interference, refinement and allowed transformations before deriving system guarantees.
- AGS-PO08 Evidence integrity: relate formal model, actual code/configuration, execution evidence and acceptance event without unverifiable gaps.

The obligations are independent research candidates; no implication between them is assumed without proof.

## 3. Conditional acceptance lemma (candidate proof exercise)

Let Verify(q,r,w) be a verification predicate over result and witness, with the assumed soundness condition:

    forall q,r,w, Verify(q,r,w) -> Correct(q,r).

Assume every acceptance event is mediated by the verifier, the accepted r and q are exactly the checked values, and acceptance requires an actual successful verification witness. In a model where those conditions are formalized, derive result soundness by implication composition.

This is a deliberately elementary candidate lemma, not a novel theorem or guarantee for a real agent. The hard obligations are verifier soundness, specification adequacy, complete mediation, binding checked values to accepted artefacts, integrity of the trusted base, and refinement from the abstract model to the actual system. An independent reviewer must challenge these assumptions. A compromised verifier, bypassed gate, stale proof or task mismatch defeats the intended guarantee.

## 4. Countermodels to require

- Reject-all: no invalid acceptance is possible, but no task succeeds.
- Accept-all: completion may be immediate, but correctness is not ensured.
- Correct-output/unsafe-trace: the output meets its contract while an intermediate action violates safety.
- Wrong specification: the verified property holds but the intended task is not satisfied.
- Check-then-change: a verified artefact is altered before acceptance; binding/immutability is missing.
- Local-to-global failure: individually correct components interfere through shared state or mismatched assumptions.
- Reconfiguration failure: a tool/model/environment change invalidates an assumption or bypasses an enforced contract.
- Empty trace set or impossible premise: a universal implication holds vacuously.

Construct exact formal countermodels during the reviewed formalization stage; the list is conceptual.

## 5. Probabilistic claims and limits

For a declared probability space over tasks, generator randomness, environment and scheduler where applicable, a candidate reliability statement is Pr[success within budget] >= 1-epsilon. Specify whether the claim is per task, population-level, conditional on assumptions, worst-case over environments or distributional. A conditional error probability among accepted outputs is undefined when acceptance has probability zero, and can conceal poor completion coverage. Report acceptance, success, unsafe action and failure probabilities separately.

Statistical estimates, confidence intervals, calibration and observed pass rates do not establish universal safety. A probabilistic theorem depends on its distributional and independence assumptions. Distribution shift requires explicit reconsideration.

Investigate computability, complexity, expressiveness, observability and resource limits only for precisely specified classes. Do not infer a universal impossibility from undecidability of arbitrary program properties, or infer guaranteed success from a sound verifier. Restricted decidable fragments, bounded state models and proof-carrying approaches may provide meaningful guarantees.

## 6. Proof/evidence ledger

For each guarantee record: ID, version, formal statement, property class, task domain, assumptions, trusted base, dependencies, semantic scope, countermodels, proof status, exact verification command/output where applicable, implementation relation, empirical evidence and residual limitations. Separate conjecture, paper proof, machine-checked theorem, verified implementation property and empirical estimate. Record inconsistent assumptions and vacuity checks. Mechanization in Rocq is a candidate method, not mandatory for every empirical property.

No mechanized proof or experiment has been performed in this initial document.
