---
type: "query"
date: "2026-11-02T04:01:33.899889+00:00"
question: "What connects Asset Locations, Physics Assemblies, Rigged Models (the 179 isolated nodes) to the rest of the system?"
contributor: "graphify"
outcome: "useful"
source_nodes: ["Asset Locations", "Materials", "Scrap", "Shallows", "Crew Island", "EconomyManager", "5.1 Currencies & Resources"]
---

# Q: What connects Asset Locations, Physics Assemblies, Rigged Models (the 179 isolated nodes) to the rest of the system?

## Answer

Reproduced the report's isolated definition (degree<=1, real source file, not file/rationale/contains-only AST): 179 nodes. Every one has the same shape: a single EXTRACTED edge (mostly 'references') to a section node of its own note; none link across notes. 98 are in GDD. Name-match test against the other notes: 113 are named only in their own note (playtest checks, error-log entries, SQL reference subtopics, tuning knobs). That is local detail, not a gap. 64 are named in other notes but not linked. These are mostly shared game vocabulary: Materials (18 notes), Scrap (13), Shallows (11), Crew Island (7), Squall (7), Aether, Reputation. Grep found 62 plain-text mentions of Scrap/Materials/Shallows/Squall/Crew Island/Aether across 24 GDD/Lore/Assets/State notes and 0 wikilinks to them. 13 are duplicate entities: the same concept extracted under different path-prefixed IDs (Scrap x3, Driftwrights x3, Crew Island x2, Relic Cores, Undertow, Wipe Insurance, Companion Drone, Instance Hierarchy, Testing Requirement). There is also a doc-to-code gap: Task-Backlog's EconomyManager, ProgressionService and CrewController concept nodes are not joined to their src/*.luau modules. Root cause: node IDs are per-file and only wikilinks become cross-note edges, and the GDD writes its glossary terms as plain text.

## Outcome

- Signal: useful

## Source Nodes

- Asset Locations
- Materials
- Scrap
- Shallows
- Crew Island
- EconomyManager
- 5.1 Currencies & Resources