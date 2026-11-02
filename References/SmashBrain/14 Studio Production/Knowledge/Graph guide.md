---
title: "Graph guide"
tags: [knowledge, guide]
date: 2026-10-15
status: guide
implementation: false
---

# Graph guide

Related: [Knowledge home](INDEX.md) · [Owner examples](../../91%20Shared%20References/Reference%20Collections/Vault%20design%20references.md)

Use the global graph for the whole library, the local graph for a production question, and the Canvas for a stable overview. Graph shapes move as forces settle; colors and relevant links are controllable, but an exact screenshot layout is not a durable target.

## Color groups

The saved graph configuration distinguishes owner rules, topic hubs, character research, visual references, animation, VFX, cinematography, UI, modeling and environments, combat, performance, and pipeline/history. Overlapping topics resolve through group order. Hero records and their dossiers share a green family; reference cards use yellow. Hubs use cyan. Attachments and tag nodes stay hidden in the default view, and unresolved targets stay hidden. These choices keep media volume from masquerading as written knowledge.

## Explore a smaller question

Open a concept and use Obsidian’s **Open local graph** command. Start at depth 1 for direct context, then depth 2 when you want the surrounding studies. In the global graph, filter with queries such as `path:Knowledge`, `tag:animation`, `path:"04 Characters and Pop Culture/Quality Expansion/Characters"`, or `(tag:vfx OR tag:animation) -path:History`. Clear the filter to return to the full view.

Use [SMASH Knowledge Map](SMASH%20Knowledge%20Map.canvas) when you want labeled relationships that remain in a fixed position. Its cards open the real topic notes. It is a navigation map, not a depiction of every internal link.

## Keep growth useful

A new note should answer a distinct reusable question. Add a connection when it explains a dependency, comparison, application or contradiction. Link to the relevant concept rather than spraying a long list of generic hubs into every paragraph. Keep original source context and date; revisit claims after tool or project changes. Do not equate node count, archive size or link density with understanding.

Existing settings were backed up before this change. The owner’s 2026-10-15 screenshot confirms a rendered graph with colored groups. The CLI remains disabled, but it is not needed to open the vault. Graph appearance is a layout of the actual linked notes; a dense media archive does not add written-note nodes.

## Documentation

[Obsidian graph controls](https://obsidian.md/help/plugins/graph) · [Search operators](https://obsidian.md/help/plugins/search) · [JSON Canvas specification](https://jsoncanvas.org/spec/1.0/)

<!-- knowledge:reading-presets -->
## Explore relationships without large catalog hubs

For a temporary research-focused graph, use `path:14 Studio Production/Knowledge/Comparisons OR path:14 Studio Production/Knowledge/Concepts OR path:"Quality Expansion/References"`. For a smaller contact graph, use `"contact" -file:INDEX -file:"Source catalog"`. These are display filters: they hide other notes from that view without deleting them or removing their links. Clear the graph search to restore the full vault.

The first expansion increased the note count by about 8%, while many added links were reciprocal or navigational. That is why the overall silhouette remained familiar. Use local graph depth 1 around a comparison to see its specific evidence relationships.
<!-- /knowledge:reading-presets -->

<!-- development:full -->
## Expanded development clusters

The graph now has specific color groups for all 20 development disciplines and the specialist profiles. Node count and meaningful links are audited in [Expansion report](Development/Expansion%20report.md). A graph’s screen footprint is affected by zoom and forces; compare actual note counts rather than its outer silhouette. Use the search filter `path:"14 Studio Production/Knowledge/Development"` to inspect the new study clusters, or `path:"14 Studio Production/Agents"` for the specialist team. [Official graph controls](https://obsidian.md/help/plugins/graph).
<!-- /development:full -->
