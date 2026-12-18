# Decisions

Date: 2026-12-18

## D-001 — Do not mutate operational state before the safety archive exists

**Decision:** Preserve `signals.json`, `users.json`, and all other operational state. Do not run Phase 7 clean-start/reset.

**Reason:** The execution environment does not expose an annotated-tag creation operation. The mandatory `legacy-archive-2026-12-18` safety tag and checksum-verified state archive have not been created. Resetting without that backup would violate the explicit phase gate and could destroy the only recoverable history.

## D-002 — No strategy promotion or performance claim

**Decision:** Keep the existing system unvalidated; do not describe any strategy as meeting the acceptance targets.

**Reason:** No repository test suite, backtest, OHLCV ingestion, funding alignment, sealed OOS holdout, leak test, bootstrap, or CI run was executed in this environment. Historical figures in existing documentation are repository claims, not independently reproduced evidence for this assignment.

## D-003 — Do not broaden trading capability

**Decision:** No real order execution, exchange credentials, Telegram secret access, risk loosening, or production signal enablement is introduced.

**Reason:** The assignment is signal-generation and paper-trading only, and the execution environment cannot verify the full runtime.

## D-004 — Stop at Phase 0 gate

**Decision:** Continue only read-only reconnaissance and record capability boundaries. Do not begin Phase 1 or later phases until an environment with tag creation, state export/checksum, project checkout, package installation, executable tests, and CI dispatch/readback is available.

**Reason:** The operating contract requires each phase gate to be evidenced before proceeding. Treating missing evidence as success would fabricate completion.
