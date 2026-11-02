---
title: "Existing SQLite vault retrieval"
date: 2026-10-24
tags: [research, tools, integrations, studio-training]
evidence: primary-docs-and-local-audit
---

# Existing SQLite vault retrieval

Related: [Connection studies](INDEX.md) · [Integration plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Current connection audit](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Current%20connection%20audit.md)

**Type:** Local search CLI and disposable index. **Readiness:** Already implemented; reuse before adding a memory service. **Cost basis:** Local CPU and disk; no hosted model calls. Observed 2026-10-24 Pacific / 2026-10-25 UTC; recheck changing vendor terms before adoption.

## Existing capability

The project already has `Tools/StudioKnowledge/knowledge.py`, a local Markdown retrieval utility with domain filters and result hash checks. Its README documents that the index must be rebuilt after an expansion. SQLite FTS5 supplies full-text matching and ranked snippets; ranking is not a truth or authority score. [SQLite FTS5](https://sqlite.org/fts5.html)

## Why this is a connection worth keeping

Both Codex and Claude can invoke a small local command and receive a few relevant note paths. This already connects the vault to the agent without a new account, vector database, network service or duplicated remote memory. Current rules should still be loaded explicitly before implementation; a search result can be outdated or describe an experiment that failed.

Use focused phrases such as foot contact, camera ownership, particle overdraw or cancellation cleanup. Restrict to the relevant domain when possible. Read the returned note and its source evidence before changing a game. If a query misses a concept because the wording differs, record that failure rather than immediately replacing the entire retrieval stack.

## Proposed evaluation

Maintain thirty held-out development questions with expected source notes and version constraints. Include false friends: Godot APIs when Roblox is needed, a tutorial for Blender5 when the local build is4.4, old combat rules and a character concept that never entered the live roster. Count whether the correct note appears in the first five results, then check whether the resulting answer respects the current rule.

A new search system should improve those failures at comparable answer quality. Search latency, index time, disk growth and context returned all matter. Returning the entire vault for each question is not a useful improvement even if every relevant sentence is technically present.

## Decision

Keep this as the baseline and refresh it after the new research is integrated. Future semantic retrieval can be added alongside it, with exact-name and authority filters retained. Neither this index nor a replacement trains Claude's weights. The practical benefit is faster access to the correct instructions and evidence during an actual task.

Related tools: [LanceDB optional semantic retrieval](C12%20-%20LanceDB%20optional%20semantic%20retrieval.md)
