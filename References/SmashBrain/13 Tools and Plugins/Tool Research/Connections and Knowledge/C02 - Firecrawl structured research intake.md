---
title: "Firecrawl structured research intake"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# Firecrawl structured research intake

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Hosted connector or MCP. **Readiness:** Directory available; official docs reviewed; no account or crawl executed. **Cost basis:** Free quota and usage-based paid plans; account terms unverified. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Verified capability

Firecrawl exposes page extraction and structured web intake through its documented MCP connection. Keyless, sign-in and API-key access are distinct setup options; access varies by tool and plan. [MCP setup](https://docs.firecrawl.dev/mcp-server) Its crawl interface supports bounded page discovery and path restrictions. [Crawl documentation](https://docs.firecrawl.dev/features/crawl)

## Where it would improve this vault

The useful gap is repeatable collection from a selected documentation section with a source manifest. Ordinary one-page research already works through existing browsing. A new service earns its place if it collects a small approved source set, preserves canonical URLs and timestamps, identifies changed pages, and reduces manual cleanup without damaging code blocks or attribution.

Proposed first collection: twenty public pages from one creator-owned technical section. Declare the allowed host, topic paths and page cap before starting. Exclude sign-in, search-result pagination, translated duplicates and downloadable binaries. Store hashes, retrieval failures and canonical source links. Summarize unlicensed material within source limits; bulk retention requires a compatible license. A scraped page is not a studied video, a tested implementation or permission to republish it.

## Acceptance and failure handling

Check a sample containing a table, code block, warning, image caption and version-specific statement. Compare the extraction to the original page. If navigation text overwhelms content, if code is truncated, or if a source silently redirects to a different version, mark the page failed rather than generating a polished but unsupported note. Deduplicate by canonical URL and content hash before adding graph nodes.

Use public source URLs only in the first pilot. Do not submit local paths, account cookies, confidential repository content or private vault material. A login wall or access denial is a stop for that source, not an instruction to evade it.

The current price page distinguishes basic page credits from higher-cost formats and browser interactions; it also presents inconsistent monitor-cost descriptions. Confirm the exact endpoint cost before any monitoring workflow. [Pricing](https://www.firecrawl.dev/pricing) No monitoring schedule, account, paid plan or crawler was enabled here. This is a research pipeline candidate, with existing web tools retained as the fallback.

Related tools: [MCP Registry discovery and publisher verification](C05%20-%20MCP%20Registry%20discovery%20and%20publisher%20verification.md) · [Zotero reference library integration](C10%20-%20Zotero%20reference%20library%20integration.md)
