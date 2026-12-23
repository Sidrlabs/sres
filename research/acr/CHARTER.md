# Architectural Compensation Research (ACR)

Status: owner-approved direction (2026-12-02); proposed charter, not accepted scientific results. ACR is a working name, not a priority claim. ACH denotes the Architectural Compensation Hypothesis, not the programme.

Source: `research/acr/CHARTER.md` at commit `0f3bf8c2bb31f9534c1c9147d6c1b2431b3db5eb`, entered with small edits by CON-01.6, part C. Entry changes no status. "§" and "principle" refer to [FOUNDATIONS.md](../../FOUNDATIONS.md).

## Problems and goals

FP3, partly FP1, FP4 and FP5. SG2 and SG8, partly SG3 and SG10.

## Object and objective
Study whether, how, and at what total cost an agentic research architecture can reduce dependence on the choice of intellectual model while preserving substantive correctness and successful completion. Distinguish safety (no invalid acceptance), reachability, liveness, resilience, interchangeability, and efficiency. The research episode, not the model alone, is the unit of analysis.

Author's motivating idea: construct environments, architectures, premises and protocols that enable different models to obtain correct results, detect and localize mistakes, and repair them. Transfer of guarantees from model to system is a question, not a universal theorem.

## Candidate architectural principle

ACR-P01 — Architecturally Conditioned Determinacy ([ACR-P01.md](ACR-P01.md)) records the proposed distinction between uncertainty of components and determinacy of system properties under independently enforced environmental constraints. It motivates the existing ACH research questions and cross-track interfaces with ASA and AGS; it is not an accepted law or a new execution gate.

## Questions
- ACR-Q01: Which safety properties are invariant under replacement of a generator, given an independently enforced acceptance contract and explicit trusted base?
- ACR-Q02: What interface capabilities, information access and search support are necessary or sufficient for progress and successful termination?
- ACR-Q03: Under what task, model, feedback and budget conditions does architecture reduce model sensitivity without reducing substantive performance?
- ACR-Q04: Which error-detection, localization and recovery mechanisms actually improve trajectories, and which merely filter outputs?
- ACR-Q05: What cost, information, computability and complexity limits constrain compensation?
- ACR-Q06: Can verified progress and open obligations survive model replacement without hidden state or semantic loss?
- ACR-Q07: How do effects transfer across task families, hosts, model versions, and resource constraints?

## Independence and interfaces
ACR is a fourth parallel research direction in SRES. ARM studies research methods; ASA studies skill assurance and repair; Engineering translates accepted findings into implementations. ACR studies architecture/model interaction and its limits. AGS develops the general semantics and limits of guarantees; ACR cites and specializes them for model replacement and resource constraints, and tests compensation empirically. It may exchange evidence with those programmes but cannot accept their gates, alter their contracts, or require their completion. LSM Research and Agentica are independent potential collaborators, not proof of ACR or prerequisites. Internal project material requires case-specific access and disclosure authorization.

## Governance
Use SRES research workflow and author/reviewer/owner separation. Freeze specifications and evaluation criteria independently of the generator; preserve contrary evidence. No implementation, experiment expenditure, external publication of case evidence, changes to other tracks, or gate advancement is authorized by this charter alone. Report assumptions, trusted computing base, resource accounting, conflicts, and unresolved objections. Null and negative results are valid. Owner approval is required for each gate.

[ACR-P01.md](ACR-P01.md), [FOUNDATIONS.md](FOUNDATIONS.md), [ROADMAP.md](ROADMAP.md), [R0_BRIEF.md](R0_BRIEF.md), [EXPERIMENT_DESIGN.md](EXPERIMENT_DESIGN.md) and [DECISIONS.md](DECISIONS.md) are candidate drafts, entered unchanged from the source commit (SRES-D055). Entry changes no status and authorizes no work. Where they differ from this charter, the charter governs.
