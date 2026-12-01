# Search protocol and execution record

**Question.** What do existing methods, agent packages, scientific systems and evaluation studies establish about conducting reliable research, and which incremental claims about SRES remain testable? This is a targeted critical scoping review, completed on 1 December 2026. It supports comparison and study design. It cannot estimate prevalence, establish priority across all fields or supply a pooled treatment effect.

## Scope and decisions

The [brief](BRIEF.md) and [ARM charter](../arm/CHARTER.md) supplied six streams, six starting leads and seven candidate interventions. The owner confirmed commit `69843b3111df2e73fcf3583abd327aeedee26b5e` as the working bootstrap baseline. Documents are in English. R0 inspected public work available by the access date, including older methods whose mechanisms still supply a meaningful comparator. Private pilot projects and production implementation fall outside this stage.

We retained primary research with an identifiable intervention, comparison or adverse finding, primary methodological arguments, authoritative specifications and inspectable artefacts. Researchers searched for functional equivalents as well as project names, then opened originals and followed links to papers, manuals and repositories. Historical and human comparators were eligible. A system could qualify through an implementation alone, with outcome evidence marked unknown. We sought contrary results and reanalyses on purpose. We used English queries and did not independently double-screen a bibliographic database export.

The stage scope preceded the search. The detailed queries, file choices, exclusions and stopping point below are a retrospective execution log. We stopped after each stream and ARM method had a traceable comparison or an explicit access limit and all named leads had been resolved. Search ranks, rejected-hit totals and a citation-network saturation estimate were not captured. Search results depend on engine indexing. Replaying a query can yield new records.

## Extraction, inference and reproducibility

For each retained unit, the [register](SOURCE_REGISTER.md) records version or date, primary locator, evidence type or inspection scope, and known reuse status. The [matrix](COMPARISON.md) separates documentation, static implementation and externally reported outcomes. We kept the study's denominator, comparator and unit wherever interpreting a number depends on them. We did not infer a reproduced result from access to code. Numerical contrasts across unlike endpoints were not pooled. Study versions are recorded separately where the corpus, graders or estimate changed.

Research agents divided retrieval and extraction by topic. One contributor synthesized across streams and the coordinating agent checked selected claims and Git locators. The contributors share a model family and the same brief. A formally independent replication, double-blind screen and human stage decision remain outstanding. Retrieval used web search and direct page opens, GitHub API/CLI and read-only HTTP requests. Local tooling included Git 2.55.0, GitHub CLI 2.94.0 and Python 3.14.6. No sampling seeds or model generation settings apply to an upstream run here. The host did not expose the settings for the review agents. The resource budgets in [candidate studies](ARM_RESEARCH_CANDIDATES.md) are prospective.

## Package and host audit

On 2026-12-01 the package audit issued these exact web searches: `"The Agentic Researcher" skills github`, `"Rocq Skills" agent github`, `"scientific skills" K-Dense github`, `"AI Research SKILLs" Orchestra Research github`, and `SkillsBench Benchmarking How Well Agent Skills Work across diverse tasks self generated 16.2 arxiv`. The last targeted a known study: the indexed early numbers differed from the inspected v4 abstract. K16 was retained from the same search as counterevidence on realistic retrieval. Opened directly: agentskills.io/specification, developers.openai.com/codex/skills (redirect to learn.chatgpt.com/docs/build-skills), code.claude.com/docs/en/skills, code.visualstudio.com/docs/copilot/customization/agent-skills (redirect to code.visualstudio.com/docs/agent-customization/agent-skills), the arXiv records in K11–K16 and code linked in the register. Exact search engine rankings are not reproducible.

Treated author-linked source repositories and matching owner-operated repositories as canonical. The project called The Agentic Researcher is the ZIB-IOL practical framework linked by Zimmer et al. (K11). K09 designates the original v1 system; a v2 paper or acceptance cannot validate this version. Excluded mirrors, marketplaces, alternative forks and press/video recaps as primary capability evidence. Six leads retained, plus one specification source repository. Selected one method-relevant instruction file and supporting implementation, template or configuration for each lead. Focused on rivals and validation (K06), adaptation/routing (K05/K07), proof auditing (K08), and evaluation (K09/K10). Sampling was purposive; no inference about the distribution of quality across the libraries.

For each repository R, queried `gh api repos/R`, `gh api repos/R/commits/HEAD`, then `gh api 'repos/R/git/trees/SHA?recursive=1'`; the last path substitutes the recorded immutable SHA. Every returned tree had `truncated=false`. Retrieved selected text via `https://raw.githubusercontent.com/R/SHA/PATH` (identical path and revision as the blob links in K01 and K05–K10). Counted blob paths with the exact case-sensitive basename `SKILL.md`: K05 0, K06 177, K07 98, K08 1. These are file counts, not validated skills. K12 describes a historical corpus of 163. First sandboxed GitHub API/raw-file requests failed due to network resolution; permitted retries returned the cited contents. The initial VS Code docs literal search for `.github/skills` returned no match; its live page instead directs readers to harness-specific locations. No third-party code, parsers, validators or agent tasks were run. Cross-host execution equivalence remains untested.

## Scientific methodology, scientific agents and evaluation search

On 2026-12-01 the researcher submitted the following web discovery queries (one line per literal query), then opened the primary records and searched within the full texts or institutional records. Ranked results are mutable. Selections below were purposive and include benchmark critiques published through November 2026.

```text
AI Scientist Agent Laboratory scientific agents human evaluation replication limitations
AI Scientist original evaluation human review scientific papers independent evaluation AI-Scientist
scientific discovery autonomous laboratory replication A-Lab response phase purity autonomy
2026 benchmark open ended scientific research agents replication evaluation contamination scientist 2026 negative
PaperBench replication MLE bench ScienceAgentBench primary agent cost performance
FActScore ALCE citations scientific literature FutureHouse PaperQA2 human benchmark literature
hypothesis generation LLM researchers novelty feasibility idea execution research ideas implementation randomized Nature ACL
FunSearch mathematical discoveries large language models AlphaGeometry olympiad limitations scientific discovery
reproducibility psychology replications PRISMA design science information systems pre-registration registered reports human scientific method falsification multiple hypotheses
PRISMA 2020 statement BMJ checklist selection process reporting guidelines
design science information systems research Hevner March Park Ram build evaluate guidelines
Many Analysts One Data Set Silberzahn same data 29 teams original paper
strong inference Platt Chamberlin method multiple working hypotheses scientific falsification
PaperQA2 LitQA2 human benchmark agent literature search primary
Autonomous mobile robotic chemist eight days 688 experiments Nature Cooper photocatalyst results
ALCE enabling large language models generate text with citations ACL citation quality 50%
Brier verification of forecasts expressed in terms of probability Brier 1950 original
Agent Laboratory Using LLM Agents as Research Assistants 84% evaluation 2501.04227 human results
Beel Kan Baumgart The AI Scientist evaluation replication 42 ideas manuscripts Sakana empirical paper
PRISMA-S search strategies item reporting full search strategies NASEM reproducibility replicability science definitions replications
ScienceAgentBench EMNLP 102 tasks scientific agent success rate setup human evaluation scientist dataset
Towards end-to-end automation of AI research Sakana nature 2026 one of three three papers workshop withdrawn peer review 10265 PMC
A mobile robotic chemist 688 eight days 10 dimensional Burger Pubmed
FunSearch cap set bin packing evaluator directly verify Nature PMC mathematical discoveries 512 dimensions eight
Platt Strong inference 1964 science alternatives devising crucial experiments original Platt PDF
nosek preregistration revolution PNAS exploratory confirmatory distinguish preregistration original study
Estimating the reproducibility of psychological science 100 studies 36% primary Science original
National Academies reproducibility replicability in science definitions same input data new data 2019 summary chapter
ASA statement p-values statistical significance Wasserstein Lazar six principles p-value not probability hypothesis 2016
FunSearch large language models cap set problem 512 2023 Romera-Paredes bin packing DeepMind results cap set 512 512 dimensions eight
Towards end-to-end automation of AI research Yamada workshop 3 papers withdrawn PubMed March 2026
calibration Gneiting Raftery Strictly Proper Scoring Rules Prediction and Estimation Brier reliability 2007 paper original
positive results standard psychology literature Registered Reports Scheel Schijen Lakens 96 44 percent 2021 direct paper
design reproducibility many analysts Silberzahn corrigendum 29 teams odds ratios 2018 2019 correction 69 percent
```

An additional coordinator query, `SkillsBench benchmarking how well agent skills work self generated skills arxiv 2026 curated skills scientific tasks official`, led to E18 and E19. Within-document lookups included `three papers` (E08), `84%` (E09), `directions` (E17), `self-generated` (E18), `17.6` (E19) and `quadratic score` (E21). Queries containing numerical guesses were discovery aids. Only the opened publications determine the reported values.

**Screening decisions.** Retained formal reports and methodology sources with clear definitions or explicit arguments (E01–E05, E21); a directly observed publication-selection comparison (E22); the named ML agents including an independent rerun and subsequent edition (E06–E09); literature, idea, mathematical and physical comparators with distinct ground truths (E10–E14); benchmark design, adverse results and study/audit pairs (E15–E20). Excluded press reports, aggregators, general surveys and duplicate mirrors as independent evidence. MLE-bench and AlphaGeometry surfaced as adjacent leads. Here preference went to a publication-reimplementation task (E16) and a new-construction case (E13), which probe different claims. A-Lab was a discovery lead; this stream did not resolve the underlying phase-identification critique and does not infer its outcome. No result-frequency claim follows from this sample.

**Access limits.** Initial Nature page opens for E08, E13 and E14 redirected to inaccessible publisher authentication. The Oxford repository PDF for E08 and BMJ explanation article for PRISMA returned HTTP 403; some NCBI pages returned only a challenge/near-empty response. Recovered E08 and E13 from authors’ full texts, E04 from the official checklist, E03 from the National Academies site, and E14 from the investigators’ own institutional account. E14 is consequently a lower-resolution extraction. No upstream agent was executed. Human reviewers, budgets and measurements are those reported in the papers. This stream checks source content, not experimental reproducibility.

## ARM-specific search and screening

On 2026-12-01 the review used web search followed by direct inspection of primary proceedings, authors' copies, journal pages, W3C recommendations and arXiv version records. Queries were issued in parallel batches with no engine date filter. The order below follows query groups, not search ranking. Selection required a mechanism match, a plausible stronger comparator, or empirical counterevidence. Classical sources were eligible regardless of date. Search terms were in English. Historical books and secondary surveys were useful for terminology only. No search-engine denominator or claim of systematic saturation is available.

- `automated design of agentic systems held out domains Hu OpenReview Automated Design of Agentic Systems`
- `Dwork reusable holdout adaptive data analysis Science 2015 holdout adaptive`
- `METR time horizon task suite adaptive overfitting agent scaffold optimisation 2026`
- `LLM multi agent debate does not necessarily improve reasoning majority vote ICLR when debate is unnecessary 2025 2026`
- `deliberation independence social influence undermines wisdom of crowds Lorenz PNAS 2011`
- `Du improving factuality reasoning multiagent debate ICML proceedings`
- `assumption based truth maintenance system de Kleer ATMS dependencies inconsistent labels`
- `W3C PROV DM provenance entity activity invalidation derivation`
- `structure mapping engine Falkenhainer Forbus Gentner systematicity limitations similarity`
- `Platt Strong Inference 1964 multiple working hypotheses crucial experiments Chamberlin`
- `automating the discovery of scientific laws BACON Langley Simon experimental design robot scientist King hypotheses`
- `refinement mappings Abadi Lamport existence model checking workflow scientific artifact constraints W3C SHACL`
- `algorithm selection problem Rice 1976 per-instance algorithm selection SATzilla feature costs`
- `FrugalGPT routing strategies RouteLLM routing large language models benchmark limits distribution shift`
- `adaptive Bayesian experimental design model discrimination Myung Pitt optimal experimental design discriminating cognitive models`
- `scientific workflow prospective provenance retrospective provenance workflow run crate validation formal constraints SHACL scientific workflows`
- `The logic of theory change partial meet contraction AGM belief revision 1985`
- `multiple LLM agents debate majority vote when majority vote outperforms debate martingale ICLR 2025 2026`
- `structure-mapping engine original Falkenhainer Forbus Gentner 1989 structure mapping engine PDF`
- `LLMs analogy counterfactual letter string analogies counterfactual tasks evaluate abstract reasoning 2024 2025`
- `adaptive agentic workflows per query routing allocation difficulty Adaptive-RAG AFlow DyLAN choose workflows MaAS NeurIPS ICML`
- `AgentSquare automated agent design 2025 AFlow automating agentic workflow generation evaluation`
- `SATzilla Portfolio-based Algorithm Selection for SAT Xu Hutter Hoos Leyton-Brown JAIR feature computation cost`
- `Myung Pitt optimal experimental design for model discrimination primary article 2009 DOI forgetting model recovery`
- `The Design of the SMW Scientific workflow formal reproducibility tenets computational workflows validation 2024`
- `The automation of science Ross King 2009 robot scientist independent experimental confirmation Science hypothesis cycle yeast PMID`
- `published 2026 multi-agent scientific research competing hypotheses automated discrimination negative multi-agent debate co-scientist scientific discovery model choice`
- `How a cockpit remembers its speeds Hutchins distributed cognition representations pilots study Cognitive Science 1995`
- `micropublications semantic model claims evidence arguments biomedical communications formalization Clark Ciccarese Goble`
- `machine actionable preregistration scientific workflow formal constraints data provenance nanopublications linked research hypotheses plans`
- `scientific hypotheses argument graphs AI provenance dependent evidence updates research agent 2026 evidence informed LLM beliefs continual scientific discovery`
- `Hutchins How a Cockpit Remembers Its Speeds cognitive system external memory crew open PDF`
- `self-revising discovery systems for science categorical framework agentic artificial intelligence research architecture experiments limitations`
- `science agent learns scientific method research protocols autonomous metascientist discovers scientific discovery algorithms meta-learning research agent held out 2026`

Screening notes. Retained recent direct competitors (A03, A12, A13, A16, A24) even when their inclusion reduced the plausible scope of SRES priority. Retained both sides of the analogy robustness and debate questions. Excluded general agent-market news, survey summaries, video explainers, generic proof frameworks and secondary mirrors if primary text was found. One guessed arXiv identifier, 0801.1098, resolved to unrelated physics and was rejected; author/title search recovered the correct SATzilla record. PubMed returned no usable Micropublications text; inspected the author manuscript. The publisher pages for Wang/Buehler, King and Hutchins did not render in this pass. Used the Wang/Buehler manuscript and a copy of the original Hutchins article. The King lead was not used for an ARM result. For the Cavagnaro study only the publisher abstract supported extraction. Publisher and manuscript versions can differ. No repository runs, simulations, proof checks or new efficacy measurements were performed for the ARM assessment.

## Formal methods and engineering search

Web discovery on 2026-12-01 used these literal queries.

```text
Rocq 9.1 reference manual Print Assumptions Admitted rocq proof handling coqchk assumptions
Lean 4.26 reference manual lean axioms sorryAx propext Quot.sound print axioms kernel trust
TLA+ TLC model checker finite state model specification official Lamport refinement mapping Real Time TLA Hyperbook
seL4 comprehensive formal verification OS microkernel assumptions assembly boot code hardware machine checked refinement verification paper Klein trusted computing base exact theorem functional correctness
OMG SACM 2.3 Structured Assurance Case Metamodel specification claims artifact evidence argument ISO official
NASA systems engineering handbook verification validation bidirectional requirements traceability matrix 2016 rev 2 NASA official
Rocq 9.1.0 proof handling managing proofs Admitted Print Assumptions rocq-prover.org/doc/V9.1.0
site:lean-lang.org/doc/reference/4. Lean reference 4.30 Validating a Lean Proof sorry axiom propext Kernel
NASA systems engineering handbook revision 2 2016 pdf section 5.3 product verification 5.4 validation traceability matrix appendix D E
Abadi Lamport existence of refinement mappings 1991 abstract refinement mapping stuttering actions specification invariants
SACM 2.3 standard AssertedEvidence AssertedInference Claim ArtifactReference asCited assumed axiomatic OMG SACM
Klein 2009 seL4 theorem 1 if the kernel boots up in an initial state abstract specification machine checked refinement assumption ARM C 8700
site:rocq-prover.org/doc/V9.1.0/refman "Print Assumptions" assumptions used by theorem querying environment
Lean language reference version 4.36.0 validating proofs v4.36.0 lean-lang.org doc reference version
```

Kept primary sources providing checker semantics, explicit theorem/assumption boundaries, a standard evidence representation or V&V guidance. Follow-up searches within documents located “Admitted”, “Print Assumptions”, “sorryAx”, “Theorem 1”, “Theorem 2”, “hardware”, “AssertedEvidence”, “bidirectional traceability” and “intended use”. Generic wikis, personal explainers and reposted copies were excluded when an original or institution-hosted paper was accessible. Version numbers in search strings were discovery probes. Initial Lean 4.32.0 doc URLs yielded no usable text. The 4.36.0 release manual opened successfully and provides the cited semantics. A Rocq credits-page lookup did not establish reuse rights. seL4 was sampled for its explicit three-theorem chain; R0 did not compare every toolchain, reproduce a proof, or audit variant-specific binary assurance.

## Formal methods and assurance search

On the same access date the coordinator issued four web queries, then inspected the manuals and engineering cases. Exact queries follow.

- `site:rocq-prover.org Print Assumptions Admitted Rocq reference manual`
- `site:lean-lang.org reference axioms sorryAx print axioms trusted kernel`
- `site:sel4.systems 2009 formal verification operating system kernel assumptions compiler assembly hardware`
- `site:lamport.azurewebsites.net TLC model checking finite state model`

Direct lookups added the normative OMG SACM 2.3 PDF (find “Argumentation”) and NASA handbook §§5.3 and 5.4. Retained the 2009 and 2014 seL4 papers separately because the trusted boundaries differ. Supplementary texts include the 2014 seL4 study (F09), Lamport’s book chapter 14 and the web edition of the NASA handbook. The comparative matrix uses the release manual for Lean 4.36.0. Selected a finite-state model checker as a comparator for transition invariants, rather than treating every property as a theorem-proving task. R0 did not rebuild seL4, invoke the checkers or measure their automation rates. The engineering cases were selected for interpretability, not to estimate average verification cost.

## Final source and document checks

The coordinator revisited E07, E10, E12 and E15–E20 to check denominators and endpoints, and checked A12 and A16 for limits of the experimental design. An additional classical discovery query, `Langley Simon Bradshaw BACON rediscovering chemistry scientific discovery 1983 original paper BACON.4`, retrieved the authors' IJCAI proceedings (A26). We retained the demonstration as mechanism evidence with a historical target. A parallel query, `King automation science Adam 2009 Science hypothesis generation experimental testing independent human validation PMID`, surfaced the primary abstract but supplied insufficient detail for an independently checked efficacy estimate. The review uses E14 as its physical automation comparator.

A local inventory resolved all nine deliverables from the brief, checked local links and found all seven hypothesis headings in each ARM document. The GitHub API returned untruncated trees for the seven audited repositories at the SHAs in the register. All 30 distinct pinned file paths appear in those trees. Locator checks concern source availability and traceability. They provide no execution or replication evidence.
