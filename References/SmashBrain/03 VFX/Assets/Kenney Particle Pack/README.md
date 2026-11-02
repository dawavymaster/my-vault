---
title: "README"
tags: [vfx, assets, nonmesh, textures, licensed]
date: 2026-10-26
status: research-and-original-guidance
implementation: false
---

# README

## Intake and evidence

The [creator's Particle Pack page](https://kenney.nl/assets/particle-pack) identifies the pack as CC0. The downloaded archive includes a matching license text. [Receipt](receipt.json) records source URL, actual bytes, SHA-256 and archive entries; [included license](license-from-archive.txt) preserves the supplied license. The ZIP was inspected as data and only PNG images were extracted. No scripts were executed, plugins installed or assets imported into the live game. This inspection does not guarantee every file is harmless.

The creator page advertises80textures. The archive contains193PNG files: transparent and black-background variants share96basenames, plus a preview. An initial flattened extraction produced97previews; this was corrected by preserving all original subdirectories under `Variants/`. Use `Variants/PNG (Transparent)/` for transparent candidates and inspect the chosen file before production. The old `Images/` folder is preview-only. A contact sheet of97flattened previews was inspected; individual512pixel textures were not all examined at full resolution. These counts are not193unique effect designs. [Texture contact sheet](texture-contact-sheet.jpg).

## Useful visible shape families

The sheet contains ring outlines and a soft disk under circle names; scattered dirt masks; cloudy fire and smoke shapes; directional flame and muzzle accents; slash crescents; branching spark strips; stars; elongated traces; twirls; simple symbols and window-like blocks. These are appearance observations from the image sheet. They are inputs to effect design, not complete animated effects or guaranteed matches to a Roblox showcase.

For a contact study, start with one star or flare core and one secondary directional texture. For a trail study, compare a trace strip and a slash shape at a controlled attachment width and lifetime. For ground residue, test smoke or dirt masks with an explicit world-space origin. A ring texture can suggest a pulse, but its orientation and projected shape still require a3D placement decision. Do not call a camera-facing ring a ground shockwave without checking how it appears from oblique views.

## Original exercise linked to the footage

Use the Frigid Rush study's phase order as an exercise: preparation arc, compact contact flash, airborne separation, major ground consequence and decay. Build each layer independently before stacking. Record start, peak and end times, parent/anchor, texture choice, maximum projected size and cleanup behavior. Compare the body silhouette with effects enabled and disabled. The objective is an understandable sequence of causes and consequences, not a dense pile of every texture in the pack.

Test on both bright and dark backgrounds. A soft white texture that looks attractive on a dark preview may disappear against a bright sky, while a bright additive stack may erase the actor on a dark map. Inspect transparency edges, rotation, stretching and overlap. If several layers occupy the same screen region for long periods, measure actual destination performance before claiming optimization. Nonmesh texture use does not by itself prove low cost.

Keep the supplied archive and source receipt separate from production selections. Any future upload/import should use a small named selection with a clear purpose. This pass provides licensed study material and an authoring exercise; it does not modify approved movement, UI or live effects.

Related: [Frigid Rush study](../../../01%20Cutscenes/Reconstruction%20Studies/03%20Frigid%20Rush%20-%20contact%20and%20effect%20phases.md), [VFX hub](../../INDEX.md).
