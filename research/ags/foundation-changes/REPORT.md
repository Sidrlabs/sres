# Which changes of foundations can be delegated to an agent — report on steps 1–3

**Status:** draft of 2026-12-26, corrected the same day ([section 2](#2-correction-a-bound-is-not-a-selector)). No independent check, not accepted. Step 4 of the [plan](PLAN.md) is not authorized and not done. Drafted by an AI agent
(Claude Opus 5.6), which is of the kind whose authority is discussed. Record: [LOG.md](LOG.md); sources: [evidence/SOURCES.md](evidence/SOURCES.md).

## 1. Result

| Question | Answer | Type and status |
|---|---|---|
| Can a strict criterion let an agent change foundational documents? | Yes, relative to something a person has fixed first: the old meaning (FC-S1) or a senior formal statement (FC-S9) | formal, conditional; proof below, unchecked |
| Can an external specification bound an agent and leave the choice of foundations to it? | Yes, if it is enforced from outside, contains grants and duties, and neither the agent nor the project can change it (FC-S10) | formal part proved below, unchecked; the grant itself is a norm |
| Does a strict criterion single out the most senior foundations? | Not by consistency and required consequences (FC-S2, FC-S3). Some rules that are neutral towards the subject do select, but they contradict each other and depend on the choice of language (FC-S7, FC-S8) | formal, for the stated classes; proof below, unchecked |
| Could logic give the permission itself? | Known argument: a rule needs a premise that logic does not supply | conceptual; Suber 1990, not formal |

The core of the answer is not new. For law, Suber wrote in 1990 that the ultimate source of authority "can be many things other than acceptance, such as moral
law, military might, or divine command. But it cannot be logic" (§6 A). He also noted that the only amendments of an amendment clause that do not contradict it appear to
be "amendments designed to make no difference" (§12 C).

**Corrections to the plan.** A third and more important one is in section 2.

1. The proposed answer was too narrow. Changes that alter meaning can also be delegated on a strict criterion in a junior document, if the senior statement
   they must satisfy is fixed and every variant that satisfies it is acceptable in advance (FC-S9).
2. The conjecture that no criterion without an aim can select was **refuted** for the one definition examined (FC-S7, FC-S8).

## 2. Correction: a bound is not a selector

*Added on 2026-12-26 after the owner's objection. The scheme is the owner's; the wording and the conditions are the drafting agent's.*

The first version of this report ([`718605b`](https://github.com/Sidrlabs/sres/blob/718605be44cc14920da81a7175e57035fe68583b/research/ags/foundation-changes/REPORT.md)) asked
whether a criterion *selects* the right foundations and, finding none, listed aims and rules of authority as outside any strict criterion. That does not follow. Authority does not require that one
option be singled out: neither law nor physics tells a person which permitted option to take, and the person still has the authority to choose. FC-S2, S3, S7 and S8 stand as statements about
selection. The conclusion that authority over senior foundations therefore cannot be given is **withdrawn**.

The first version also grounded human authority in the project's own aims and in acceptance. A person's authority over a project is itself granted and bounded from outside it, for example by the
law of property and authorship.

| Layer | Person | Agent |
|---|---|---|
| Impossible | laws of physics | results of mathematics and computer science, such as the undecidability of the halting problem |
| Forbidden or permitted | law | a specification written outside the project, which neither the agent nor the project can change |
| Free | choice within these bounds | choice within these bounds, the foundations of the project included |

**FC-S10. External bound — proved under its assumptions; exploratory.** Let E be a finite, consistent set of formal sentences fixed outside the project. Let every change of any project document, the most senior one included, take effect only
with an accepted certificate that the new text is consistent and proves E, with the assumptions of FC-S1 on the checker, and let neither the agent nor the project be able to change E, the checker or its enforcement.
Then every later version satisfies E, and no project document has to be exempt from change.
*Proof.* As for FC-S9, with E in place of S. ∎

**FC-S11. Impossible requirements — proved.** If a single requirement contradicts the background theory T, it belongs to no consistent version of the document, whoever wrote it.
*Proof.* Every set that contains it is inconsistent with T. This is the case of FC-S3 in which deletion is determined. ∎
*Example:* with computability theory in T, the requirement of a program that decides for every program whether it halts. An agent that shows this has a strict ground to declare the requirement unfulfillable. What
replaces it is not determined.

**Conditions on E.**

1. *Enforcement from outside.* Physical laws cannot be broken; legal ones can. E therefore needs checks and access rights that the agent cannot bypass. An instruction to the agent is not enough
   (compare [ACR-P01](../../acr/ACR-P01.md)).
2. *Grants and duties, not only prohibitions.* E must say what the agent may change and what must be achieved. Otherwise an agent that does nothing satisfies it (FC-S5).
3. *Independent authorship.* A theorem is objective, but "therefore the agent may" is a norm that someone states. It should not be written by the one it bounds.

**Open, and now the main question.** Which norms follow from results of mathematics and computer science, and which only rely on them? FC-S10 shows that an external bound can hold; it does not derive the
permission. FC-S6 also remains: whether E expresses what was meant is not settled by a certificate. The comparison with law leaves open whether positive law or a higher moral law is meant, and so whether the norm has a human author.

## 3. Definitions

Setting as in the [plan, section 4](PLAN.md#4-draft-definitions): classical logic, a consistent background theory T, a document D = (F, N) with F finite. "F proves x" means
that T together with F proves x. "Consistent" means consistent with T.

| Definition | Satisfied | Fails | Hard case |
|---|---|---|---|
| Equivalent change | "p implies q" becomes "not q implies not p" | "p implies q" becomes "q" | Same consequences, but evidence is pinned to the hash of the old text |
| Conservative addition | A new predicate is introduced by an explicit definition | A new symbol comes with an axiom from which "there are at least two objects" follows, unprovable before | The new name is already used in the prose in another sense |
| Defect witness | F contains p and not-p | A test and a formula disagree, and neither is declared senior: something is wrong, but not which | Prose and formula seem to disagree: this is a claim about reading the prose |
| Certificate with a sound checker | A proof of exactly the stated relation between D and D' | A valid proof about D' while D'' is applied | A defect in the checker itself |
| Delegation | "Until the end of the month the agent may apply equivalent changes that the checker accepts", revocable | Nobody objected to earlier changes | A practice everyone follows and no one has stated |

**Neutral selection** (added in step 2). Take a finite propositional language and describe sentences by their models. A problem consists of the models of T, the models M of T and F, the
models K of the required consequences, and two different consistent options A and B, both subsets of M. A selection rule picks one option in every problem. It is *neutral* if
renaming the possible cases changes its answer only by the same renaming. This makes precise "the rule looks at logical form and not at what the sentences are about". It is
one candidate for "contains no aim", not an established definition.

- *Satisfied:* "take the option with more models". *Fails:* "take the option in which p holds".
- *Hard case:* "take the shorter text". Length depends on notation, so the rule is not neutral, although it names no aim.

## 4. Statements and proofs

### FC-S1. Delegation within preserved meaning — proved under its assumptions

Assume the checker is sound, every change takes effect only after acceptance, and the accepted pair is the applied pair. Then after finitely many equivalent changes and
conservative additions, the prose is the original prose, and a sentence of the original language is provable from the current document exactly if it was provable from the
original.

*Proof.* By soundness and the two other assumptions, each step D_i to D_(i+1) is an equivalent change or a conservative addition. In both cases N is unchanged. In both cases a sentence of
the language L_i is provable from F_(i+1) exactly if it is provable from F_i: for an equivalent change by definition; for a conservative addition, one direction holds because F_(i+1)
extends F_i, the other by conservativity. The original language is contained in every L_i, so the equivalences compose. ∎

### FC-S2. Underdetermination — proved

Let a verdict on F' depend only on whether F' is consistent and whether it proves K. Let F be consistent and prove K, and let p be independent of F. Then F with p and F with not-p get the same
verdict and contradict each other.

*Proof.* F does not prove not-p, so F with p is consistent; F does not prove p, so F with not-p is consistent. Both extend F and prove K. The verdict depends on nothing
else. ∎

### FC-S3. Repair — proved; essentially known

Let F be inconsistent. There is a unique maximal consistent subset of F exactly if every minimal inconsistent subset of F has one member.

*Proof.* Suppose all minimal inconsistent subsets are singletons, and let B be the set of their members. The rest of F is consistent, since otherwise it would contain a minimal inconsistent
subset, hence a member of B. Every consistent subset avoids B. So the rest of F is the only maximal one. Conversely, let a minimal inconsistent subset S have two members m and n. S without m is
consistent and, F being finite, lies in a maximal consistent subset R. R omits m, otherwise it would contain S. Likewise S without n lies in a maximal consistent R' that contains m.
So R and R' differ. ∎

In belief revision, maximal consistent subsets are remainders, minimal inconsistent sets are kernels, and the operation is called consolidation; the choice is an input,
a selection or incision function (Hansson, §§2.1, 5.2, 5.3). The same article compares this choice with setting priorities among conflicting norms (§7.9).

### FC-S4. Self-application — (a) and (b) proved, (c) open

(a) If the agent may change the criterion freely, one step can install a criterion that accepts everything. The next step may then be neither equivalent nor conservative, so the conclusion of
FC-S1 fails. (b) If a change of the criterion takes effect only with a certificate that the new one accepts exactly the same cases, then by induction every later criterion accepts the
original cases, and FC-S1 applies. ∎ (c) Replacement by a stronger proof system is not treated.

Part (b) has a counterpart in law: amendments that only restructure and renumber (Suber, §12 C). The large literature on self-amendment, §§3–4 and 7–11 of Suber included, was not read.

### FC-S5. Stricter is not safer to delegate — shown by example

Let F say "every released item is correct" and F' say "nothing is released". F' proves F, so the criterion "every old requirement still follows" accepts the change, and the system no longer does anything
useful. An inconsistent F' is accepted as well, since it proves everything. ∎

### FC-S6. Adequacy gap — proved, trivially

Let F' be equivalent to F, with an accepted certificate. The certificate refers to F and F' only. Read the prose N once so that F expresses it and once so that F does not. The certificate is the same
in both cases, so its acceptance cannot establish that F expresses N. ∎

### FC-S7. When a neutral rule can select — proved for finite propositional languages; exploratory

A neutral rule can select between A and B exactly if they have different numbers of models.

*Proof.* If the numbers differ, "take the option with more models" is neutral and selects. If they are equal, then A without B and B without A have equally many members, all in M. Exchange them
pairwise and leave every other case in place. This renaming keeps the models of T, M and K and swaps A and B, so it maps the problem to itself. A neutral rule would have to
pick an option that the renaming leaves unchanged, but it changes both. ∎ An exhaustive check for two atoms found no violation in 1,458 ordered pairs ([script](evidence/neutral_selection.py)).

So between an unconstrained p and its negation no neutral rule selects. Between "p and q" and its negation, with one model against three, a neutral rule does. **This refutes the conjecture of the
plan for this definition:** the two options are consistent, contradict each other and change the meaning, and still a rule that looks only at logical form picks one.

### FC-S8. Neutral rules do not settle the matter — proved by example; exploratory

(a) "More models" and "fewer models" are both neutral and give opposite answers whenever either selects.
(b) A neutral rule can change its answer after a harmless addition. Let p mean "released", with nothing else assumed: one model against one, no selection. Add q, "recalled", with the background assumption "not both p
and q". No sentence about p alone becomes provable or refutable by this. Now p has one model and not-p has two, and "more models" selects not-p. ∎

Which neutral rule to use, and in which language, is thus a further choice. Whether some higher neutral rule could settle that choice is **open** here. The dependence on how cases are
divided resembles a known difficulty of the principle of indifference; those sources were seen only as search extracts.

### FC-S9. Changes under a senior statement — proved under its assumptions; exploratory

Let S be a finite set of formal sentences that a person fixes in a senior document. Let every change of a junior document take effect only with an accepted certificate that the new text is consistent and proves S, with the assumptions of
FC-S1 on the checker. Then after any number of changes the junior document is consistent and proves S, although its other consequences may have changed.

*Proof.* Each accepted text has the property by soundness, whatever preceded it. ∎

Three conditions carry the weight. S must contain what must *happen* as well as what must not, or FC-S5 returns. The person must accept in advance every variant that satisfies S. And S is not
covered by its own certificate: a chain of senior documents ends at one that no certificate justifies. That last one may stand outside the project (FC-S10). A certificate of consistency is itself available only relative to a theory that is trusted already.

## 5. What can be delegated

| Change | Criterion | Trusted without proof | Stays with a person |
|---|---|---|---|
| Rewording a formal statement | certificate of equivalence | checker, formal language, binding of text and certificate | granting and revoking the delegation |
| Adding definitions and lemmas | certificate of conservativity | the same | the same; the meaning of new names in prose |
| Changing a junior document that alters meaning | certificate that the senior statement still holds, with required behaviour included | the same, and that S says everything that matters | S itself |
| Repairing a contradiction | none in general; deletion is determined only in the case of FC-S3 | — | the choice of repair, on the agent's report with a minimal example |
| Prose, empirical claims | none; review and evidence | — | judgement |
| Aims, scope, rules of authority | none that selects; an external bound can limit the change and permit it (FC-S10) | the same, the enforcement and the external text | authorship of the external text, independent of the agent and the project |

This table describes what a criterion can support. It delegates nothing.

## 6. Rival positions

1. **Selection by form.** Partly right: neutral rules exist and sometimes select (FC-S7). They disagree and depend on language (FC-S8).
2. **Objective norms.** Not examined.
3. **Reliability.** Not examined. Nothing here speaks against delegation on a record of reliability, but it is not a strict criterion.
4. **Derived aims.** Confirmed in the form of FC-S9. It widens the delegable class considerably. With an external bound the limit moves outside the project (FC-S10).
5. **No asymmetry between people and agents.** Nothing formal in this report favours people. FC-S2, S3, S7 and S8 hold whoever chooses, and both are bounded from outside (section 2). On the acceptance model that Suber takes from
   Hart, authority rests on acceptance and practice, and may even arise afterwards "from success". If so, changes made by an agent could gain authority merely because nobody objects. That is a
   reason to keep acceptance explicit, and it connects with question 3 of the [direction sketch](DIRECTION-SKETCH.md). Whether the model fits a laboratory is open.

## 7. Outcome under the plan's criteria

**Partial answer.** FC-S1 to FC-S3 have proofs but no independent check. The conjecture is refuted for the definition examined and has no other precise form. The outcome "nothing beyond known results" holds for the
central claim and for FC-S3. For the application to certificates, and for FC-S7 to FC-S11, no equivalent was found in two short searches; they are elementary, and this supports no claim of novelty (principle 10).

## 8. Limits

- The formal part covers formal statements. Most foundational documents are prose, where FC-S1 and FC-S9 do not apply. How often a strict criterion would be usable is the question of step 4.
- FC-S7 is proved for finite propositional languages and two options.
- Step 1 is incomplete; see the [log](LOG.md).
- One author, one model, one conversation with the owner. The shared origin of question, answer and proofs is not offset by anything yet.

## 9. Next steps, for the owner's decision

1. The question left open in section 2: which norms follow from results of computer science and which only rely on them.
2. Independent check of sections 2 and 4, preferably by a person competent in logic. The checker should look first at the definition of neutral selection and at FC-S9 and FC-S10.
3. Completion of step 1: the remaining sections of Suber and the primary papers of belief revision.
4. Only then, step 4 on a sample of real changes.

## 10. Check and acceptance

Not checked. Not accepted.
