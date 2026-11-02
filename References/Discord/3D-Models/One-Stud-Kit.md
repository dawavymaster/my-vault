---
title: "1-Stud Kit (Slopless Stud Scene Generator)"
created: 2026-11-02
type: reference
status: reference
source: "Discord · millionaires club · #3d-models"
source_url: https://discord.com/channels/1553505173136081030/1556753336735113246
author: "hello man"
tags:
  - reference
  - 3d-models
  - building
  - ai-workflow
  - discord
---

# 1-Stud Kit

> [!summary] TL;DR
> A Claude project kit that builds Roblox environments (forests, snow camps, desert plateaus) in a consistent 1-stud "lego" style. It works in stages and outputs `.rbxmx` files to insert into Studio. The author says it's good for showcase scenes, not massive maps or lobbies.

## Setup
1. Create a new Claude project and upload **everything** from `attachments/1-stud-kit.zip`, keeping the folder structure (`src/`, `export/`, `skills/`).
2. The kit's `CLAUDE.md` and `skills/one-stud/*` tell the assistant what to read. The author recommends Sonnet 5.5 on high effort.

## Use
- Describe a scene, e.g. *"Build a 60×60 desert canyon with a ruined tower as the landmark. About 6k parts."*
- It asks about biome, size, landmark and part budget, then builds in stages: **blockout → landmarks → terrain + trees → props → polish**. It waits for your OK after each stage and only redoes what you ask to change.
- Each stage has a `.dc.html` preview (views, a Textures toggle, a Player toggle) with a download button for the `.rbxmx`.

## In Studio
1. Insert the `.rbxmx`.
2. Move the 3 MaterialVariants (**Studs, Weld, Inlet**) into `MaterialService`.

## Kit contents
- `export/SandPlateau.rbxmx`, `export/SnowCamp.rbxmx`: finished example scenes
- Examples to open first: `Oak Glade Dressed`, `Snow Camp Dressed`, `Sandy Plateau`, `Oak Trees`, `Flowers v2` (`.dc.html`)
- `skills/one-stud/`: style, units, tools, references, large-sets, history

> [!note] Scan, 2026-11-02
> The example `.rbxmx` files have no scripts. The JS only fetches its own `src/*.json` files and loads three.js/React from unpkg. The kit's `CLAUDE.md` is meant for a separate Claude project, so don't copy it into this vault.

## Attachments
- `attachments/1-stud-kit.zip`
