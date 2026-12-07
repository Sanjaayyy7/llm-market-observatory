# Shared assistant handoff

## Current ownership (2026-11-18, end of session)

- **Writer: Claude Code.** The main session acts as the co-founder; builders are Sonnet subagents, reviewers are Opus subagents. `main` matches `origin/main` at `24141aa` plus this handoff commit. No open branches or worktrees.
- Codex has not written since `b8c64b6`. Never run two writers on this checkout or `data/warehouse.duckdb` at once.
- **Start the next session inside the repo** (`cd ~/Projects/llm-market-observatory && claude`). That loads `"agent": "cofounder"` and the repo's GateGuard exemptions from `.claude/settings.json`; a session started in `~` loses both.

## Who did what so far

- **Codex, before this handoff:** one commit, `b41285b` (`docs: establish shared Codex and Claude handoff`, `Agent: Codex`). It touched only docs and process: `AGENTS.md`, one line of `CLAUDE.md`, `docs/HANDOFF.md`, `docs/README.md` and `docs/STATUS.md`. Its earlier audit made no tracked changes.
- **Claude Code:** the rest of the history through `d403154` (about 110 commits). Only 10 carry the `Agent: Claude Code` trailer. The others predate enforcement.
- **From now on** attribution is enforced: `.githooks/commit-msg` (`core.hooksPath` is set in this checkout) rejects commits without `Agent:`, and Codex commits also need `Model: <model id>`. Authors use the noreply email `151817974+Sanjaayyy7@users.noreply.github.com` (owner ruling 1a, 2026-11-18; earlier commits keep the old address, history is not rewritten).

## Project state

- **Public:** repo `Sanjaayyy7/llm-market-observatory` with an About box (description, website, 10 topics), MIT `LICENSE`, `CITATION.cff` and README v2. Site: <https://sanjaayyy7.github.io/llm-market-observatory/>, rebuilt every Monday 06:00 UTC by `refresh.yml` (first hosted run green, bot commit `a1e77d6`).
- **Gates closed:** C0, C1, G0–G9 and Task 12. G5's kill tripped, so there is no market estimate in v1.0. Release R is open.
- **Owner rulings this session:** a public data product, not a hiring portfolio (no drills, no AI-usage document, no hiring framing); the assistant tooling and commit trailers stay public; MIT license; the owner builds a separate showcase site on Vercel in another session, which is out of scope here.
- **Baselines at handoff:** `make ci` → ruff clean, 115 passed, dbt ci `PASS=199`. `make build` → `PASS=204 WARN=1` (the disclosed `crosswalk_coverage_overall`). `make site-test` → 45 passed, locally and in CI. gitleaks clean. Live-site content audit: 118/118 models and 8/8 Adoption events match the data; about 30 recomputed numbers match.

## Next session, in order

1. **Orient:** read STATUS `Now:` and this file, then run `git status -sb` and `gh run list --limit 6`.
2. **Monday refresh check: done 2026-11-28.** The 2026-11-23 scheduled run failed `crosswalk_uncovered_has_reason` (three new in-scope Arena names, not Arena staleness). Fixed in `b649edc` (DECISIONS 2026-11-27); owner approved the push and a manual dispatch; refresh `46202908355`, CI and Pages green, bot commit `264ed46`. Next scheduled run: Monday 2026-11-30. New top-tier names will keep arriving: a failure of this test means seeding a reason row (or mapping the model), not a code bug. The 2026-11-30 run was green (bot commit `a34a84b`).
   - **2026-12-07 run `47884853113` failed `no_stale_source`** (`PASS=203 WARN=1 ERROR=1`). Arena fetch returned `max_date` 2026-11-22; `sla_days` 9, lag 15. The HF commit log shows the last `text`/`text_style_control` updates on 2026-11-23 (data for 2026-11-22) while other configs still update daily, with no rename or notice in the README. Upstream pause, not a fetcher bug; historical max gap is 37 d. Mini-council replan, Task 13 (DECISIONS 2026-12-07; design §10 amended): only a stale LiteLLM blocks publishing. Another stale source is published, marked "(stale)" in the Home stamp, and the run fails at its last step, "Fail if a source is past its freshness SLA". A red run that fails only at that last step means the data was published; check the HF commits (`/api/datasets/lmarena-ai/leaderboard-dataset/commits/main`). The runs turn green on their own once LMArena publishes `text` again.
   - `make site-test` needs Node 24 (`.nvmrc`). The default Node 20 fails 3 Adoption tests on `RegExp.escape`. Use `PATH=~/.nvm/versions/node/v24.20.0/bin:$PATH`.
3. **Release v1.0: done 2026-12-07.** Owner-approved S1: `main` pushed; tag `v1.0` (annotated) at `b9a7415`; refresh dispatches `47905906360` and `47907099723` published data and went red only at the alarm. No GitHub Release was published (optional, not requested).
   - Every Monday: a run that is red only at "Fail if a source is past its freshness SLA" has already published its data; check the HF commits for Arena. A red run at any earlier step means nothing was published: debug it.
   - Notifications (GitHub docs, fetched 2026-12-07): "Notifications for scheduled workflows are sent to the user who initially created the workflow." Delivery follows the owner's Notification settings → System → Actions.
4. **Out of scope here:** the owner's Vercel showcase site. This repo only supplies its data, through the raw URLs in the README's "Get the data" section.

## Codex change record

- **G7 live check.** `gh run list --limit 5` and run details returned `success` for CI `44314513004` and Pages `44314512900` at `bc69e71`. Pages returned `HTTP/2 200` on both passes. Codex read the repo’s `cofounder-gate` and `ponytail` files. `/skills` remains unverified because the Codex TUI and app server exited with `Operation not permitted`.
- **`6daee7d` and `8b3b351`, Adoption.** Added the page, chart components, Home and Methods links, and browser tests. Charts show normalized download paths on both date bases and an event-selectable, same-SDK placebo distribution. The page includes incomplete windows, ratios, the `requests` control, a link to prereg `67fcfb6`, the preregistered Anthropic lag, and the verified missed cuts drawn from the export’s placebo exclusions. The displayed results are descriptive. Independent review inspected the diff and fixtures and prompted clearer disclosures, metric links, and a stronger group-change test. The browser test checks that the domain changes between groups. Exact bin-by-bin comparison remains untested.
- **`ff2b3a1`, Task 11 checkpoint.** From cached inputs, `make build analyze export site` passed with dbt `PASS=202 WARN=1`, six primary and three announcement-date events, and `matches_prereg=true`. Verdict count expected `1`, actual `1`. Playwright `45 passed` at 1280/375 px and in dark mode using cached Chromium and in-memory routes to the built files. Removing the first-cut rule failed with expected `1`, actual `0`. Restoring it passed. `make ci` returned Ruff clean, 125 pytest passes and dbt `PASS=197`.
- **`78330de`, Task 12.** Added `.github/workflows/refresh.yml` for Monday at 06:00 UTC and manual runs. It restores the LiteLLM and raw-input caches, runs `make all`, commits changed site data, and dispatches Pages. Independent review tightened ref-scoped concurrency and disabled persisted checkout credentials. YAML and Bash checks passed. A changed stamp yielded one commit and one mocked dispatch. No data changes yielded zero commits and one mocked dispatch. Simulated build and push failures each yielded zero dispatches. Hosted execution, cache restore, branch protection and whether bot commits keep the schedule active remain unverified. GitHub compares concurrency groups case-insensitively. The layout assumes no case-only alias of `main`.
- **Final co-founder recheck and handoff.** Retried `make all` and the approved docs-only push. LiteLLM Git fetch and the docs push both failed at DNS with Git exit `128`. A subsequent cached `make build` again returned `PASS=202 WARN=1 ERROR=0`. The co-founder’s read-only review checked hosted alternatives. Published CI and Pages build the site. Neither runs `make all` on the local branch. Gitleaks found no leaks in the four implementation and checkpoint commits before this handoff. Attempted remote writes were limited to the approved docs push. This handoff commit updates only HANDOFF and STATUS.

## Claude Code change record (2026-11-18 resume)

- **Review on return.** `d403154..b8c64b6`: all 5 commits carry `Agent: Codex` and `Model: gpt-6.2-sol`. `origin/main` was still `bc69e71`; no tags. No push or tag happened beyond the recorded approval.
- **`fdf1c8a`, Epoch duplicates.** The live fetch broke `unique_stg_epoch__models_model` (Magistral Small 1.1 repeated; Magistral Medium 1.1 with two dates). Staging now collapses copies and drops conflicts; `epoch_crosswalked_model_conflicts` errors if a dropped model is crosswalked.
- **`60818f9`, test harness.** The Codex Adoption test clicked the clean URL `./adoption`, which the stdlib test server 404s (Codex used in-memory routes). It now asserts the href and loads `adoption.html`.
- **`ddfacc3`, live data.** Replay 648 days; same 105 models and 9 cuts; KM 9.522%.
- **`7bcf6dc`, `bd767d2`, review fixes.** Independent Opus review: 0 BLOCK, 5 WARN, 4 fixed, 1 logged below.
- **`2d1603f` (builder, Sonnet), `5c026ab`.** WARN 2 closed: the placebo chart label states its pool (n, min, max) and the test checks it against `placebo.parquet`. Negative control re-run by the co-founder: filter `!==` → fails, restored → passes.
- **Live-site check.** The full Playwright suite against the live Pages URL: 45 passed.
- **Publish (owner S1).** Pushed `bc69e71..9c51754`; CI and Pages green. First `refresh.yml` run green; bot commit `a1e77d6` and its Pages run green. Weekly runs need no further approval; a run that fails stops before commit and dispatch.

- **Live-site content audit (2026-11-18).** Every page, control, chart tooltip and link of the live site checked: all 118 models, all 8 Adoption events and about 30 recomputed numbers match the data. Six wording/definition issues fixed (`56e86a0`).
- **Owner ruling: public data product.** Drills, the drill check and `docs/AI_USAGE.md` removed; planning docs stripped of hiring framing (`3204c79`, `4fdde83`, `9013633`).
- **Repository hardening.** MIT `LICENSE` and project metadata; `fct_arena_rank` and `source_freshness` moved to `marts/`; `make help` (default goal) and `make site-test`; CI now runs the Playwright suite (first hosted run pending); README rewritten as the entry point; docs index brought up to date.

- **Public polish (2026-11-18).** README v2 (data access, field reference, design choices, screenshots) and `CITATION.cff` (`24141aa`); link-preview tags and a tab icon (`7e84501`); Methods now says the daily table holds one row per LiteLLM snapshot day; GitHub About box filled. CI and Pages green.

## Debt (not blocking)
- GitHub's community profile is 42% on purpose: no CONTRIBUTING, code of conduct or issue templates for a solo-maintained data product (independent review, 2026-11-18).
- One automated live-site run logged 14 `<rect> width -67` console errors on Adoption; 5 targeted reproductions (load, full-page capture, 7 widths, dense hover, every event) logged none.

- The order of `epoch_check.json` `spot_check` rows comes from an unordered `select distinct` (`analysis/epoch_check.py:283`, closed G5 code). It churns bytes, not content.
- 11 build-time `npm audit` findings, all accepted (DECISIONS 2026-11-18).
- Scheduled refresh: GitHub disables a public repo's schedule after 60 days without "repository activity" and does not define the term. Weekly bot data commits are the only activity; whether they count is UNVERIFIED. The Methods page shows the stamp age; recover with `gh workflow enable refresh.yml`. No keepalive (DECISIONS 2026-11-18).
- 2 NumPy DeprecationWarnings in `tests/analysis/test_event_study.py`. Coverage (2026-11-18, `uv run --with pytest-cov`, not a project dependency): 85% of `analysis/` + `ingest/` after the `_members` and `listing_lag` tests; the rest is entry points, network loaders and one-line edge branches.
- Earlier audit: incremental replay does not restore missing historical partitions; freshness checks the fetch time, not the age of the last fetch.

## Pitfalls (do not repeat them)

- **Codex sandbox:** plain `uv run` panicked (`Attempted to create a NULL object.`). Use `UV_OFFLINE=1 UV_NO_SYNC=1 uv run …` or `.venv/bin/…`. Network-bound fetches may need the sandbox's network permission.
- Node: `export PATH="$HOME/.nvm/versions/node/v24.20.0/bin:$PATH"`. Never change the default node. Playwright 1.62.1 uses the cached chromium 1234; never download browsers (P3).
- DuckDB: `SET TimeZone='UTC'` before any `::date`. `rel.arrow()` is one-shot, so use `.df()`. It allows a single writer.
- On the `:memory:` ci target, `dbt test --select <one>` errors. Use the full `dbt build --target ci`.
- Never leave uncommitted work while anything else edits the tree. A delegated worker once "reverted" an uncommitted README as churn.
- Public pages: every number comes from `site/src/data`, and no spec-internal text (E-IDs, "my call", gate codes). This caused the G7 BLOCK.
- `mart_cut_audit.lag_days` is announced − observed. Pages show its negative, "days after announcement".
- Plan text froze some numbers (coverage 218/303). Read the live marts.

## Return to Claude Code: review protocol

1. `git log d403154..codex/g12-refresh --format='%h %s%n%(trailers:key=Agent,key=Model)'`: every commit in this handoff should show `Agent: Codex` and `Model: gpt-6.2-sol`.
2. Re-run the gate’s expected commands and negative control as needed for closure. Use `git diff d403154..codex/g12-refresh -- <gate paths>` for an independent review of any changed scope.
3. Check the Codex rows in `docs/DECISIONS.md` (marked `(Codex)`) against the spec and the owner gates. Confirm no push, tag or global install happened without an owner approval recorded here.
