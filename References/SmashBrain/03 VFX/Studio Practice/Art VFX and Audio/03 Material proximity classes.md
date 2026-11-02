---
title: "Material proximity classes"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, materials]
status: research-and-original-guidance
implementation_tested: false
---

# Material proximity classes

## Evidence and scope

Environment technical artist Cameron Bichener describes work on [Horizon Call of the Mountain materials and shaders](https://cmrnrb.artstation.com/projects/LRwnDR): material porting, art-direction feedback, PBR adjustments and optimization. The portfolio distinguishes close climbable surfaces, layered Tallneck damage and dirt, global environmental controls, and large machinery combining baked maps with tiling textures. I read the authored description; I did not inspect embedded images or play the game. The classification and acceptance process here are original SMASH guidance.

## Allocate detail by use

A material should be designed for the distances and actions that expose it. Calling every surface “hero quality” does not assign resources or explain what the player should see. Create proximity classes from the shot list and gameplay camera. A face or hand may need close treatment during a cinematic. A rooftop wall may stay distant during combat but become a contact surface in an ultimate. An arena landmark may need an identifiable broad pattern without readable micro-scratches.

For each asset record closest intended camera distance, largest expected screen coverage, contact behavior, lighting environments and simultaneous instance count. These fields establish review conditions. They do not establish a texture budget; rendering and memory evidence is still required. A frequently repeated object may cost more than a unique large object, and a high-resolution map may add nothing when the relevant island occupies little UV area.

## Authoring procedure

Begin with a neutral calibration scene in Blender. Use white, gray and dark comparison surfaces, a broad key light and a fill that reveals form without hiding defects. Preserve camera and lighting between revisions. Add a separate production-lighting scene instead of changing calibration lighting to make every material attractive.

Build a material family sheet: painted metal, bare metal, rubber, fabric and character-specific treatment. Describe the required perceptual differences. Painted armor should not acquire the same highlight width as polished metal merely because both are called metal. Place dirt according to contact, accumulation and story rather than uniform noise. Wear should explain use while leaving enough quiet surface to preserve broad form.

Review texture scale using an identifiable motif. Scratches that appear hand-sized on a glove and hair-thin on a cuff create inconsistent scale. A reusable tiling material needs a documented repeat interval in project units. Unique decals and painted marks need a reason to occupy independent space. Reserve readable symbols for shots that show them.

## Worked SMASH example

Suppose Thor's physical hammer appears in gameplay and a close cinematic insert. The far view needs head silhouette, handle angle and material split. The close insert adds edge wear, wrapping structure and restrained engraving. Instead of multiplying tiny marks, give each level a render. Check that engraving does not become a shimmering high-contrast grid when the hammer moves away.

Lightning remains a non-mesh effect authored through the approved effects workflow. Do not bake lightning permanently into the hammer material if the ability can be interrupted or switched off. Prop and effect have different lifecycle ownership. A normal render can approve the hammer surface while its effect still fails direction, depth or cleanup.

If the close shot shows a seam or roughness transition, identify whether the cause is UV layout, map discontinuity, geometry normals or lighting. Change one cause and rerender calibration. Randomly adjusting roughness, geometry and light simultaneously produces an attractive result without diagnosis. For a worn edge, check the highlight's continuity along the form; for a flat panel, check that texture contrast does not imply a nonexistent dent.

## Failure modes and acceptance

Reject comparisons made under different exposure or color management unless that is the test. Reject “4K” as proof of quality, dense noise hiding weak modeling, and expensive close materials on never-close assets. Do not merge effect texture approval with physical material approval without documenting the boundary.

Acceptance requires close insert, typical gameplay and far recognition views. At each, name what remains and what should disappear. Check motion for unstable fine detail. Verify exported appearance separately; a Blender render does not establish Roblox parity. Record map names, intended channels, color treatment and assignments in the handoff. Cross-engine validation remains pending until performed.

## Claude prompt

“Classify every surface by its nearest real use. Show calibration and production-light renders at close, gameplay and far distances. Explain repeat scale, material family and wear logic. Repair the largest inconsistency before increasing resolution. Report Blender-to-Roblox appearance differences rather than assuming parity.”

Related: [UV evidence](04%20UV%20and%20surface%20scale%20acceptance.md), [Lighting evidence](06%20Lighting%20through%20controlled%20comparisons.md), [Non-mesh depth](08%20Non-mesh%20depth%20under%20camera%20motion.md), [Index](INDEX.md).
