# ACR — candidate mathematical foundations

Status: exploratory mathematical proposal. No new theorem has been mechanically checked; no empirical hypothesis is established.

## 1. System and contract
For task x with independently fixed specification Sigma(x), model M, environment E, architecture A, protocol P and verifier V, set H=(E,A,P,V). A research state includes evidence, hypotheses, artifacts, open obligations, provenance, and remaining resources. A model proposes actions conditional on observable state/history; H governs admissible transitions, including rejection, recovery, or resource exhaustion. A terminal outcome is success only when the substantive contract is satisfied and acceptance criteria are met; rejection, abstention, timeout, and crash remain distinct.

Fix task population D, model class K, common final evaluator, and resource accounting before comparisons. Let Q_b(M,H) be the probability of correct, accepted, complete success within budget b over D and declared run randomness. Let D_b(H)=sup_{M,N in K}|Q_b(M,H)-Q_b(N,H)| and L_b(H)=inf_{M in K}Q_b(M,H). Candidate (epsilon,alpha)-independence means D_b(H)<=epsilon and L_b(H)>=alpha. Zero spread at zero success is not compensation. Distinguish interface, acceptance, reachability and resource independence. A budget b can be a scalar under a specified accounting rule; vector budgets require componentwise constraints or a Pareto frontier, not a scalar ratio without justification.

## 2. Claims register
| ID | Type | Statement / obligation | Status |
|---|---|---|---|
| ACH-T1 | conditional deduction | If Verify_Sigma(y,c) implies Correct_Sigma(y), and Accept(y,c) implies Verify_Sigma(y,c), then Accept implies Correct for every generator whose actions cannot bypass those premises. | elementary paper argument; enforcement and verifier soundness are separate obligations |
| ACH-H1 | empirical | For a predeclared task/model class and comparable budgets, H1 reduces model sensitivity relative to H0 while improving weak-model success and maintaining a performance floor. | proposed |
| ACH-H2 | empirical | Diagnostic feedback and recovery improve independently adjudicated repair success, not just rejection rate, within declared budgets. | proposed |
| ACH-H3 | empirical | Compensation can be achieved at acceptable total resource cost on a nontrivial task class. | proposed |
| ACH-H4 | formal/empirical | A versioned state contract and enforced transition invariants can preserve verified progress under model replacement, with measured continuity and recovery performance. | proposed |

## 3. Preliminary deductions and obligations
T1 follows by composition of implications; it neither proves verifier soundness nor spec adequacy, completeness, or success. Include specification, execution gate, verifier, storage integrity and dependencies in the trusted base. A model may be untrusted for safety while required to satisfy a capability contract for liveness.

If, conditional on every reachable nonterminal history, the probability of success next iteration is at least p>0, then Pr(tau>n)<=(1-p)^n and E[tau]<=1/p. This is a standard tail bound; obtaining p for a real architecture is an open obligation. No independence of trials is required. A well-founded rank can bound substantive progress steps only with proof of preservation, strict descent, eventual execution of a descent step, and a correct terminal condition. Rejections or retries need their own liveness assumptions.

If certificates/candidates can be effectively enumerated, verification is total decidable, and some pair is accepted, exhaustive enumeration eventually succeeds. This does not bound cost, solve undecidable tasks, or establish completeness of the verifier. A model may act as a search heuristic; architecture can itself contain substantial intelligence, prior computation or human knowledge. Account for it separately.

## 4. Countermodels and adverse cases
C01: the generator never proposes a necessary action and the environment cannot generate it.
C02: observationally indistinguishable worlds have disjoint acceptable action sets; no observation-only policy guarantees success in both.
C03: universal total decision of the halting problem is impossible for a computable system.
C04: uniform hidden n-bit target with equality-only feedback requires (2^n+1)/2 expected distinct queries in exhaustive search.
C05: a valid proof of a wrong formalization is not a valid solution of the intended scientific problem.
C06: different reviewers share systematic errors; agreement is not an oracle.
C07: added checking consumes budget or blocks useful progress; architecture improvement is not monotone in number of components.
C08: zero false acceptance by rejecting all outcomes, or smaller model gap from degrading the strong model.
C09: oracle leakage, solution-rich scaffolding or hidden stronger-model assistance produces apparent compensation by transferring work.
C10: state handoff preserves files but loses semantics, unrecorded assumptions or pending obligations.

## 5. Candidate invariants
Fixed specification/version; fail-closed acceptance; evidence provenance; explicit assumptions and open obligations; role and permission separation; recoverable committed state; portable state schema; negative-result retention; resource bounds; separate evaluation. For each invariant provide its state predicate, transition preservation obligation, threat assumptions, enforcement mechanism, and bypass tests. Instructions alone are not enforcement. No claim that rollback is always feasible, e.g. irreversible external effects.

## 6. Open proof targets
Define admissible model class and observational/operational equivalence; specify transition semantics and acceptance boundary; characterize controllable reachability and fairness; prove bounded guarantees in explicit finite profiles; develop information/search lower bounds; characterize replacement preserving invariants, including failures; separate semantic adequacy from proof checking. Mechanization may be proposed after prior-art and scope review. Do not assume these are new results.

## 7. Related candidate principle

[ACR-P01 — Architecturally Conditioned Determinacy](ACR-P01.md) develops the system/property-relative interpretation of determinacy, conditional trace restriction, and constraints on the transfer of guarantees from components to the environment. It explicitly relates safety to, but does not equate it with, progress and successful completion. ACH-T1 and ACH-H1–H4 retain their existing statements and independent validation requirements.
