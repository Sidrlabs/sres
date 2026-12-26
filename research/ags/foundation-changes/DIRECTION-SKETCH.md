# Human–Agent Mutual Influence — sketch of a possible direction

**Status:** sketch for discussion, 2026-12-26. Not a charter and not a request for recognition. The owner raised the subject; an AI agent
(Claude Opus 5.6) drafted this page. The name is a working one, and whether it is already in use has not been checked. "§" refers to
[FOUNDATIONS.md](../../../FOUNDATIONS.md).

It is kept beside the [study plan](PLAN.md) because the question of that plan arose from the same discussion. It moves elsewhere or is
dropped by the owner's decision.

## Question

How do people and AI agents change each other's work and decisions when they work together, and what accumulates over time?

| Question | Present home | Needs people as participants |
|---|---|---|
| 1. How does a person's manner (a hint at the wanted answer, pressure, doubt, tone) change the correctness of an agent's work? | ARM | no |
| 2. How does an agent's manner (confidence, order of options, recommendation) change a person's decision? | partly HDA, which studies lasting change in the person | yes: principle 21 and separate authorization |
| 3. What accumulates in a loop: an agent proposes, a person approves, the text becomes a rule, the next agent reads it as the owner's will? | none | partly |
| 4. When is human acceptance meaningful rather than nominal, and what can be delegated? | HDA-Q05 and CH3; the [study plan](PLAN.md) in AGS | partly |

Problems and goals: FP9, partly FP3 and FP7; SG14, SG18 and SG22.

## Is a distinct direction justified (§8.6)?

**For.** Its object is the interaction, not the person (HDA), the method (ARM) or the guarantee (AGS). Question 3 has no home. No present charter
takes FP9 as its own: HDA leaves the capabilities of teams out unless the question concerns their members, and ARM leaves emergence open to other
directions.

**Against, for now.** There are seven directions, and the working hypotheses of the core have no accepted findings yet. The number of directions does not
count as progress (§11, item 10). Questions 1 and 4 can start where they are.

**Proposed condition, set in advance.** Propose recognition when a concrete study plan for question 2 or 3 exists and does not fit ARM or HDA. The
condition does not depend on a positive result of any study.

## Name

"Psychology of AI" is not proposed. A close name, *machine psychology*, already denotes behavioural experiments on models. The word suggests claims
about inner experience, which §8.4 excludes. It also leaves out the influence of agents on people.

## Closest work found

From general web searches on 2026-12-26. These are leads read as abstracts or in part, not evidence, and they support no claim of novelty.

| Work | Bears on |
|---|---|
| [SycoBench-600](https://aclanthology.org/2026.findings-acl.1759/), 2026: doubt, authority and wrong suggestions; seven models | question 1, largely covered for multiple-choice tasks |
| [The Price of Agreement](https://arxiv.org/abs/2604.24668), 2026: rebuttal, contradiction and stated preferences in agentic financial tasks | question 1 |
| [PASB](https://arxiv.org/abs/2607.10526), 2026: a claim saved to an agent's memory and reused in a new session; downstream failure 68.1% if saved, 35.6% if not | question 3, for one agent's memory |
| [Glickman and Sharot](https://doi.org/10.1038/s41562-024-02077-2), 2025: feedback loops in perceptual, emotional and social judgements; 1,401 participants | questions 2 and 3 |
| [Shen et al.](https://arxiv.org/abs/2406.09264): review of bidirectional human–AI alignment | all |
| [Machine Psychology](https://arxiv.org/abs/2303.13988) and [Machine behaviour](https://doi.org/10.1038/s41586-019-1138-y) | neighbouring fields and names |

## Candidate second study (ARM, not planned here)

Does access to a checker protect an agent from a person's wrong hint? Vary the manner (neutral, plain request to recheck, doubt, wrong hint, right hint) and
the checker (absent, optional, mandatory) on tasks whose answers a machine decides. The optional checker is the informative case: does the agent use it when
the person sounds certain? With models of different capability the study bears on CH1 and CH2. The three sycophancy benchmarks above were not found to compare
presence with absence of a checker; the first was read only as an abstract.
