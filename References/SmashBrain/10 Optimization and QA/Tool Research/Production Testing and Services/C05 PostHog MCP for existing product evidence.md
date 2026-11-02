---
title: "PostHog MCP for existing product evidence"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# PostHog MCP for existing product evidence

## Evidence and fit

[PostHog’s MCP documentation](https://posthog.com/docs/model-context-protocol) describes access to analytics, experiments, feature flags and related product data through its hosted endpoint. Tool calls and the endpoint are described separately from product costs; certain AI-powered operations can incur AI spend. This is not evidence of free overall usage or support for replaying the native Roblox client. Parent inventory found a discoverable but uninstalled directory option.

## Proposed adoption trial

A sensible first use is answering one existing product question, not adding every event imaginable. For a reference-review website, ask whether people abandon the clip viewer when media is unavailable. Establish an attempt denominator, a successful playback definition, build version and an explicit missing-data category. A chart without those definitions can tell an attractive but false story.

The agent should first inspect the available event schema, then propose the smallest query. It should explain why each field matters and which user groups are excluded. Do not combine changed event definitions across releases as though they were the same measurement. If the needed event was never captured, record the gap rather than fabricating a retrospective answer.

## Acceptance and limits

Compare the proposed query against a small known fixture or manually checked examples before trusting an aggregate. Pass if the result is reproducible and includes time range, denominator and version context. Fail if the agent turns correlation into a design prescription, changes flags while investigating, or starts an experiment without a clear population and rollback condition.

For SMASH gameplay, native analytics may answer the same question with less integration work. A separate provider is justified only when it fills a real gap in the existing decision process. The game’s enjoyment, fairness and readability still need playtesting; retention data does not identify the appropriate creative fix by itself. No telemetry was queried, instrumented or transmitted in this research.

**Pilot prompt:** Answer one question from existing authorized data. Show schema assumptions, query, denominators and missingness. Separate observed association from a proposed experiment, and leave flags, experiments and account settings unchanged.





Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [GameAnalytics Roblox SDK as a native integration candidate](C06%20GameAnalytics%20Roblox%20SDK%20as%20a%20native%20integration%20candidate.md), [Roblox AnalyticsService for native gameplay questions](C11%20Roblox%20AnalyticsService%20for%20native%20gameplay%20questions.md), [Genre analytics that lead to better questions](W03%20Genre%20analytics%20that%20lead%20to%20better%20questions.md)
