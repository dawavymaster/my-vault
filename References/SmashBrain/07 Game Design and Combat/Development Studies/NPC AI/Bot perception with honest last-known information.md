---
title: "Bot perception with honest last-known information"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Bot perception with honest last-known information

## SMASH production guidance

A convincing fighter should react to what it could perceive, not continuously read an opponent through walls. Separate visible observations, approximate sound cues and remembered positions. Each observation should carry a timestamp and confidence appropriate to its source. A sound can suggest where to investigate without granting a precise target location or permission to attack through cover.

For SMASH, the owner wants active hunting and occasional timed parries, but that does not require omniscience. Use a broad candidate filter before line-of-sight queries, then retain a bounded last-known position when sight is lost. Expire memory or convert it into a search goal rather than updating the remembered point from the hidden target's current transform.

A failure occurs when an AI's target-selection code reads exact distance to a hidden target every decision, unintentionally steering the search toward them. Another is a ray filter that excludes the entire map while trying to exclude the bot's own rig. Cosmetic effects and actual cover need deliberate query roles.

Validate a target crossing a doorway, standing behind a wall, making a nearby combat cue and remaining hidden until memory expires. Inspect the bot's recorded belief as well as its movement. Current historical sensing intervals are not fresh performance recommendations; choose any future schedule from measured responsiveness and cost without changing approved combat behavior.

Basis: Raycast filters control which geometry blocks a query. [Raycasting](https://create.roblox.com/docs/workspace/raycasting). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Target scoring with commitment and crowd pressure](Target%20scoring%20with%20commitment%20and%20crowd%20pressure.md), [Decision traces that explain why a bot hesitated](Decision%20traces%20that%20explain%20why%20a%20bot%20hesitated.md), [AI scheduling by perception decision and movement need](AI%20scheduling%20by%20perception%20decision%20and%20movement%20need.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Sightline corridors and cover that agree with queries](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Sightline%20corridors%20and%20cover%20that%20agree%20with%20queries.md) — Visible cover must agree with what AI perception can legitimately observe.
<!-- /development:bridge -->
