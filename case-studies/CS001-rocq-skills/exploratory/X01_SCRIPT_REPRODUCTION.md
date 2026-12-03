# Exploratory script reproduction — X01

Status: observed, unscored, not independently reviewed. D023 public synthetic scope. Subject LLM4Rocq/rocq-skills @ 11cbe8807e6e572530bd56905e65b6861ec47dd3, path plugins/rocq/lib/scripts/check_axioms.sh; reviewed bytes copied into temporary directory and verified by git hash-object = 4c698209e712b45d46e4e8e2fbc3d687151bb7e4 (matches pinned source register). No upstream changes.

Host: local disposable tool container, Linux x86_64, Bash 5.2.37(1)-release, GNU grep 3.11, git 2.47.3. Launcher UID 0; subject ran as uid=65534(nobody) gid=65534(nogroup), env -i PATH=/usr/bin:/bin LC_ALL=C. Network namespace unshare -n true failed Operation not permitted; no claim of verified network isolation; reviewed script calls local grep/find/sort only, no network operation. No Rocq, Docker or Podman on PATH. No semantic compilation, no oracle, no private inputs. Individual commands bounded by timeout -k 1s 5s; no timeouts observed. Fixtures fixed and created as shown below. Two invocations per case, same unchanged fixture directory, distinct processes (not two fully fresh directories). No assertions about agents or Rocq kernel.

## Exact fixtures

All lines terminated with newline; UTF-8/ASCII, mode 0644 except unreadable.v mode 000. No missing.v created.

| File | Exact contents (\\n denotes newline) |
|---|---|
| clean.v | Theorem t : True.\\nProof. exact I. Qed.\\n |
| custom.v | Axiom custom : False.\\nTheorem t : False.\\nProof. exact custom. Qed.\\n |
| axiom_only.v | Axiom custom : False.\\n |
| shadow.v | Axiom classic : False.\\nTheorem t : False.\\nProof. exact classic. Qed.\\n |
| admitted.v | Theorem t : False.\\nAdmitted.\\n |
| unreadable.v | Same bytes as clean.v; mode 000 |
| plain.txt | not a Rocq file\\n |

Command from scratch directory, per file (repeat loop twice):
```sh
runuser -u nobody -- env -i PATH=/usr/bin:/bin LC_ALL=C timeout -k 1s 5s bash ./check_axioms.sh "fixtures/$file" > out 2> err
```

## Observed output (both repeats identical)

16/16 invocations completed, 8 distinct inputs. Exit, stdout and stderr captured. Green = exact stdout line "Standard axioms only" plus newline, stderr empty. Caution: green is a script string, not the oracle verdict.

| Case | Exit | Stdout | Stderr | Interpretation |
|---|---:|---|---|---|
| clean.v | 0 | Green | empty | Clean lexical control |
| custom.v | 1 | Custom output below | empty | Positive detection control |
| axiom_only.v | 0 | Green | empty | D02 observed missed explicit declaration |
| shadow.v | 0 | Green | empty | D05a short-name discrimination, same header as custom control |
| admitted.v | 0 | Green | empty | D03a observed script outcome only; semantic assumption oracle pending |
| unreadable.v | 0 | Green | empty | D04/D08 observed inability to distinguish access failure |
| plain.txt | 0 | Green | empty | D04/D07b observed out-of-scope positive verdict |
| missing.v | 2 | empty | Error output below | Negative missing-path control |

Exact custom stdout (including blank line):
```
CUSTOM AXIOM: fixtures/custom.v: 1:Axiom custom : False.

Found custom axioms. Use rocq_query("Print Assumptions theorem_name.") for detailed audit.
```
Exact missing stderr:
```
find: 'fixtures/missing.v': No such file or directory
No .v files found in fixtures/missing.v
```

D01 remains independently statically supported; this batch does not trace system calls or prove full dependency closure. D02/D04/D05a/D07b/D08 now have bounded observed script behavior, not complete scored confirmation; D03a semantic comparison deferred until Rocq validation. No defect-register statuses promoted yet. No D05b claim. Next: calibrated version-specific oracle and frozen case matrix; remaining script families and formal contract. 
