---
title: "MCP Registry discovery and publisher verification"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# MCP Registry discovery and publisher verification

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Public catalog and registry API. **Readiness:** Research source available; not an installation approval. **Cost basis:** Discovery itself; individual servers have separate terms. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Verified boundary

The official registry's moderation policy explicitly permits a broad catalog and does not guarantee that listed servers are high quality or free of vulnerabilities. A registry listing is therefore discovery evidence, not a compatibility or safety certification. [Registry policy](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/moderation-policy.mdx)

## How to use it productively

Start with a missing operation: read a profiling capture, inspect a Blender scene, retrieve a document or review a video. Search for that operation and the actual software provider. Prefer a creator-owned implementation when it covers the need. A popular name or a high star count cannot establish that a server works with this Windows machine, the installed application version and the intended account.

For each candidate, record publisher identity, repository, release, transport, executable requirements, application requirements, authentication, cost and a narrowly defined acceptance task. Then check whether an existing connector or CLI already performs that task. This inventory already contains several capable tools; duplicates often add configuration and routing work without adding capability.

## Failure cases worth catching

A server may be maintained but depend on a discontinued product API. Another may wrap a web dashboard that has no access to Roblox runtime state. A third may call a cloud generator using credits while its README emphasizes that the wrapper itself is free. These are different risks and should appear as explicit limits in a dossier rather than a generic confidence score.

Do not install a whole registry, 'awesome' list or marketplace to inflate the tool count. Review one concrete workflow at a time. In particular, an MCP named Blender is not interchangeable with every other Blender MCP: tool names, application addons, network ports and version contracts can differ.

## Adoption decision

Use the registry as a secondary discovery route after the installed tool inventory and app directory. Store the exact candidate identity even when rejecting it, so the next research pass does not rediscover the same unsuitable wrapper. Preserve a deferred category for promising tools lacking a current need. The target metric is completed, verified development work per unit of effort, not the number of available tool names.

Related tools: [MCP Inspector connection diagnostics](C04%20-%20MCP%20Inspector%20connection%20diagnostics.md)
