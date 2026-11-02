---
title: Hero looks and costumes
tags: [heroes, costumes]
---
# Hero looks and costumes

## For players
Each hero's outfit, accessories, accent colour and moveset.

## Where (`ReplicatedStorage.SpiderCombat`)
- Catalogs: HeroCatalog084, RosterCatalog097, ExpansionCatalog089, CatalogTuning097, Catalog133A..C, Catalog134A..C, Catalog135, Catalog135A..O, Catalog156, Catalog157, CatalogPrime180, CopyCatalog133.
- Motion (poses): Motion097, Motion133A..C, Motion134A..C, Motion135A..O, Motion156/157, MotionKit135, HeroMotion087, StrikeMotion116, LocomotionMotion178, BlenderMotion174 and others.
- Looks and dressing: Cues135A..O (hero looks plus move cues), CapeSpring100, SupermanCape104.

## How it works
Catalog entries hold display name, role, accent colour, health, walk/sprint speed, jump power, damage, scale, `specialKey`, M1 poses and contacts, and abilities. Motion modules provide matching pose tables.

## Known issues and history
- 2026-10-10: `dressSpeed189` speedster trail.

Related: [VFX pipeline](../../03%20VFX/SMASH%20Production/VFX%20pipeline.md), [Movement and speed tiers](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md), [Economy shop and skins](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Economy%20shop%20and%20skins.md), [Game overview](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)
