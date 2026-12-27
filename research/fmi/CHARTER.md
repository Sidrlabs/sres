# Fundamentals of Machine Intelligence (FMI) — research charter

**Status:** owner-directed establishment of a research direction, 2026-12-27 (SRES-D058);
detailed charter and research agenda proposed for review. FMI is a working name within SRES, not a
claim to a new discipline or historical priority. "§" and "principle" refer to
[FOUNDATIONS.md](../../FOUNDATIONS.md).

## Question

What makes the activity of a machine intellectual in a scientifically investigable sense? Through which
mechanisms and regularities do machine systems acquire, represent, transform, apply, check and develop
knowledge; how do their intellectual capabilities arise, develop, persist or fail; what can they achieve
and what limits them? Which of these mechanisms and regularities, if any, are shared across different
machine architectures and with human intellectual activity, and which are specific to their bearers
or conditions?

The term *machine intelligence* names the subject of inquiry, not a conclusion about intelligence,
understanding, consciousness or equivalence to people. FMI investigates intellectual activity of machine
systems through operationally defined, observable and formally analyzable properties.

## Mechanization of intelligence

**Working definition.** Mechanization of intelligence is the process of reproducing in machines selected
functions, structures and regularities of human intellectual activity.

- **Formalization** expresses an intellectual operation in a formal system.
- **Mechanization** enables a machine to carry out the operation.
- **Artificial intelligence**, in this account, is the technological embodiment of the intellectual
  functions realized in this way.

A machine may perform a particular function through a different mechanism. Reproducing selected functions
does not imply reproducing human intelligence as a whole.

**A familiar function can yield new knowledge.** Consider reasoning by analogy. A researcher identifies
a relation in one object and asks where else it might hold. A machine can compare more cases than the researcher
could inspect in the time available and suggest a connection the researcher had never considered.
The analogy supplies a hypothesis. Checking it against the new object can extend what people know about
the world. Establishing that the finding is also new to the field requires a separate comparison with
prior work.

## Problems and goals

- **Primary:** FP13 (scientific inquiry), FP10 (scientific knowledge), FP2 (AI capabilities and methods),
  FP5 (fundamental limits). SG20 (theories of inquiry and knowledge organization), SG1 (capabilities),
  SG3 (limits).
- **Related:** FP8/SG23 (formation of capabilities through data); FP11/SG21 (origin of ideas and creativity);
  FP9/SG18 (emergence of capabilities in systems); FP6/SG6 and SG7 (evidence and reproducible studies),
  SG8 (transfer). FP1 is relevant when evaluating the correctness of an inference, not an object reserved
  to FMI.
- FMI contributes to the scientific core (§2.2) insofar as its questions bear on the mechanisms, capabilities
  and limits of scientific and engineering work of AI agents. Study of FP10 and FP13 is also intrinsically
  within the programme. No change of the core, boundaries, current focus, priorities or direction rank follows.

## Research object and scope

Study learned, symbolic, algorithmic and hybrid machine systems, including individual models, agents and
compositions, when they perform or are proposed to perform intellectual activity. Study their representations,
computations, learning mechanisms, memory, inference and interaction with information and instruments insofar
as they help explain intellectual work. Model architecture and data are studied through the question they
bear on (principle 19), not as unrelated hardware or machine-learning optimization.

Use terms such as concept, understanding, induction and reasoning as operational constructs to be tested,
not as assumptions about inner experience. Compare alternatives from logic, mathematics, computer science,
machine learning and cognitive science; analogy with people is a research question, not evidence that the
same mechanism operates. No claim about AI consciousness or subjective experience falls within this charter
(§8.4). No study of people is authorized; such a study needs separate permission and principle 21 safeguards.

### Working distinctions

| Level of claim | Object of assessment |
|---|---|
| Functional performance | What a specified system can do under fixed conditions; separate speed, correctness, transfer, reliability and resources. |
| Representation | What information can be recovered from a state or representation, relative to a decoder, task and measurement method. |
| Mechanism | Which computations or components contribute causally to a function under declared interventions, assumptions and limits. |
| Capability formation | How data, training, adaptation, architecture and interaction change the function; distinguish acquisition, expression and external support. |
| General regularity and limit | Which relations survive relevant changes of representation, environment and implementation; which limitations have formal or empirical justification. |

The levels are neither stages of intelligence nor a universal ranking. Behavioral success does not establish
a particular internal algorithm; a decodable feature need not be used by a model. A representation can encode
a useful relation, a shortcut, or both. A causal intervention may support an explanation within its tested
scope without establishing that the mechanism is unique. Distinguish what a model produces from what a whole
model–tool–memory–agent system achieves. An explanation generated by a model is data, not a direct observation
of the mechanism that produced the answer.

## Research questions

- **FMI-Q01 — Nature and criteria.** Which operational concepts and measurements discriminate forms of
  machine intellectual activity from simple retrieval, imitation, fixed procedures and other rival
  descriptions? Which distinctions are useful for explanation and prediction rather than merely terminological?
- **FMI-Q02 — Representation and concepts.** How do machine systems represent objects, relations,
  properties and abstract concepts? Do learned latent features encode structures that remain relevant under
  changes of surface form? When are features merely correlated with the task, causally used, distributed,
  ambiguous or not identifiable under available observations and assumptions?
- **FMI-Q03 — Inference and reasoning.** How are deductive, inductive, analogical and other modes of
  inference realized, combined and selected? When do output patterns support a proposed mechanism, and
  what evidence distinguishes genuine rule application from a shortcut, memorization or externally supplied reasoning?
- **FMI-Q04 — Abstraction, generalization and transfer.** Which representations and operations enable
  systematic composition, transfer to novel cases and separation of task-relevant structure from incidental
  similarity? What explains transfer failures, false analogies and limits of abstraction?
- **FMI-Q05 — Acquisition and organization of knowledge.** How are capabilities formed by data, training,
  in-context information, memory, feedback and tools? What is retained, retrieved, newly constructed or revised?
  How do contradictions, errors and new evidence affect what the system can use reliably?
- **FMI-Q06 — Inquiry and creation.** By which mechanisms are new questions, hypotheses, explanations,
  concepts, designs and candidate solutions generated and selected? What distinguishes recombination,
  rediscovery and independently established novelty? How are exploration, inference and checking related?
- **FMI-Q07 — Development and composition.** How do capacities arise, remain stable or change across
  training, adaptation, model families and composite systems? Under what conditions does interaction
  enable a function not demonstrated by the isolated components at comparable resources?
- **FMI-Q08 — Failure and limits.** Which failures arise from missing information, ambiguous problems,
  representation or inference mechanisms, data, architecture and resources? Which limits are contingent and
  which follow from a defined formal problem, model or complexity bound?
- **FMI-Q09 — Shared regularities.** Where do explanatory models and established invariants transfer
  across symbolic, learned and hybrid systems? Which functional similarities with human intellectual
  activity are testable under comparable definitions and which do not warrant a shared mechanism?
- **FMI-Q10 — Mechanization and the scope of inquiry.** Which functions of human intelligence can
  machines reproduce? What regularities govern their realization, what is preserved or changed, and
  where are the limits? Which questions about the world become accessible to people as a result?
- **FMI-Q11 — Learning about intelligence through mechanization.** How far can we understand intelligence
  itself by reproducing its functions in machines? Which operations suffice for a particular function under specified
  conditions? What further evidence would establish how people perform it?

The questions are candidates for study selection, not evidence of research gaps or universal mechanisms.
No definition of intelligence or hierarchy of mechanisms is presupposed.

## Why a distinct direction is justified

The primary explanandum of FMI is the machine intellectual process or capability itself: its functional and
computational basis, formation, organization and limits. ARM primarily studies which procedures for inquiry
work; AGS asks which guarantees can be justified; ACR asks how architecture affects dependence on generators;
ASA asks how defects in skills can be found and repaired; ATE studies tools and total resource costs; AMD studies
the production and validation of new mathematical knowledge; HDA studies changes in people. These questions
can meet in one case but require different hypotheses and evidence. In particular, a method that improves
performance may leave its mechanism unknown, and a mechanism can be understood without supplying a correctness
guarantee or achieving a discovery. FMI is therefore a distinct explanatory direction, not a superior or
umbrella direction. Overlaps are resolved by the owner under §8.6.

## Interfaces

| Direction | Interface, without transfer of authority |
|---|---|
| [ARM](../arm/CHARTER.md) | Compare methods and their effects; FMI studies how the capability or process operates. ARM-H06 gives a candidate interface for analogy and structural transfer. |
| [AGS](../ags/CHARTER.md) | Mechanistic accounts may identify assumptions for guarantees; a mechanism explanation is not itself a guarantee. |
| [ACR](../acr/CHARTER.md) | Distinguish capabilities of generators from those of a whole configured system and the mechanisms of compensation. |
| [ASA](../asa/CHARTER.md) | Skill execution and failures may supply scoped observations; skill-level assurance remains ASA work. |
| [ATE](../ate/CHARTER.md) | Control instrumentation and resource effects; distinguish a mechanism from gains due to tools or compute. |
| [AMD](../amd/CHARTER.md) | Mathematical tasks can test abstraction, analogy and reasoning; mathematical novelty and proof require separate evidence. |
| [HDA](../hda/CHARTER.md) | Compare functional constructs where justified, without inferring human development from machine performance or using people without authorization. |

FMI may inform SRES model and data goals SG15–SG16 through evidence. Model training or development, production
skills and releases require separate authorization and applicable gates; FMI's charter authorizes none.

## Methods and evidence

1. State the system, task, unit of analysis, operational definitions, predicted mechanism, plausible rivals and
   scope of the claim. Distinguish observed performance, information recoverability, causal explanation,
   training effects, formal conclusions and implementation claims.
2. Prefer tasks and transformations with independent specifications or reference answers. Compare structural
   perturbations with surface perturbations, counterexamples and deliberately misleading cues. Use held-out
   tasks, controls for contamination and predeclared evaluation at matched resources.
3. Where authorized and technically feasible, use interpretable symbolic reference systems, controlled
   training or adaptation, representation probes with controls, ablations and causal interventions.
   Check selectivity, off-distribution effects, alternative alignments and measurement artifacts. A black-box
   experiment can test functional predictions; it cannot identify internal mechanisms by itself.
4. Separate learned capabilities from external retrieval, tools, instructions, training exposure and
   multi-agent composition. Compare these factors explicitly; record model versions, data, seeds, settings,
   environment, permissions and total resources. No private model internals or data access is presumed.
5. For formal results, specify definitions, assumptions, proof obligations and trusted base. For empirical
   claims, specify sampling, uncertainty and what would refute or narrow each explanatory account.
   Report failures, nonidentifiability and unresolved alternatives as full outcomes.
6. Follow [RESEARCH_WORKFLOW.md](../../RESEARCH_WORKFLOW.md). Do not promote a method on its own examples.
   Independent checking, appropriate scientific review and owner acceptance remain separate. A useful
   explanatory model is not a universal theory, and a new label is not evidence of novelty.

## Outputs and initial work

Expected outputs include operational distinctions, testable explanatory and predictive models, bounded formal
results, reproducible mechanism and capability studies, justified findings about failure or limits, and research
instruments whose validity is checked separately. Negative results and rival explanations are preserved.

See [roadmap](ROADMAP.md) and the [FMI01 study proposal](FMI01-PROPOSAL.md). The initial proposal concerns
latent features, abstraction and structural transfer; it is a possible first study, not an approved plan.
No study, experiment, resource expenditure, training, publication of scientific results or gate advancement is
authorized merely by this charter. No new hypothesis identifier is assigned before an explicit bounded
formulation and registration in the shared register.
