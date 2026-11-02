---
title: "Portal structure and non-mesh atmosphere"
tags: [research, animation, vfx]
date: 2026-10-15
---

# Portal structure and non-mesh atmosphere

Related: [Research index](../INDEX.md) · [Non-mesh production prompt](../Prompts/Non-mesh%20VFX%20production%20and%20evidence.md)

## Reference and evidence boundary

[Portal Vfx Showcase](https://www.tiktok.com/@heroesunleashedofficial/video/7526313087746477325) was discovered on the account heroesunleashedofficial and downloaded through TikTok's native Download video control. The caption says the model is not theirs. The downloaded picture also carries the watermark @vxlkym and a portfolio identifier, Kuzo.mp4. These identifiers are preserved as conflicting or incomplete attribution signals; this research has not established the original model maker or the relationship between these accounts. The file is a viewing reference, not a licensed source asset.

[Local video](../Media/TikTok/7526313087746477325.mp4) · [Overview sheet](../Evidence/7526313087746477325-s5-overview-sheet.jpg) · [Larger sampled frame](../Evidence/7526313087746477325-s5-overview-05.jpg) · [Evidence ledger](../Records/session5_samples.json).

Sixteen timestamps across the 12.27-second local file were inspected, with the 4.218-second sample examined larger. One additional browser screenshot was inspected near the beginning, but it is not counted as a precisely timestamped sample. There was no continuous playback review, audio analysis, source-project inspection or performance test. The repeated camera composition is useful for comparing surface activity, but cannot establish how the effect looks from behind or during travel through the opening.

## What the sampled image actually shows

The landscape showcase occupies an inset within a vertical black promotional canvas. Inside that inset, a tall irregular arch rises from a curved pedestal. Its solid forms have brown, pale gold and muted stone-like areas, while blue-white luminous shapes occupy its inner opening and portions of the contour. The surrounding space contains numerous fine blue points, narrow vertical streaks, angular connected lines and isolated star-like glints. A blue block character labelled Rig stands in front and to the right. Dark floor divisions provide a stable ground plane. The contrast between the solid arch, suspended details and small figure makes its scale understandable without adding a numerical measurement.

The samples retain the large arch and figure while smaller light patterns change. That supports studying a persistent magical landmark, rather than a complete opening-and-closing animation. The visible opening should not automatically be described as a functioning portal to another rendered scene: no traversable destination or teleport event was verified. Likewise, particles, beams, meshes and composited overlays can resemble one another in compressed footage. The visible angular lines are observations; calling them Beam instances would be an implementation hypothesis.

## Original design interpretation for SMASH Universe

The strongest transferable idea is to give an effect a stable visual anchor. An arena already contains moving opponents, damage indicators, weapon arcs and camera motion. If every portion of a portal changes at the same speed, it becomes difficult to know where its passage is. A solid outer contour can hold the location while luminous detail communicates energy. For a new original design, assign the exterior a slow rhythm, the inner energy a medium rhythm and the smallest sparks a quick rhythm. These proposed speeds are design relationships, not measurements extracted from this video.

Reserve negative space for the interaction. An ornamental arch may be impressive in a portfolio, but its opening must still frame a character's approach. Imagine a defender dodging through the camera's foreground while another character stands in the opening. If the brightest fragments cover both heads, the effect has lost its hierarchy. Shift glints toward the perimeter, reduce the number crossing the central torso zone and keep the brightest inner contour behind the subject. This is a practical composition test rather than an instruction to copy the reference's model.

Use the pedestal deliberately. It can visually ground a persistent object, but a new collision lip would alter arena movement. A cinematic pedestal may exist only in an isolated presentation stage. An in-world portal could instead use a flush decal-like floor treatment and a non-colliding visual base, subject to the project's existing collision conventions. The research does not authorize new blockers, teleports or pathing rules. Any such mechanics need their own design approval and verified gameplay contract.

## Build choices to investigate

Roblox documents particles as textured two-dimensional images, beams as textured spans between attachments, and trails as histories of moving attachment pairs. These provide several ways to create luminous detail without building a separate mesh for every sparkle. [Effects overview](https://create.roblox.com/docs/effects).

For a future prototype, begin with four separately switchable groups: structure, opening, atmosphere and activation feedback. The structure may legitimately need a mesh. The opening could be tested with a restrained set of textured effects before committing to a geometric tunnel. Atmosphere should provide depth cues without defining the usable boundary. Activation feedback should be temporally distinct so a player can tell an idle portal from one that is ready. This grouping is an original production proposal; the reference's hierarchy is unknown.

In Blender, inspect the arch silhouette from the actual arena camera before adding small bevels or carved motifs. A delicate curl that occupies less than a few display pixels will not justify much modelling time. Establish the opening, base footprint and outward projections first. Check whether an enlarged shoulder accessory could visually intersect the frame. Keep decorative protrusions away from likely camera paths. If the arch appears in a cutscene, plan one grazing side angle to demonstrate thickness and one clear frontal angle to explain the opening. More camera movement does not compensate for an unreadable entrance.

Figma can support a graphic exploration of rune placement, contour masks, color strips and activation symbols. It should not be presented as a replacement for UV work, physically based texture painting or mesh authoring. For an original rune sheet, design a small coherent family of strokes, vary scale and spacing, then export clean transparent images for the approved texture pipeline. Test the images at their final displayed size. Tiny decorative writing that appears elegant in the design canvas may become an unstable glittering fringe in motion.

## An original activation sequence to test later

First show a quiet frame with the opening almost empty. A low-intensity line traces a portion of the perimeter, making the boundary legible before the center brightens. The line completes enough of the opening for the audience to recognize a passage. Small particles then move toward that boundary, while a few outward sparks provide contrast. The center stabilizes, and only after it has stabilized does the character approach. This sequence teaches cause and effect: the portal forms, becomes usable, then receives an actor. It avoids asking the viewer to interpret assembly, teleportation and camera rotation simultaneously.

During passage, keep the destination and body continuity explicit. A foot crosses the threshold before the torso disappears; the exit pose should carry the same movement intention. A modest local flash can disguise a seam, but the flash is not evidence that the seam has been solved. Verify the hand, cape and weapon separately. A long accessory may still be entering when the torso is already exiting. For a non-interactive cinematic, deliberate staging can prevent a confusing overlap without changing the gameplay teleport system.

For shutdown, withdraw secondary sparks before the main contour disappears. Leave a brief residual light or fading dust trace only if it cannot be mistaken for an active interaction. Do not leave a glowing opening that looks usable after its logic has ended. If the animation is interrupted, all persistent loops need a defined owner and cleanup route. The research has not tested any cleanup code; this is a required future validation condition.

## Acceptance and next evidence

A useful prototype would be checked from the attacker, defender and spectator viewpoints, against both bright and dark map backgrounds. Its core boundary should survive a reduced-effects setting, and its decoration should not hide a nearby attack warning. Test two portals visible at once and a portal behind another large ability. Record whether the readable opening or frame timing changes, rather than reporting only an average frame rate. Capture a side view and a traversal before claiming the design works in three dimensions. The present reference remains a strong atmosphere and structure study with unknown source primitives, unresolved asset attribution and no verified gameplay behavior.
