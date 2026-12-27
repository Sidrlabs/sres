# A scientific operating system for SRES

**Engineering concept for [SG10 and SG11](../../FOUNDATIONS.md#6-strategic-goals).** The purpose is to help
people use AI to investigate the world. People direct the inquiry and decide what the evidence warrants.
AI agents play a central role in proposing hypotheses, planning tests, computing results and seeking
counterexamples. The operating system gives agents access to instruments and data within
[deterministic boundaries](../../research/ags/ENGINEERING-PRINCIPLE.md).

## From the object of inquiry to a change in the system

**Guiding idea.** Knowledge grows through inquiry directed at an object. A question directs attention
to a feature of that object. What the investigator finds can correct an earlier representation and reveal
a new question. In this way the system can change itself as a consequence of learning about the object.

The object may be a physical phenomenon, a mathematical structure or a process. When the system itself
is under study, specify which behavior is being investigated and how to check it independently.

1. **Investigate the object.** Record the question, the object or its representation, the method and
   what observation, proof or counterexample would bear on the question.
2. **Establish what was learned.** Keep the agent's proposed claim, evidence and objections together.
   Record the independent check, human decision, scope and limits. Retain negative findings.
3. **Change how the system works.** A finding can lead the system to revise a method, select a different
   tool or enforce a new condition. Identify the evidence for the change and the guarantees it could affect.
   Apply it only within existing authority and after checking preservation across the update.
4. **Return to the object.** Compare old and new behavior on fresh cases, including failures. Record
   gains, losses and questions that the change makes it possible to ask. A revision can itself be mistaken.

This connects [FP10 on knowledge and FP12 on self-improvement](../../FOUNDATIONS.md#5-fundamental-problems).
A finding about the object and a claim that the resulting system works better require separate evidence.

## Worked example — a counterexample changes the next inquiry

A researcher asks whether every nonempty finite simple undirected graph in which each vertex has two
neighbors is a single cycle. An agent constructs two disjoint triangles. Every vertex has two neighbors, yet no
path joins the triangles. This refutes the claim and suggests asking what follows if the graph is connected.

After independent checking and human acceptance, the system can change how it handles future graphs of
this kind. Before searching for a cycle through every vertex, it checks connectedness. If the graph is
disconnected, it can return a partition into two nonempty sets with no edge between them. This gives
the researcher a checkable reason to stop that search. The revised conjecture still needs its own proof.

**What must remain true during the change?** An agent cannot alter the question under review. Every accepted
proof must have a successful independent check and an authorized human decision covering the same theorem,
proof and checking conditions.

| Event | What the operating system must enforce |
|---|---|
| An agent tries to add a connectedness premise to the original statement. | Keep the original statement and its refutation. Store the revised question separately. |
| The system installs the new procedure while prior work is pending. | Record the version change. Recheck affected pending requests before they take effect. |
| Two agents submit different proofs for the revised question. | Evaluate each candidate on its own evidence. Both can qualify. |
| A proof changes after review, or a restart leaves a check unconfirmed. | Keep the candidate pending until the exact versions have a confirmed check and approval. |

The design assumes the system controls all writes to protected records, isolates the checker from the
proposing agent, authenticates decisions and can check and commit versions in one indivisible operation.

**Proposed tests.** Replace an approved proof file with another at the same path before acceptance.
Accepting the replacement on earlier evidence would refute the guarantee. Also check that a valid, approved
proof can reach acceptance. To evaluate the revised procedure, compare it with the old one on new connected
and disconnected graphs. Count unnecessary searches, missed cycles and the cost of checking.

## How the projects fit together

| Project | Proposed role |
|---|---|
| SRES | Set the scientific questions, methods and required properties. Evaluate results, failures and limits. |
| LSM Research | Develop the theory of intellectual operations, the acquisition of knowledge and its formal representation. |
| Agentica | Develop the scientific operating system and the mechanisms that govern agent actions and system changes. |
| SidrOS | Develop a separate implementation in a general intelligent operating environment. |

Common tasks and observable properties allow comparison across implementations. Each needs its own evidence.
The projects retain their own decisions, including [access and disclosure](../../VISION.md#candidate-pilot-projects).
This concept sets no implementation milestone and reports no experiments or verified system.
