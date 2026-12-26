# Which changes of foundations can be delegated to an agent — study plan

**Status:** steps 1–3 of [section 6](#6-method) authorized by the owner on 2026-12-26. Step 4 and mechanization are not authorized. The
plan raises no status, and nothing in it is an accepted result. "§" and "principle" refer to
[FOUNDATIONS.md](../../../FOUNDATIONS.md), "workflow" to [RESEARCH_WORKFLOW.md](../../../RESEARCH_WORKFLOW.md).

**Origin.** The question is the owner's. An AI agent (Claude Opus 5.6 in Claude Code) proposed the answer below and drafted
this text. The author is therefore of the kind whose authority is under study; see [section 9](#9-independence).

Direction: [AGS](../CHARTER.md). FP1 and FP5; SG3 and SG5. Closest AGS questions: AGS-Q01, AGS-Q08 and obligation
[AGS-PO06](../FOUNDATIONS.md#2-separate-proof-obligations). The work belongs to the scientific core (§2.2).

## 1. Question

Is there a strict, objective criterion that can give an AI agent the authority to change the foundational documents of a
project? Which changes can be delegated on a checkable criterion, and where does such delegation end?

*Clarified by the owner on 2026-12-26, after the first results:* the criterion sought is an external bound. Law and physics bound a person from outside; for an agent this
could be a specification written outside the project and based on objective laws, for example of computer science. The original wording above and the criteria of section 7 are
kept. Sections 2 and 5 were written for the narrower reading, a criterion that selects.

*Foundational documents* are those that fix what a project is, what it aims at, what counts as correct and who decides:
foundations, frozen specifications, principles, rules of authority.

## 2. Proposed answer, to be tested

> A strict criterion can support delegation of changes that provably keep the formal meaning of a document. When a change
> alters that meaning, logic can exclude some options but does not in general select one. The selection rests on an aim, and
> permission to select rests on a norm that someone has set.

The answer joins claims of different types. They are kept apart (principle 2).

| Part | Type | How it can be tested |
|---|---|---|
| Certified changes keep formal meaning | formal, conditional | proof, FC-S1 |
| Consistency and required consequences do not select among meaning-changing options | formal, for a stated class of criteria | proof, FC-S2 and FC-S3 |
| The same holds for every criterion that contains no aim | conjecture; not yet well defined | a definition first, then proof or counterexample |
| Permission needs a norm; it does not follow from truth alone | conceptual and normative assumption; contested in philosophy | argument and rival positions; no proof is claimed |
| Most real changes of foundations alter meaning | empirical | section 6, step 4 |

## 3. Kinds of statement in a foundational document

| Kind | Example | Strict criterion |
|---|---|---|
| Formal statement | a definition, formula or theorem | proof, counterexample, equivalence |
| Prose that explains a formal statement | "the gate refuses expired items" | none for the match with the formula; accountable judgement |
| Empirical claim | "independent review finds more errors" | none; evidence with uncertainty |
| Choice | an aim, a scope, a trade-off, a priority | none; coherence with other choices can be checked |
| Rule of authority | "only the owner accepts results" | none; see FC-S4 on self-application |

## 4. Draft definitions

Fix classical first-order logic, a language L and a consistent background theory T, the trusted base. A document is a pair
D = (F, N): F is a finite set of L-sentences and N is prose. Write Cn(F) for the L-sentences provable from T and F.

- **Equivalent change:** N is unchanged and Cn(F') = Cn(F).
- **Conservative addition:** N is unchanged, F' extends F in a language that extends L, and every L-sentence provable from T and F'
  is already provable from T and F.
- **Defect witness:** a proof of a contradiction from T and F, or an instance on which F contradicts a statement that the
  document itself declares senior.
- **Certificate:** data w for which a checker accepts (D, D', w). *Soundness* of the checker: acceptance implies the declared
  relation between D and D'.
- **Delegation:** a norm set by a principal: a change of a named class takes effect once the checker accepts it, within a stated
  scope and time, revocably.

Equivalence keeps consequences, not every use. Two equivalent texts can differ in readability, in the cost of proofs that depend on
them and in their hash, which matters where evidence is pinned to exact versions (principle 6).

Finding a certificate can be infeasible, and no general procedure decides equivalence in first-order logic. Checking a given proof is
mechanical. The criterion is therefore stated about certificates.

## 5. Candidate statements

Local labels, not entries of the hypothesis register. All are proposed. The arguments are the drafting agent's sketches and have had no
independent check. The formal content is elementary, and no novelty is claimed.

**FC-S1. Delegation within preserved meaning.** Assume a sound checker, that every change takes effect only through it, and that the
checked pair is exactly the pair applied. Then after any finite sequence of equivalent changes and conservative additions, the
L-sentences provable from the document are the original ones and the prose is the original prose.
*Sketch:* induction on the sequence; both relations compose. This specializes the
[conditional acceptance lemma](../FOUNDATIONS.md#3-conditional-acceptance-lemma-candidate-proof-exercise) of AGS.

**FC-S2. Underdetermination.** Let the verdict of a criterion on F' depend only on whether T and F' are consistent and whether they
prove a fixed set K of required consequences. Let T and F be consistent and prove K, and let p be independent of T and F. Then F with p
and F with not-p receive the same verdict, although they contradict each other.
*Sketch:* independence makes both consistent; both still prove K.
*Familiar illustration:* the parallel postulate and its negation, relative to the other axioms of geometry.

**FC-S3. Repair.** Let T and F be inconsistent. Consistency alone determines which statements to delete, that is, there is a unique
maximal subset of F consistent with T, if and only if every minimal inconsistent subset of F has exactly one member.
*Sketch:* if a minimal inconsistent subset has two members m and n, one maximal consistent subset keeps m and omits n, and another keeps
n and omits m. Otherwise delete every statement that contradicts T by itself. Even then the replacement text is not determined.

**FC-S4. Self-application.** (a) If the agent may change the criterion without restriction, one change can install a criterion that
accepts everything, and FC-S1 no longer applies. (b) If every change of the criterion must be certified to accept exactly the same
cases, FC-S1 survives. (c) Open: replacement by a stronger proof system, where results around Löb's theorem limit what a system can
establish about its own soundness.
*Note:* (b) corrects a stronger statement in the discussion that preceded this draft, that any power over the criterion makes it void.

**FC-S5. Stricter is not safer to delegate.** The criterion "every old requirement still follows" accepts a change from "every released
item is correct" to "nothing is released". It also accepts an inconsistent text. This is the reject-all
[countermodel](../FOUNDATIONS.md#4-countermodels-to-require) of AGS.

**FC-S6. Adequacy gap.** A certificate relates F' to F. Whether F expresses N or the intended task is not among its inputs, so no
certificate of this kind establishes it (AGS-PO06).

### What would refute the proposed answer

- A criterion that contains no aim, agreed in advance to be such, and that selects one of two consistent, meaning-changing options.
- A counterexample to FC-S1 to FC-S6 under their stated assumptions.
- A demonstration that "contains no aim" cannot be defined except as "does not select". The conjecture is then empty and is withdrawn.

The third is the main risk. One candidate definition to examine is invariance: a criterion contains no aim if its verdict does not
change under the symmetries of the logic, such as exchanging an unconstrained atom with its negation.

### Rival positions to state at full strength

1. **Selection by form.** Simplicity, minimal change or informativeness select an option without naming an aim. Is preferring them
   itself a choice?
2. **Objective norms.** If aims can be true or false, the question becomes how their truth would be checked and by whom.
3. **Reliability.** A sufficiently reliable agent may be given meaning-changing decisions without a strict criterion. The proposed answer
   does not exclude this. It denies that such a delegation rests on a strict criterion.
4. **Derived aims.** If a senior document states its aims formally, changes of junior documents may follow from them. The limit would then
   concern only the most senior level. How far does this widen the delegable class?
5. **No asymmetry.** People have no strict criterion for foundations either. What then grounds human authority: responsibility,
   ownership of the aim, bearing the consequences? Would the same grounds ever apply to an agent?

## 6. Method

Work on paper. No model experiments, no participants, no mechanization.

1. **Prior work.** Complete section 8, with full reading of the closest works.
2. **Definitions.** For each, one satisfying example, one failing example and one hard case.
3. **Statements.** For each of FC-S1 to FC-S6: a written proof, a refutation, or "open" with the obstacle named. Then the conjecture on
   criteria that contain no aim.
4. **Usefulness of the strict class.** Classify a sample of real changes by section 3 and by whether FC-S1 could have covered them. Two
   strata: foundational documents in prose, and public version-controlled formal specifications. Fix the corpus, the sampling rule and the
   coding instructions before looking at any change. Two coders work independently; report their agreement.
5. **Result.** A table: class of change, criterion, trusted base, what stays with a person and why.

**Baselines without agents.** Change control for specifications, refactoring with an equivalence check, amendment rules of
constitutions and standards bodies. Does the presence of an agent change anything in the answer?

**Expected outcome of step 4,** recorded in advance: few changes of prose foundations fall in the strict class, more changes of formal
specifications do. If the class is almost empty in both strata, the criterion is correct and of little use, and the report says so.

## 7. Criteria, budget and stopping

| Outcome | Condition |
|---|---|
| Answer supported within scope | FC-S1 to FC-S3 proved and independently checked; the conjecture given a non-circular definition and proved for it |
| Partial answer | the statements hold; the conjecture stays open or holds only for a narrow class |
| Refuted | one of the three refutations of section 5 |
| Nothing beyond known results | prior work already contains the answer; the report cites it |

Each of these is a full result (principle 7).

**Budget.** Not set; the owner decides. **Stopping rule.** Stop when every statement is proved, refuted or open with a named obstacle,
or when the budget ends.

## 8. Prior work

**Search of 2026-12-26.** General web search, one query for each line, first results only. No bibliographic database, no citation chasing. It
supports no claim of novelty.

| Query, shortened | Terminology covered |
|---|---|
| self-modifying AI, Gödel machine, Löbian obstacle, tiling agents | self-modification |
| delegating authority to AI agents, legitimate authority, specification change, human approval | delegation, governance |
| machine-checked equivalence of specification changes, proof repair, conservative extension, weakening | specification evolution |
| belief revision, contraction, selection function, entrenchment, self-amendment | logic of change, law |

**Closest works found.** Quotations marked † were extracted by a sub-agent of the same model and not rechecked by the author.

| Work | What it says | Coincides and differs | Read |
|---|---|---|---|
| [Logic of Belief Revision](https://plato.stanford.edu/entries/logic-belief-revision/), Stanford Encyclopedia of Philosophy, revised 2026-07-29 | §2.1: contraction starts from "the set of inclusion-maximal subsets of A that do not imply p" † and uses "a selection function" † | Likely contains FC-S3 or its equivalent. It takes the selection as an input; agents and authority are not its subject | in part |
| A. Mateescu, [Legitimate Delegation and the Preservation of Human Agency in Trustworthy Agentic AI](https://ceur-ws.org/Vol-4254/paper13.pdf), TRUST-AI 2026 | Abstract: "We propose five conditions for legitimate delegation: authorization, bounded scope, intelligible oversight, contestability, and preservation of practical human capacities." | Normative conditions for delegation in general. The pages read do not treat changes of foundations or formal certificates | pages 1–3 |
| N. Caputo, [(When) Should We Delegate AI Governance to AIs?](https://arxiv.org/abs/2509.22717), 2025 | Abstract: "a principled framework for when to delegate AI governance to AIs and when (and how) to maintain human participation" † | Close to the question from administrative law. Must be read in full before step 3 | abstract |
| S. Wang, [AI-Assisted Completion of CertiGC Proofs](https://arxiv.org/abs/2606.21167), 2026 | §1: "A silently weakened theorem, an inappropriate new precondition, or a specification change" † "can make a checked proof certify the wrong property." † | A practical case of FC-S6 | by the sub-agent |
| G. Vaccarino et al., [Repairing LLM-Generated Specifications with Deterministic Diagnosis](https://arxiv.org/abs/2610.22568), 2026 | §3.2: "The acceptance predicate is not a correctness oracle" † | An acceptance gate for specification changes by a model, without a proof of equivalence | in part |

**Leads not read.** P. Suber, *The Paradox of Self-Amendment* (1990), on whether an amendment rule can amend itself: bears on FC-S4,
access failed. E. Yudkowsky and M. Herreshoff, *Tiling Agents for Self-Modifying AI, and the Löbian Obstacle* (2013): bears on FC-S4(c), seen
only through secondary pages.

**Effect on the plan.** FC-S3 is treated as probably known. Belief revision, amendment theory in law and delegation frameworks became
baselines. The part not found in a search of this scope is a joint account: certificates for changes of foundations by an agent, together
with the point where they stop.

## 9. Independence

- **Shared origin.** The proposed answer, the statements and this plan come from one agent, in conversation with the owner. The sub-agent that
  read sources is the same model.
- **Interest.** The answer concerns the authority of agents. An agent may err towards claiming too much for itself or, to please the reader, too
  little. Both directions are to be challenged.
- **Check.** The proofs should be checked by a person competent in logic. If that is not available, by a different model that receives the
  statements without the sketches and is asked for counterexamples. Report what independence remains (principle 8).
- **Circularity.** The result may not be used by an agent as grounds for its own authority. Any change of principle 9 or §12 is the owner's
  decision (principle 18).

## 10. Decisions left to the owner

1. Authorize the study, or return or drop the plan. *2026-12-26: steps 1–3 authorized; step 4 stays open.*
2. Order: the [AGS roadmap](../ROADMAP.md) starts with R0, while the workflow lets a study follow the light order without waiting for it.
   Which holds here? *The authorization of steps 1–3 did not mention R0. They follow the light order, as the
   [programme roadmap](../../../ROADMAP.md#2-directions) allows, and count towards no AGS gate.*
3. The budget, and who makes the independent check.
4. The corpus of step 4.
5. Whether a mechanized proof of FC-S1 to FC-S3 is wanted later, under a separate authorization.
