---
title: "Context7 documentation retrieval"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# Context7 documentation retrieval

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Remote MCP or CLI. **Readiness:** Directory available; public HTTP probe passed; quality pilot still required. **Cost basis:** Free tier; paid seats and overages; conflicting documentation values must be checked in dashboard. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## What is verified

The provider offers library resolution and documentation retrieval, with a public Roblox creator-docs entry. Its MCP source is MIT licensed; the hosted parsing/backend components are not included in that repository. [Creator repository](https://github.com/upstash/context7)

Two unauthenticated public Search API probes returned HTTP 200. The Roblox query selected a community API mirror rather than the requested official creator source. The Blender 4.4 query mixed current API, Blender source and a 4.2 library. These are useful discovery results, not version-correct answers. Exact query, result identities and hashes are in [probe evidence](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Records/context7-public-endpoint-probe.json). No authenticated MCP session was established.

## Project fit and first pilot

Use this as a fast way to find candidate documentation when a dependency is unfamiliar. Resolve the publisher and exact library first. For Roblox, prefer the creator-owned documentation entry; for Blender, constrain the version before translating code. Open the originating page when a result will determine a function call, an export setting or a runtime contract.

The public catalog itself showed unrelated code under an audio heading and ability text under an onboarding heading during this review. That is a concrete reason to compare a retrieved excerpt with its source. Do not convert vendor claims about eliminating hallucinations into a production guarantee. [Observed catalog](https://context7.com/roblox/creator-docs)

Proposed acceptance: ten known-answer questions spanning particles, animation ownership, camera export and Luau types. Record correct publisher, version, directly supporting source, useful answer, elapsed time and requests. Reject answers that silently substitute another engine or Blender version. Compare against ordinary official-document search, not a deliberately weak baseline.

## Cost and routing decision

The pricing page lists a free allowance and paid usage; its Pro allowance/rate differs from the Search API page. Keep the initial pilot on an explicitly confirmed free allocation, and do not enable paid overages. [Plans](https://context7.com/plans) · [Search API](https://context7.com/docs/search-api)

Recommended as a bounded pilot, not mandatory on every prompt. Local SMASH decisions stay in SmashBrain; this service receives a generic documentation query, not the entire project or vault. Cache the source URL and verified version with the resulting decision so subsequent work does not pay to rediscover it.

Related tools: [Claude MCP scope and version compatibility](C07%20-%20Claude%20MCP%20scope%20and%20version%20compatibility.md) · [Existing SQLite vault retrieval](C11%20-%20Existing%20SQLite%20vault%20retrieval.md)
