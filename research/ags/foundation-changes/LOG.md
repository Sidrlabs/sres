# Log

## Now (state for the next session, 2026-12-26)

- **Goal.** Which external specification can bound an agent and give it the authority to change the foundations of a project?
- **Tried.** Criteria that select one option: consistency, required consequences, neutral rules (FC-S1 to FC-S9).
- **Did not work.** Concluding from "logic does not select" that authority cannot be given. The owner pointed out that the question was about an external bound, as law
  and physics are for a person. The inference is withdrawn ([report, section 2](REPORT.md#2-correction-a-bound-is-not-a-selector)); the statements stand.
- **Next.** (1) Separate the norms that follow from results of computer science from those that only rely on them. (2) Independent check of the proofs. (3) Finish step 1.
- **Open for the owner.** Does "law" in the comparison mean positive law or a higher moral law? It decides whether the norm has a human author.
- **Not authorized.** Step 4 and mechanization.

## 2026-12-26, steps 1–3

**Who.** Claude Opus 5.6 (`claude-opus-5-6`) in Claude Code, at the owner's instruction. Two sub-agents of the same model fetched pages. No person has checked the
proofs or the reading. The plan was committed before the results (`51ef17c`, authorization in `5539fa0`).

**Step 1, prior work.** Partly done. Read: see [evidence/SOURCES.md](evidence/SOURCES.md).

- Access: the publisher's site of Suber's book timed out and the Harvard copy returned no file. The Internet Archive copy was used.
- Second search, one query for each line, first results only: Löb's theorem and self-modification; invariance under permutations and selection
  between symmetric options; agents amending their own constitution; the principle of indifference and partition dependence.
- Not done: full reading of S. Wang and G. Vaccarino et al., the Löbian lead, the primary papers of belief revision, the remaining sections of Suber.

**Step 2, definitions.** Done for the plan's definitions; one definition, neutral selection, was added.

**Step 3, statements.** FC-S1, S2, S3, S5, S6 and parts (a) and (b) of S4: written proofs. S4(c): open. The conjecture on criteria that contain no aim: refuted for
the one definition examined.

**Computation.** `python3 -I evidence/neutral_selection.py`, Python standard library, no random input. Output:

```text
FC-S7 ordered pairs of options: 1458 violations: 0
p / not p: 2 against 2 models, neutral selection possible: False
p and q / not (p and q): 1 against 3 models, neutral selection possible: True
p / not p after the conservative addition of q with not (p and q): 1 against 2 models, neutral selection possible: True
```

Before the proofs were written, FC-S2 and FC-S3 were also searched for counterexamples on small propositional cases; none was found. That script was not kept,
and nothing in the report rests on it.

**Deviations from the plan.** FC-S7, FC-S8 and FC-S9 were formulated after the plan was committed. They are exploratory (principle 5). The original criteria are
unchanged, and the report states the outcome under them.

**Cost.** One session. Tokens were not measured.
