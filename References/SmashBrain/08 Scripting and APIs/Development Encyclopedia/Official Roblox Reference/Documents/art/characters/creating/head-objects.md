---
title: Template head structure — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/head-objects.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/head-objects.md
license: CC-BY-4.0 prose; MIT code samples
---

# Template head structure

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/head-objects.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Each avatar character body template includes extra head mesh objects and face armature bones. Separating these objects within the templates allows you to make easier changes to each of these separate objects, as demonstrated during the texturing section of this tutorial.

To avoid validation errors, you must [join](combine-head-geometry.md) and [remove](remove-extra-bones.md) these extra objects during the cleanup process prior to exporting.

The extra head mesh objects are the following:
<GridContainer numColumns="2">

  

   - Head_Geo
   - UpperTeeth_Geo
   - LowerTeeth_Geo
   - Tongue_Geo
   - RightLash_Geo
   - RightEye_Geo
   - LeftLash_Geo
   - LeftEye_Geo



  
[Upstream media: Head-Related Meshes](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Face-Objects.png)
Extra head-related meshes in Blender's Outliner


</GridContainer>

<p />

The extra head bone children are the following and may differ between templates:

<GridContainer numColumns="2">

  

   - Tongue
   - LowerTeeth
   - UpperTeeth
   - LeftEye
   - RightEye



  
[Upstream media: Head-Related Meshes](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Face-Bones.png)
Extra head-related bones in Blender's Outliner


</GridContainer>

While these extra objects exist to aid the creation and modification process, leaving them in your project on final export will cause validation issues when uploading these assets to the Marketplace.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
