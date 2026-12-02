# SRES-authored helper (not upstream code). Regenerates FILE_REGISTER.tsv from `git ls-tree -r -l` of the pinned target plus reviewer annotations.
# Usage: python3 gen_file_register.py OUT.tsv   (expects a clone of LLM4Rocq/rocq-skills at /tmp/rocq-skills; edit REPO otherwise)
import subprocess, sys
REPO="/tmp/rocq-skills"; SHA="11cbe8807e6e572530bd56905e65b6861ec47dd3"
BASE=f"https://github.com/LLM4Rocq/rocq-skills/blob/{SHA}/"
out=subprocess.check_output(["git","-C",REPO,"ls-tree","-r","-l",SHA],text=True)
meta={
".claude-plugin/marketplace.json":("config","Marketplace manifest; declares plugin 'rocq' v0.1.0, source ./plugins/rocq; description claims 'guardrails'.","L1-L17","D14"),
"LICENSE":("legal","Apache License 2.0 full text; copyright placeholder not filled. Contradicts README 'MIT licensed'.","L1-L201","D16a"),
"README.md":("docs","Top-level claims: host-agnostic, 'axiom checking', 'safety guardrails', MCP install via 'uvx rocq-mcp', link https://github.com/rocq-mcp/rocq-mcp (404 on 2026-12-01), compatibility table, 'MIT licensed'.","L3-L6; L17; L50-L71; L73-L81; L89-L91","D12a D14 D16a"),
"plugins/rocq/.claude-plugin/plugin.json":("config","Plugin manifest name 'rocq' v0.1.0; 'MCP-first, scripts fallback'.","L1-L6","—"),
"plugins/rocq/README.md":("docs","Claude Code adapter description; 'MCP tools are normative'; guardrail scope and override variables; env vars set by bootstrap.","L1-L6; L64-L75; L77-L94; L95-L104","D14 D16f"),
"plugins/rocq/agents/admitted-filler-deep.md":("source:instruction","Subagent (model: opus). Claims engine enforces snapshot/budgets; lists check_axioms.sh as 'Verify no axioms'; MCP canary fallback to scripts+coqc.","L4-L5; L22-L26; L61; L73-L76; L94","D10 D13a D13b"),
"plugins/rocq/agents/axiom-eliminator.md":("source:instruction","Subagent (model: opus). Audit via rocq_query Print Assumptions or check_axioms.sh 'file-wide audit'; fallback to check_axioms.sh when MCP missing; standard-axiom list incl. Rdefinitions.","L16-L23; L78-L87; L104","D06 D10"),
"plugins/rocq/agents/proof-golfer.md":("source:instruction","Subagent (model: opus). Uses find_golfable.py; 3 hunks x 60 lines; canary degrades to syntactic patterns.","L16-L19; L27-L29; L64-L70","D15a"),
"plugins/rocq/agents/proof-repair.md":("source:instruction","Subagent (model: sonnet). Input errorType schema incl. synth_instance (never produced by parse_rocq_errors.py); unified-diff-only output.","L10-L20; L41-L56","D15b"),
"plugins/rocq/commands/autoformalize.md":("source:instruction","Unattended claim extraction + draft + autoprove; default --rigor=sketch; stop rules; no explicit axiom check step.","L21-L34; L36-L49","D16b"),
"plugins/rocq/commands/autoprove.md":("source:instruction","Autonomous cycles; default --commit=auto; rocq_verify in Work phase; deep safety coercions (agent-mediated).","L20-L46; L67-L74; L112-L120","D10 D16b"),
"plugins/rocq/commands/checkpoint.md":("source:instruction","Gate-like save point: per-file compile, project build, 'bash check_axioms.sh .' OR Print Assumptions, admitted_analyzer summary, commit. Only build failure is stated to block.","L24-L51; L35-L39; L69-L74","D10"),
"plugins/rocq/commands/doctor.md":("source:instruction","Diagnostics; MCP version check 'uvx --version rocq-mcp' vs PyPI; plugin structure check expects executable scripts.","L29-L52; L54-L65","D12a D12c"),
"plugins/rocq/commands/draft.md":("source:instruction","Skeleton drafting; output path restrictions (agent-mediated); undefined --presentation.","L21-L39; L89; L91-L99","D16d"),
"plugins/rocq/commands/formalize.md":("source:instruction","Draft + guided prove; rigor table (checked/axiomatic/sketch) incl. undefined 'ledger'; own 4-name standard axiom whitelist; 'Always run check_axioms.sh --report-only OR Print Assumptions'.","L57-L63; L82; L84-L88","D06 D10 D16d"),
"plugins/rocq/commands/golf.md":("source:instruction","Golfing; 'Instant Wins (Always Apply)'; compile-verified apply; find_golfable.py.","L32-L45; L46-L56","D15a"),
"plugins/rocq/commands/learn.md":("source:instruction","Teaching/exploration; read-only by default; undefined --presentation.","L37-L76; L80","D16d"),
"plugins/rocq/commands/prove.md":("source:instruction","Guided cycles; header fence and deep-mode safety (agent-mediated); completion prompts checkpoint.","L62-L93; L118-L130; L160-L164","D13a D16b"),
"plugins/rocq/commands/refactor.md":("source:instruction","Strategy-level refactor; refuses files with Admitted/build errors (agent-mediated).","L32-L54","—"),
"plugins/rocq/commands/review.md":("source:instruction","Read-only review; 'Non-destructive: Files are restored after analysis' (vestigial); axiom check via check_axioms.sh --report-only OR Print Assumptions; output template pre-filled 'Standard axioms only'.","L11; L67-L74; L89-L90","D04 D10 D16b D16c"),
"plugins/rocq/hooks/bootstrap.sh":("source:hook","SessionStart hook: persists ROCQ_PLUGIN_ROOT/ROCQ_SCRIPTS/ROCQ_REFS/ROCQ_PYTHON_BIN into CLAUDE_ENV_FILE if set; silent no-op otherwise.","L1-L28","D16f"),
"plugins/rocq/hooks/guardrails.sh":("source:hook","PreToolUse(Bash) hook: regex guards for git push/amend/gh pr create (policy ask|allow|block). The bypass token is honoured only under ask, for collaboration ops. Destructive git ops are never bypassable. Early exit 0 when disabled, the command is empty/unparsable, or the cwd is not a Rocq project. Push check skipped if the command also matches stash..push (L103).","L5; L8-L25; L28-L45; L64-L67; L76-L98; L100-L149","D14 H-14a"),
"plugins/rocq/hooks/hooks.json":("config","Registers bootstrap.sh on SessionStart matcher 'startup' and guardrails.sh on PreToolUse matcher 'Bash'.","L1-L13","D14 D16f"),
"plugins/rocq/lib/scripts/admitted_analyzer.py":("source:script","Lexical Admitted/admit finder; silently skips unreadable/non-UTF-8 files; exit 1 on findings and on 'no .v files'; --report-only maps both to 0.","L30-L36; L44-L84; L150-L168","D09 D11"),
"plugins/rocq/lib/scripts/check_axioms.sh":("source:script","CORE AUDIT TARGET. Declaration-gated lexical scan for Axiom/Parameter/Conjecture lines; no-op per-declaration loop; short-name allowlist; suppressed grep errors; 'Standard axioms only' exit 0 on no finding.","L1-L18; L25-L30; L38; L41-L50; L54-L60; L62-L69; L72-L83; L86-L97","D01 D02 D03a D03b D04 D05a D07a D07b D07c D08 H-08a H-44"),
"plugins/rocq/lib/scripts/find_golfable.py":("source:script","Line-pair golf pattern detector; --filter-false-positives parsed but unused; fixed placeholder suggestions.","L12-L118; L126-L131","D15a"),
"plugins/rocq/lib/scripts/find_usages.sh":("source:script","grep usage finder; name interpolated as regex. The comment filter grep -v '^\\s*(\\*' is applied to 'path:line:text' output, whose lines start with the path, so comment lines are not filtered (D15d).","L10-L18","D15d"),
"plugins/rocq/lib/scripts/parse_rocq_errors.py":("source:script","coqc error parser to JSON; categories differ from the proof-repair schema; warnings parsed as records; no file in the repo references it (does not prove non-use by hosts/users).","L15-L51; L54-L77","D15b"),
"plugins/rocq/lib/scripts/smart_search.sh":("source:script","Performs a local grep search over .v files, then prints suggestions for stdlib search. The header claims a coqc + Search stdlib search and a '--dir=' option; the code uses a positional dir.","L2-L12; L14-L32","D15c"),
"plugins/rocq/skills/rocq/SKILL.md":("source:instruction","Core skill: activation description; 'sound' claim; operating profiles; invocation contract (--report-only semantics); Quality Gate (compile, zero Admitted, Print Assumptions, rocq_verify); 5-name standard-axiom list.","L3; L14; L20; L115-L150; L166-L184; L206-L217","D06 D09 D10 D16e"),
"plugins/rocq/skills/rocq/references/admitted-filling.md":("source:instruction","Admitted-filling workflow; MCP-first; no-MCP fallback by editing and coqc.","L5-L22; L97-L113","—"),
"plugins/rocq/skills/rocq/references/axiom-elimination.md":("source:instruction","Standard vs custom axioms table (incl. JMeq_eq, reals); counts Hypothesis as custom; verification via Print Assumptions or check_axioms.sh presented side by side.","L5-L41","D03b D06 D10"),
"plugins/rocq/skills/rocq/references/compilation-errors.md":("source:instruction","Error guide and build commands; no verification guarantees.","L1-L175","—"),
"plugins/rocq/skills/rocq/references/compiler-guided-repair.md":("source:instruction","Repair loop guidance; error categories (unable_to_unify, universe_inconsistency) not matching parser output.","L16-L36","D15b"),
"plugins/rocq/skills/rocq/references/coq-stdlib-guide.md":("source:instruction","Stdlib navigation; Coq.* names (Rocq 9 naming drift to be checked in CS001.2).","L1-L123","—"),
"plugins/rocq/skills/rocq/references/cycle-engine.md":("source:instruction","Shared engine semantics: MCP-first, verify via rocq_verify, deep-mode snapshot 'git stash push -m' (not path-scoped), regression definition, guardrail list.","L11-L35; L67-L75; L99-L125; L149-L155","D10 D13a D13b D16b"),
"plugins/rocq/skills/rocq/references/proof-golfing-patterns.md":("source:instruction","Golf patterns; contains unverified tactic-behaviour claims (e.g. reflexivity handles intros) to be checked if relevant.","L1-L158","—"),
"plugins/rocq/skills/rocq/references/proof-golfing.md":("source:instruction","Golf policy; 'Always Apply' tiers; '93% false positive' figure without source.","L24-L69","—"),
"plugins/rocq/skills/rocq/references/proof-templates.md":("source:instruction","Admitted-stubbed templates; no verification claims.","L1-L169","—"),
"plugins/rocq/skills/rocq/references/rocq-mcp-tools-api.md":("source:instruction","MCP API reference: rocq_query params omit 'file' mode; no rocq_assumptions; rocq_verify problem_statement 'Original problem file'.","L5-L16; L97-L115; L142-L163","D12b"),
"plugins/rocq/skills/rocq/references/rocq-phrasebook.md":("source:instruction","Math-to-Rocq phrasebook; no verification claims.","L1-L120","—"),
"plugins/rocq/skills/rocq/references/subagent-workflows.md":("source:instruction","Subagent dispatch guidance; MCP canary fallback to scripts+coqc.","L23-L65","D10"),
"plugins/rocq/skills/rocq/references/tactic-patterns.md":("source:instruction","Tactic lookup tables; no verification claims.","L1-L119","—"),
"plugins/rocq/skills/rocq/references/tactics-reference.md":("source:instruction","Tactics reference incl. 'Print Assumptions thm. (* Check axiom usage *)'.","L132-L142","—"),
}
rows=["path\tblob\tmode\tbytes\tlines\tclass\tstatus\tevidence_locator\tdefects\tnotes"]
n=0
for line in out.strip().splitlines():
    left,path=line.split("\t"); mode,typ,blob,size=left.split()
    lines=subprocess.check_output(["git","-C",REPO,"show",f"{SHA}:{path}"]).count(b"\n")
    cls,notes,loc,defs=meta[path]
    rows.append("\t".join([path,blob,mode,size,str(lines),cls,"reviewed-full",BASE+path+" ("+loc+")",defs,notes]))
    n+=1
assert n==len(meta)==44, (n,len(meta))
open(sys.argv[1],"w").write("\n".join(rows)+"\n")
print(n,"rows")
