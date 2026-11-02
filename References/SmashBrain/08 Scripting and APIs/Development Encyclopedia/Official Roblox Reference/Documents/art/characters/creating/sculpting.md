---
title: Sculpt the head — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/sculpting.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/sculpting.md
license: CC-BY-4.0 prose; MIT code samples
---

# Sculpt the head

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/sculpting.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

After reviewing the modeling best practices and sculpting tips, you can begin sculpting your avatar character body. This tutorial demonstrates sculpting changes to the [RoundMale template](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/reference-files/RoundMale.zip), creating a goblin-like character.

The sculpting instructions utilize the following Sculpting tools:

- **Grab** - Selects and pulls a group of vertices.
- **Smooth** - Eliminates irregularities in the area of the brush's influence.
- **Flatten** - Averages out the vertices within the brush's influence on a common plane.
- **Elastic Deform** - Similar to Grab, but adds an organic stretch and elasticity to the neighboring vertices.



You can use Blender's other sculpting tools, though it's important to use a tool that aligns with the [Non-Destructive Modeling](modeling-best-practices.md#non-destructive-modeling) concepts to preserve the vertices of the model.



To begin sculpting the head:

1. With the template project opened, hide the other Geo objects to isolate the head mesh.
1. Select the `Head_Geo` mesh object and switch to **Sculpting** mode.
1. At the top right of the viewport:
   1. Enable **X-Axis symmetry**.
   1. Enable **Wireframe** mode.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Sculpting_01.mp4)


1. Using the **Mask** tool, paint over the mouth and eyes where you do not want to sculpt unexpectedly.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Sculpting_02.mp4)


1. With the **Grab** and **Smooth** tools, make the following edits to your template head:

   1. Reshape the head, flattening and enlarging the top.

   1. Elongate the ears.

      1. Expand the surface near the ear to broaden the base
      1. Grab and extend each ear, ensuring it connects smoothly to the base and vertices remain proportionally spaced when possible.
      1. Try the **Flatten** tool to straighten and align a region.
      1. Try the **Elastic Deform** tool to stretch and pull multiple vertices.

         [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Sculpting_03.mp4)


   1. Extend the bridge of the nose and expand the size of the brow.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Sculpting_04.mp4)


   1. Broaden the chin so it prominently protrudes.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Sculpting_06.mp4)


1. Perform a refinement pass to add final details, polish, and accentuate your main features, such as:
   - Adding details in the outer and inner ears
   - Adding more detail to chin and cheeks
   - Improving edge lines and spacing in areas with crowded vertices

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Sculpting_07.mp4)




For a comparison reference, you can download [this version of the tutorial project with sculpting completed](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/reference-files/checkpoint/1_Goblin-sculpted.blend).

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
