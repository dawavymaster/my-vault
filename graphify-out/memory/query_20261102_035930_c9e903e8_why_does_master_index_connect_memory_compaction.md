---
type: "query"
date: "2026-11-02T03:59:30.290121+00:00"
question: "Why does Master Index connect Memory Compaction & Retro to so many other communities?"
contributor: "graphify"
outcome: "useful"
source_nodes: ["Master Index", "External Documentation", "GDD - Core Loop (Driftwrights)", "Active Working Memory", "Memory Compaction", "Index-First Lookup"]
---

# Q: Why does Master Index connect Memory Compaction & Retro to so many other communities?

## Answer

Expanded from original query via vocab: [master, index, lookup, memory, compaction, retro, protocol, security, standards, engineering, rules, copilot]. Then neighbour-by-community analysis + hub-removal test. Master Index (System/Master-Index.md) has 30 EXTRACTED edges across 17 communities: 26 drawn from the index itself (State, Workflows, System standards, Decisions, link tools, plus the GDD Core Loop hub) and 4 from notes that link back to it (CLAUDE.md, Task-Backlog, Engineering-Rules, External-Documentation). It sits in Memory Compaction & Retro because of its tight cluster with Active/Long-Term Memory, Memory-Compaction and Milestone-Retro. It is the engineering-side mirror of the Core Loop hub, and the two biggest bridges are directly linked. It is a single point of failure: removing it cuts off 63 nodes, the whole copilot/ skills cluster (7 communities: Obsidian Markdown, JSON Canvas, Bases, Bases functions, Embeds, Callouts, Copilot Plus), which hangs on the one wikilink row L40 'Orphaned external docs hub - [[External-Documentation]]'. Caveat: the index lists 120 files as backtick paths and only that 1 row is a real wikilink, so the other 26 edges come from the extractor reading path text, and it linked only System/State/Decisions/Workflows rows plus the Core-Loop hub, skipping src, tests, Lore and individual GDD rows. Betweenness depends on that extraction choice.

## Outcome

- Signal: useful

## Source Nodes

- Master Index
- External Documentation
- GDD - Core Loop (Driftwrights)
- Active Working Memory
- Memory Compaction
- Index-First Lookup