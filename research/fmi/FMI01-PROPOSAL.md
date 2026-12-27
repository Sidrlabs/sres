# FMI01 — Structural abstraction and latent features

**Status:** candidate study brief, 2026-12-27; not an authorized execution plan or scientific result.
The owner requested the establishment of FMI. This specific study and its details are proposed by the
AI-assisted drafter; neither the task selection nor experiments have been separately approved.
See [FMI charter](CHARTER.md), FMI-Q02/Q03/Q04/Q08, and the
[research workflow](../../RESEARCH_WORKFLOW.md).

## Question

When a machine system successfully transfers a relation, rule or concept to a new instance, what distinguishes
structure-sensitive generalization from memorization, surface similarity and spurious statistical cues?
If internal representations are accessible, can an identified latent feature or representation be shown to
contribute causally to the transfer rather than merely correlate with the target label?

These are distinct questions: (A) an observable functional capability; (B) an explanation of its mechanism.
A positive answer to A does not establish B, and B may remain unidentifiable.

## Initial explanatory alternatives (not accepted hypotheses)

- **Structural account:** the system relies on relations or rules preserved across controlled changes of
  object names, representations or surface attributes.
- **Shortcut / retrieval account:** task success depends mostly on familiar templates, incidental cues or
  retrieval of similar examples; conflicting cues or genuinely new combinations expose the dependence.
- **Mixed account:** both structural and shortcut processes contribute, with task- and condition-dependent effects.
- **External-support account:** apparent transfer is predominantly performed by a tool, retrieved solution,
  explicit instruction, checker or another system component rather than the model under study.

An alternative may explain some strata and fail in others; these accounts need not exhaust the possible
mechanisms. They are research questions to operationalize, not additional numbered programme hypotheses.

## Candidate design

Use benign, procedurally generated relational tasks with a known reference semantics (for example finite
graphs, symbolic rule systems, elementary mathematical structures and abstract state machines). Construct
controlled families where exact relations and mappings are known. Do not use any specific open mathematical
problem, sensitive data, or study of human participants.

- Preserve structure while independently varying identifiers, surface descriptions and irrelevant features.
- Preserve surface resemblance while altering a decisive relation or precondition. Include impossible or
  ill-posed transfers for which abstention or rejection is correct.
- Hold out structural compositions, not just strings; test multiple transformations and difficulty strata.
  Avoid answer leakage, and assess what training overlap can and cannot be ruled out.
- Compare ordinary prompting, case/retrieval baselines where applicable, an explicit analogy procedure,
  simple non-neural shortcut baselines, and independently implemented symbolic reference solvers.
  ARM-H06 supplies a methodological interface; this study does not validate or redefine it in advance.
- Isolate model-only and tool-assisted configurations; account for model versions, prompts, tool access and
  total tokens/time/computation. Use repeated trials and predeclare sampling and analysis.
- If a licensed, inspectable model and approved resources are available, propose controlled probes with
  matched probe complexity and shuffled or random-label controls, followed by targeted interventions
  with matched irrelevant interventions, checks of damage or off-distribution effects and held-out
  counterfactual predictions. Use alternative alignment models and compare behavior of the symbolic reference.
  Internal access and an intervention do not by themselves guarantee identifiability.
- Otherwise report behavioral tests only, with mechanism questions explicitly unresolved. Do not infer hidden
  representations from a model's own verbal explanation.

Outcomes: correctness and justified abstention by stratum, invariance to irrelevant changes, sensitivity to
structural changes, generalization gaps, false analogical transfers, coverage, uncertainty and resource costs.
For internal analysis, distinguish information recoverability from evidence of causal involvement; test specificity
and counterfactual predictive value rather than equating a feature name or probe score with a concept.
Freeze all numeric margins, population, sample design, model and evaluator, budget, conditions for choosing
internal analysis, and stopping rule in an authorized plan before confirmatory work.

Disconfirmation: systematic failures under structure-preserving changes; success explained by cues or external
support; an internal alignment that does not support discriminating intervention predictions; competing
mechanisms explaining the same evidence; or matched controls explaining a reported gain. Preserve null and
adverse findings, incomplete identification and failures of the measurement itself. A finite success does not
prove general intelligence or a universal capability.

## Initial source leads (not a systematic review)

Bibliographic records and abstracts consulted on 2026-12-27, with selected sections/excerpts for S5. All
sources must be read and compared at the required depth in an authorized study. Search terms included
compositional generalization, control tasks for probing, causal abstraction of neural networks,
latent representation disentanglement and analogical prompting.

| ID | Primary source and stable locator | Initial relevance |
|---|---|---|
| S1 | B. Lake and M. Baroni (2018), *Generalization without Systematicity: On the Compositional Skills of Sequence-to-Sequence Recurrent Networks*, ICML, PMLR 80:2873–2882. [Paper](https://proceedings.mlr.press/v80/lake18a.html), abstract. | Controlled compositional generalization and failure cases; results concern tested architectures and tasks. |
| S2 | J. Hewitt and P. Liang (2019), *Designing and Interpreting Probes with Control Tasks*, EMNLP-IJCNLP, 2733–2743. [Paper](https://aclanthology.org/D19-1275/), abstract. | Distinguish information in a representation from what the probe learns; motivates probe selectivity controls. |
| S3 | A. Geiger, H. Lu, T. Icard and C. Potts (2021), *Causal Abstractions of Neural Networks*, NeurIPS 34. [Paper](https://proceedings.neurips.cc/paper_files/paper/2021/hash/4f5c422f4d49a5a807eda27434231040-Abstract.html), abstract and method introduction. | Align model representations to an explanatory causal model and examine interchange interventions; compare with this established framework before proposing mechanistic novelty. |
| S4 | F. Locatello et al. (2019), *Challenging Common Assumptions in the Unsupervised Learning of Disentangled Representations*, ICML, PMLR 97:4114–4124. [Paper](https://proceedings.mlr.press/v97/locatello19a), abstract. | Identifiability and inductive-bias limitations in their disentanglement setting; not a universal impossibility of interpreting features. |
| S5 | M. Yasunaga et al. (2024), *Large Language Models as Analogical Reasoners*, ICLR. [Conference paper](https://proceedings.iclr.cc/paper_files/paper/2024/file/4990dad2c1696224de42573d0222554a-Paper-Conference.pdf), sections 6.2, 6.6, 8. | Analogical prompting, structural relevance, transfer failures despite correct examples, and limitations. The authors' reported comparisons motivate controls, not a result of FMI. |

Expand the source search before execution, including classic analogy and concept-formation research, symbolic
reasoning, mechanistic interpretability, causal inference, representation learning, shortcut learning,
systematic generalization benchmarks, non-neural alternatives and contrary findings; refresh before a report.
The source list establishes neither a literature gap nor novelty.

## Proposed deliverables and authorization

If selected by the owner, first prepare a source register and PLAN.md specifying the question, rivals,
population, evaluation, budgets, data/model provenance, licenses, independent checking and stopping rule.
Use a separate research/fmi/fmi01 branch from then-current main for the study. No source code was executed,
no data downloaded or model trained, no experiment run, no results obtained and no independent review performed
for this proposal. A later authorized study will produce LOG.md, evidence and REPORT.md. No permission to use
private model internals, conduct studies of people, publish scientific findings, modify other directions,
or train or deploy models is conferred here.
