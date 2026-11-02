---
title: "run-in-roblox - old runner requiring a compatibility gate"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# run-in-roblox - old runner requiring a compatibility gate

**Type:** CLI that launches Studio for script execution. **Disposition:** Defer new adoption; compare existing official testing surfaces first.

## Source-backed capability and maintenance correction
run-in-roblox launches a place/model/script inside Studio and pipes output to the command line. The inspected repository is not archived, but its default-branch revision is from 2020-07-20. The repository push timestamp is newer and is not equivalent to a current implementation revision or a validated modern Studio release.

## Original SMASH fit assessment
The concept is useful: an automated build should receive machine-readable test evidence. The current fit is uncertain because Studio startup, authentication and test-session behavior can change independently of a small runner. Prefer investigating already available official MCP/testing capabilities before adding a stale launch bridge.

Separate process completion from test completion. A launched editor, empty output or clean wrapper exit does not prove the intended script ran in the intended place. A robust protocol needs a unique run identifier, explicit start/end receipt, test counts and failure state. It also needs a bounded timeout and must not close an unrelated Studio window owned by the user.

## Exact proposed pilot
Only if a clear gap remains, use a disposable place and a harmless test script that emits a unique identifier and result. Verify a successful run, an intentional script error, missing place, bad script path and hung script. Capture which process/window was created and how it is cleaned up. Repeat with paths containing spaces, since this workspace uses them. Do not use the live SMASH place as the compatibility probe.

## Failure and acceptance
Fail if cleanup targets all Studio processes, errors disappear, a stale result is reused or the runner assumes an authenticated background editor is available. Accept only after current-version evidence establishes the narrow use case. Maintain the old runner assessment as a compatibility warning rather than deleting history; future readers must understand why a popular tutorial's setup was not chosen.

## Claude task prompt
“Prove the runner executed the intended fixture and returned the intended result. If current official tools meet the need, avoid introducing this additional legacy dependency.”

## Source, maintenance and cost receipt

- [rojo-rbx/run-in-roblox pinned README](https://github.com/rojo-rbx/run-in-roblox/blob/40fb70c0f76d0e47aa497d32669c30732d40f551/README.md); revision `40fb70c0f76d0e47aa497d32669c30732d40f551`, 2020-07-20T04:48:30Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.
- [Roblox primary documentation](https://create.roblox.com/docs/studio/testing-modes); checked 2026-10-24. Creator-docs path history 784c5e217446c65958d5d84f5c5f1d127951a8d7, 2026-10-13; live page checked 2026-10-24.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Official Studio MCP - verify the actual session](01%20Official%20Studio%20MCP%20-%20verify%20the%20actual%20session.md) · [TestEZ - legacy framework with an archived upstream](14%20TestEZ%20-%20legacy%20framework%20with%20an%20archived%20upstream.md) · [GitHub Actions - reproducible checks separated from deployment](20%20GitHub%20Actions%20-%20reproducible%20checks%20separated%20from%20deployment.md) · [Read-only to reviewed change - a small engineering evidence loop](../Workflows/W01%20Read-only%20to%20reviewed%20change%20-%20a%20small%20engineering%20evidence%20loop.md) · [Research index](../INDEX.md)
