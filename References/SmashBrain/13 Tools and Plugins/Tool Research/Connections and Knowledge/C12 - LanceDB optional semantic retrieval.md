---
title: "LanceDB optional semantic retrieval"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# LanceDB optional semantic retrieval

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Embedded retrieval library or separate enterprise service. **Readiness:** Primary docs reviewed; no package or index created. **Cost basis:** Local resources for OSS; hosted enterprise is separate. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Verified capability

LanceDB distinguishes an embedded open-source retrieval library from an enterprise platform, and documents vector, full-text and hybrid retrieval workflows. [LanceDB documentation](https://docs.lancedb.com/) That makes a local semantic-search experiment possible without assuming that the project needs a hosted database.

## Specific gap to prove

The reason to evaluate it would be concept retrieval across differently worded notes: finding planted-foot analysis from a question about sliding, or locating visual readability studies from a question about noisy effects. The existing SQLite search remains strong for exact class names, filenames and project rules. A vector-only replacement could make those precise lookups worse.

Start with a small, representative subset and preserve note paths, source versions, content hashes and evidence levels as filterable metadata. Keep current rules and tested results distinguishable from speculative design proposals. A semantically similar but obsolete answer is a failure, even when its similarity score is high.

## Proposed pilot

Use the same thirty-query holdout as the existing retrieval baseline. Compare full-text, vector and hybrid candidates without changing the source vault. Inspect the first five results and the generated answer for each query. Include character aliases, R6-specific constraints, engine collisions and versioned Blender APIs. Record index size, build duration, query latency and amount of text supplied to the agent.

Embedding model selection, chunk boundaries and reranking are separate decisions. Re-embedding every unchanged file wastes work; changed hashes should drive updates. Deleting a note should remove its retrieval record. A stale vector entry must not continue supplying content that the owner corrected.

## Adoption decision

Defer until the lexical baseline has documented misses. The tool's model-training features do not imply that this project is training the assistant. If a local pilot improves relevant retrieval and remains easy to maintain, keep it as an optional lane. Otherwise retain the simpler index. No cloud workspace, package install, model download or vault upload was performed during this research.

Related tools: [Existing SQLite vault retrieval](C11%20-%20Existing%20SQLite%20vault%20retrieval.md) · [Ollama optional local embeddings](C13%20-%20Ollama%20optional%20local%20embeddings.md)
