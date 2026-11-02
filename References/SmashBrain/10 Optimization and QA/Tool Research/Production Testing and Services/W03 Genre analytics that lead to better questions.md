---
title: "Genre analytics that lead to better questions"
date: 2026-10-24
tags: [tool-research, production, workflow]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Genre analytics that lead to better questions

## Purpose and source boundary

This is an original measurement plan. Native AnalyticsService, GameAnalytics and PostHog have different integration and collection contexts, documented in their candidate notes. The right choice begins with a question and existing evidence. Connecting three providers does not make a weak question stronger, and a service dashboard does not establish player enjoyment.

For SMASH, consider why a new player leaves before a second fight. Plausible explanations include slow loading, unclear controls, an unfair first encounter, unreadable effects or simply an interruption outside the game. A single retention number cannot distinguish them. Draft a causal sketch and identify the smallest observations that would challenge each explanation. Pair event data with a small, explicitly recruited playtest sample rather than pretending either source is complete.

## Define the measurement unit

Choose whether the question concerns a player, session, match, round or individual attempt. Then define entry and completion conditions. “Attack used” can mean input pressed, server request accepted, animation started or valid contact; each answers a different question. Write those meanings down before instrumenting. Include failure and unknown categories so missing data is not silently classified as player behavior.

Version the schema and record the release. If onboarding changes, preserve the fact that old and new funnels may not be comparable. Bound categories intentionally and avoid unnecessary personal information. Test duplicate requests, reconnects and abandoned sessions against a known fixture. Collection reliability is part of the evidence, not an implementation detail to assume away.

## Adapt to genre without manipulating players

In horror, hesitation can express suspense or confusion. Compare route understanding and voluntary commitment with qualitative observation before reducing every pause. In an FPS, a player may quit because hits feel untrustworthy even while average kill rates look balanced. Study feedback and latency conditions. In a tycoon, a long session can reflect satisfying planning or tedious waiting; duration alone does not distinguish them.

For racing, separate losing a fair contest from being trapped in a recovery state. For social or trend games, distinguish repeated social participation from repetitive reward collection. Measure whether the activity supports the intended promise, not merely whether players remain online. An ethical design response improves clarity, agency and value rather than obscuring exits or pressuring purchases.

## Provider decision and acceptance

Prefer existing native evidence when it answers the question. Add a provider only for a named missing capability, with a reviewed collection plan and maintenance owner. A PostHog MCP connection can query existing instrumented data; it cannot reconstruct events that were never collected. A GameAnalytics SDK proposal needs actual integration and delivery verification. Native events need their documented published-server context.

Pass when a reviewer can reproduce the query, understand the denominator and challenge the interpretation. Fail when a chart mixes versions, omits missingness or turns an association into a guaranteed fix. Keep proposed experiments separate from launched experiments, and never change flags or live economics during exploratory research.

**Claude review prompt:** State one player-experience question, competing explanations and the smallest trustworthy measurements. Explain the provider choice, denominator and missing-data risks. Recommend a design experiment only after showing what the existing evidence can and cannot support.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [PostHog MCP for existing product evidence](C05%20PostHog%20MCP%20for%20existing%20product%20evidence.md), [GameAnalytics Roblox SDK as a native integration candidate](C06%20GameAnalytics%20Roblox%20SDK%20as%20a%20native%20integration%20candidate.md), [Roblox AnalyticsService for native gameplay questions](C11%20Roblox%20AnalyticsService%20for%20native%20gameplay%20questions.md)
