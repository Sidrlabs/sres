# Evidence capture CS001-1-RV1: upstream metadata recheck (metadata only, no code execution)

Access time (UTC): see `raw/ACCESS_TIME.txt` (2026-12-02T00:16:55Z). Captured by the SRES research agent for RV-nonblocking item "reproducibility of external search/metadata". Response headers were stripped before commit; status lines are kept in `raw/HTTP_STATUS.txt`. The bodies are the unmodified JSON returned by the API, except for the issue-search file noted below.

| File | Exact request | gh exit / HTTP | Pagination |
|---|---|---|---|
| raw/repo.json | `gh api -i repos/LLM4Rocq/rocq-skills` | 0 / 200 | n/a |
| raw/branch_main.json | `gh api -i repos/LLM4Rocq/rocq-skills/branches/main` | 0 / 200 (commit `11cbe88…`) | n/a |
| raw/commits.json | `gh api -i 'repos/LLM4Rocq/rocq-skills/commits?sha=main&per_page=100'` | 0 / 200 (5 items) | single page (<100) |
| raw/issues_all.json | `gh api -i 'repos/LLM4Rocq/rocq-skills/issues?state=all&per_page=100'` | 0 / 200 (0 items) | single page |
| raw/pulls_all.json | `gh api -i 'repos/LLM4Rocq/rocq-skills/pulls?state=all&per_page=100'` | 0 / 200 (0 items) | single page |
| raw/releases.json | `gh api -i 'repos/LLM4Rocq/rocq-skills/releases?per_page=100'` | 0 / 200 (0 items) | single page |
| raw/tags.json | `gh api -i 'repos/LLM4Rocq/rocq-skills/tags?per_page=100'` | 0 / 200 (0 items) | single page |
| raw/forks.json | `gh api -i 'repos/LLM4Rocq/rocq-skills/forks?per_page=100'` | 0 / 200 (1 item) | single page |
| raw/community.json | `gh api -i repos/LLM4Rocq/rocq-skills/community/profile` | 0 / 200 | n/a |
| raw/advisories.json | `gh api -i 'repos/LLM4Rocq/rocq-skills/security-advisories?per_page=100'` | 0 / 200 (0 items) | single page |
| raw/license.json | `gh api -i repos/LLM4Rocq/rocq-skills/license` | 0 / 200 | n/a |
| raw/rocqmcp_documented.json | `gh api -i repos/rocq-mcp/rocq-mcp` (README L52 link target) | 1 / 404 | n/a |
| raw/llm4rocq_mcp.json | `gh api -i repos/LLM4Rocq/rocq-mcp` | 0 / 200 | n/a |
| raw/llm4rocq_mcp_tags.json | `gh api -i 'repos/LLM4Rocq/rocq-mcp/tags?per_page=100'` | 0 / 200 (4 items) | single page |
| raw/pypi_*_{json,simple}.body, raw/pypi_status.txt | `curl -s -o … -w '%{http_code}' https://pypi.org/pypi/<name>/json` and `https://pypi.org/simple/<name>/` for rocq-mcp, rocq_mcp, rocqmcp, coq-mcp | all HTTP 404 | n/a |
| raw/search_issues_rocq-skills.json | `gh search issues "rocq-skills" --limit 100 --json url,title,repository,createdAt,body` | exit 0, 75 items | limit 100 not reached |
| raw/search_issues_check_axioms_rocq.json | `gh search issues "check_axioms.sh rocq" --limit 100 --json url,title,repository,createdAt` | exit 0, 0 items | — |
| raw/search_issues_LLM4Rocq.json | `gh search issues "LLM4Rocq" --limit 100 --json url,title,repository,createdAt` | exit 0, 7 items | — |

## Notes

- **Issue-search triage.** GitHub search tokenises `rocq-skills` into separate terms. Of the 75 hits, **0** contain the literal string `rocq-skills` and **0** contain `LLM4Rocq/rocq-skills` in title or body (case-insensitive substring test). Issue bodies are not committed, to keep third-party text out of the repository; the committed file stores url, title, date, repo and the two boolean flags. A replay of the command reproduces the bodies.
- **What these captures do and do not show.**
  - The PyPI 404 results describe the state at the access time only. They are **not** evidence about earlier PyPI history.
  - Search results depend on GitHub's index. Zero relevant hits is absence of evidence, not proof of novelty.
- **Digests.** `SHA256SUMS` covers every file in `raw/`.
Verify: `cd raw && sha256sum -c ../SHA256SUMS`.
