# ALG — initial problem register

Status: owner-prioritized questions, not findings. Priority denotes the order of documentary consideration, not permission to execute a research campaign or an expectation of a solution.

## ALG-P001 — Polynomial-time integer factorization

Priority: foundational, first agenda item.

Mathematical question: does integer factorization admit a deterministic classical algorithm whose running time is polynomial in the bit length of its input? Distinguish deterministic, randomized, quantum, worst-case and expected-time statements. Factorization is a function/search problem, so avoid equating its formulation directly with membership in a decision class without specifying the relationship.

Status: registered as an open question, to be checked against primary literature during ALG0. No solution asserted.

Initial deliverable: a non-operational statement of the mathematical question, its established complexity-theoretic context and limitations of current knowledge, with source-backed distinctions between theorem, conjecture and open question. Do not initiate a search for a cryptographic breaking algorithm, implementation, acceleration or operational application. The question has security-sensitive implications and is not an execution task in this charter.

## ALG-P002 — P versus BQP

Priority: foundational, second agenda item.

Mathematical question: is P = BQP, or is the inclusion strict? P and BQP are classes of decision problems, with deterministic polynomial time and bounded-error quantum polynomial time respectively. The proposed equality is a conjectural position, not a premise. Distinguish truth of the equality from provability relative to a specified axiom system; independence is itself a separate claim requiring evidence.

Status: registered as an open question, to be checked against primary literature during ALG0. No solution asserted.

Initial deliverable: exact definitions and scope of the question, established class relationships, relevant distinctions and limitations, with primary sources. Do not infer the equality from a result about a single problem. Restricted-model equivalences or separations do not settle unrestricted class equality. Keep this stage at the level of mathematical foundations, not an operational method for defeating cryptographic systems.

## ALG-P003 — Benign algorithm discovery calibration

Priority: first candidate for executable work after AMD gates and explicit approval.

Candidate task family: finite graph reachability or recurrence computation on public synthetic instances. Study, compare and verify known approaches; formulate a bounded improvement/discovery question only after the baseline, computation model, resource budget and validation protocol are fixed. No experiment or selection of a specific benchmark is approved by this register.

## Status convention

Registered / scoped / proposed / approved / under review / supported within stated scope / refuted / deferred. An open problem can remain registered indefinitely; no stage requires resolving it. Record negative results and do not treat a failure to prove a conjecture as its refutation.
