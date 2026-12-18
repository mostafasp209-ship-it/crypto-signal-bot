# Execution report — 2026-12-18

Repository: https://github.com/mostafasp209-ship-it/crypto-signal-bot
Branch: `main`
Initial observed HEAD: [`c04a219db21c1c195e27e6de2f6105fd093c56cc`](https://github.com/mostafasp209-ship-it/crypto-signal-bot/commit/c04a219db21c1c195e27e6de2f6105fd093c56cc)
Latest report commit: [`4cddd1bbf40488aea767520a7efdfbd975644629`](https://github.com/mostafasp209-ship-it/crypto-signal-bot/commit/4cddd1bbf40488aea767520a7efdfbd975644629)

## Executive verdict

**NOT READY.**

This is a capability-bounded execution report, not a completed quant rebuild. Phase 0 reconnaissance was partially completed, but its mandatory archive-tag/checksum gate could not be passed. Under the user's gate rule, Phases 1–9 were not started. No strategy has been validated against the acceptance criteria. No operational state was reset.

The precise capability limitations are recorded in [capabilities.md](capabilities.md); phase status is tracked in [PROGRESS.md](PROGRESS.md); conservative choices are in [DECISIONS.md](DECISIONS.md).

## A. Audit findings and fixes

A full forensic audit was **not performed**. The following are preliminary, source-backed observations from the files read; they are not a complete audit and no fixes were applied.

| ID | Evidence | Severity | Observation | Required follow-up |
|---|---|---|---|---|
| P0-01 | [bot.yml](../.github/workflows/bot.yml) | High | Workflow grants `contents: write` and `actions: write`; least-privilege scope has not been justified. | Inspect all workflows and reduce permissions to the minimum after testing. |
| P0-02 | [bot.yml](../.github/workflows/bot.yml) | High | Workflow persistence step uses `git commit ... || true` and rebases with `-X theirs`; this can mask commit failure and resolve conflicts by preferring generated state. | Replace with explicit checked outcomes and safe conflict handling; add failure-path tests. |
| P0-03 | [bot.yml](../.github/workflows/bot.yml) | Medium | Actions are referenced by movable major tags (`checkout@v4`, `setup-python@v5`, `setup-uv@v5`), not immutable commit SHAs. | Pin verified action SHAs and document update procedure. |
| P0-04 | [README.md](../README.md), [bot.yml](../.github/workflows/bot.yml) | Medium | README describes 15-minute scanning; current workflow schedule is hourly (`7 * * * *`). | Reconcile documentation and actual scheduling intent. |
| P0-05 | [POSTMORTEM_2026-11-01.md](../POSTMORTEM_2026-11-01.md), [STRATEGY_V5.md](../STRATEGY_V5.md) | High | Repository documents prior severe negative performance and later positive strategy-lab figures, but this assignment did not reproduce raw inputs or calculations. | Treat all historical figures as unverified until reproducible datasets, code, costs and trial ledger are independently run. |
| P0-06 | [README.md](../README.md) | High | README describes `signals.json` and `users.json` as runtime state; workflow writes both back to the same source branch. This creates a state-in-git and concurrency/recovery surface. | Design transactional persistence, backup/restore and idempotent restart tests before reset. |

No critical/high finding was marked fixed. Source code, tests, configuration and operational state were not changed.

## B. Architecture and responsibilities

Not rebuilt. Repository's README describes a concentrated architecture in which `bot.py` handles scanning, signal creation and TP/SL management; `panel.py` handles Telegram panel polling; `signals.json` and `users.json` persist state. The workflow runs bot and panel tasks and commits state files back to `main`.

A target architecture with a shared candle-close engine, exchange adapter, strategy interface, independent risk layer, execution simulator, lifecycle store and Telegram notifier remains unimplemented and unverified.

## C. Strategies tested

**None by this execution.** No parameters, assets, timeframes or periods were run. Trial count for this assignment: **0 observed executions**. This does not imply the repository has no prior research scripts or historical trials.

The repository's [STRATEGY_V5.md](../STRATEGY_V5.md) records an EMA20/50 + EMA100 filter family and reports historical lab figures, but those figures were not independently reproduced and are not admissible OOS results for this assignment.

## D. Candidate comparison

No candidate comparison can be truthfully populated. No trade log, point-in-time OHLCV, funding series, cost model, sealed OOS holdout or fold results were executed.

| Candidate | OOS completed trades | Wins / denominator | Win rate + Wilson CI | Avg win/loss | Net expectancy (R) | PF | Net return | Max DD | Sharpe | Costs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| No candidate evaluated | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |

## E. Selection and acceptance targets

**Selected strategy: none.** No strategy is approved or presented as proven. Production signal enablement is not authorized by this report.

| Acceptance target | Status | Evidence |
|---|---|---|
| Completed round-trip after all costs | NOT VERIFIED | No simulator run |
| Win rate >80%, numerator/denominator and Wilson lower bound | NOT VERIFIED | No OOS trade sample |
| Realized avg win / avg loss >=1:1 | NOT VERIFIED | No OOS trade sample |
| Planned cost-adjusted R:R | NOT VERIFIED | No execution model |
| >=100 completed OOS trades/year | NOT VERIFIED | No OOS period |
| >=100 total OOS trades (>=200 preferred) | NOT VERIFIED | No OOS period |
| Net expectancy >0R | NOT VERIFIED | No OOS trade log |
| Positive expectancy in majority of folds and >=2 regimes | NOT VERIFIED | No walk-forward folds/regime labels |
| Six leak/sanity tests | NOT RUN | No research runtime |

**Mathematical reality check:** at 1:1 R:R, break-even win rate is ((1 + cost_{R})/2). A true 80% win rate at >=1:1 implies approximately +0.6R expectancy per trade before costs. That is an extraordinary edge and must be treated as suspect until all six leak tests pass. No result near this threshold was generated or claimed here.

## F. Files created/changed/removed and commits

Only three report files were created; no existing source, tests, configuration, workflows, secrets or operational state files were changed or removed.

| File | Commit |
|---|---|
| [reports/capabilities.md](capabilities.md) | [`835c1b70e60c270c5a5b7762ba2c906d0e30bccf`](https://github.com/mostafasp209-ship-it/crypto-signal-bot/commit/835c1b70e60c270c5a5b7762ba2c906d0e30bccf) |
| [reports/PROGRESS.md](PROGRESS.md) | [`b32238ff8b1006f98e49506f41840e7de449006b`](https://github.com/mostafasp209-ship-it/crypto-signal-bot/commit/b32238ff8b1006f98e49506f41840e7de449006b) |
| [reports/DECISIONS.md](DECISIONS.md) | [`4cddd1bbf40488aea767520a7efdfbd975644629`](https://github.com/mostafasp209-ship-it/crypto-signal-bot/commit/4cddd1bbf40488aea767520a7efdfbd975644629) |
| [reports/final_report.md](final_report.md) | Created in the commit containing this report (see repository history). |

No branches were deleted. No annotated archive tag was created. No operational state was archived or reset.

## G. Tests and CI

- Project tests run locally: **0** (no repository checkout or shell).
- Python compile checks: **0**.
- Project package installation: **0**.
- GitHub Actions dispatch: unavailable.
- Commit-scoped workflow-run lookup for the initial HEAD and `push` event returned an empty list. This does not establish a successful or failed CI run.
- No CI run URL or green conclusion is claimed.

## H. Operational behavior and failure modes

No runtime code was changed. No Telegram message was sent. No exchange order was placed. No paper position was opened or closed. Existing `signals.json` and `users.json` were deliberately preserved.

No restart, corruption recovery, duplicate-event, TP/SL ambiguity or idempotency test was executed.

## I. Unresolved issues

1. Annotated tag creation is not exposed by the connected GitHub toolset; archive gate is blocked.
2. No project-mounted checkout, shell, package manager or CCXT runtime is available.
3. No executable access to public exchange OHLCV/funding APIs is available in this environment.
4. GitHub Actions can be read only in a limited commit-scoped manner; dispatch is unavailable.
5. GitHub secret-name enumeration is unavailable; no secret values were accessed.
6. Repository metadata reports 17 open issues, but the available issue search returned an empty result; issue inventory remains unresolved.
7. Full code/config/workflow/test/data audit, research, strategy selection, production rebuild, reset and verification remain outstanding.

## J. Verdict

**NOT READY.**

The project has not passed the mandatory Phase 0 safety gate, and engineering or strategy acceptance has not been demonstrated. This verdict reflects missing execution and validation evidence, not a claim that the repository cannot be improved. The safe action is to preserve all operational state and keep strategies unvalidated until a capable execution environment completes the gated work.
