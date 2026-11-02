---
title: "TestEZ for focused Roblox logic contracts"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# TestEZ for focused Roblox logic contracts

## Evidence and fit

The official [TestEZ repository](https://github.com/Roblox/testez) describes a BDD-style Roblox testing framework. Its [running-tests guide](https://roblox.github.io/testez/getting-started/running-tests/) documents the bootstrap entry point. The [engineering maintenance audit](../Roblox%20Engineering%20and%20Optimization/Candidates/14%20TestEZ%20-%20legacy%20framework%20with%20an%20archived%20upstream.md) verified GitHub metadata: the upstream is archived, with inspected default-branch revision dated 2023-01-30. Treat TestEZ as a legacy compatibility option and defer new adoption, not as an actively maintained default. No installed copy or execution was verified.

## Proposed adoption trial

If an existing pinned TestEZ suite already works, select a pure decision contract from combat, such as whether an ability request is accepted given cooldown, state and ownership. Otherwise compare current supported testing surfaces before adding this archived dependency. Separate decisions from presentation and external services. Include boundary values and duplicate activation attempts. Expected results should come from the approved design, not copying the function into the test.

In SMASH, retrieve the current scoped control limits before writing expectations. Old global G-only shorthand must not erase later M1, parry and brief grab exceptions. A test of stale rules can confidently preserve the wrong behavior. Record the note date and actual implementation revision that informed the case.

## Acceptance and limits

Pass when the suite catches a deliberately wrong boundary and reports a clear contract violation. Fail if every dependency is mocked so aggressively that the relevant failure cannot occur, or if a unit result is advertised as proof of native collision or networking. Engine-dependent cases still need their actual environment: multi-client ownership, animation priority, streaming and input timing are not established by a pure function test.

Before retaining a legacy suite, inspect the exact revision, license and runner compatibility. Archive status does not prove unusability, but someone must own compatibility and migration. The historical CI route is not current support evidence. Keep tests out of production execution paths unless deliberately designed otherwise. This research adds no package or live script change.

**Pilot prompt:** Extract one current gameplay decision contract without changing behavior. Propose boundary and duplicate-request tests, identify which dependencies are real or simulated, and reserve native-client acceptance for the behavior those tests cannot establish.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Selene for Roblox-aware static diagnostics](C16%20Selene%20for%20Roblox-aware%20static%20diagnostics.md), [GitHub Actions for scoped repeatable checks](C08%20GitHub%20Actions%20for%20scoped%20repeatable%20checks.md), [Native combat QA from contract to player evidence](W01%20Native%20combat%20QA%20from%20contract%20to%20player%20evidence.md)
