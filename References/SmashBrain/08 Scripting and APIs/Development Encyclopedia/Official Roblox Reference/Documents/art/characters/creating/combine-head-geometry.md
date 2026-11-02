---
title: Combine head geometry — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/combine-head-geometry.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/combine-head-geometry.md
license: CC-BY-4.0 prose; MIT code samples
---

# Combine head geometry

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/combine-head-geometry.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Whenever you are ready to export your model, it's important to clean up your project to ensure that your model is ready to export. This includes the following tasks that ensure the customized template model and all of the avatar components can import into Studio successfully:

- Combining extra head geometry
- Removing extra head bones
- Verifying attachment points
- Final technical checks



Failure to combine head geometry and [remove head bones](remove-extra-bones.md) will cause issues with validation, as the character will no longer adhere to the expected standard [geometry](../../../avatar/character-bodies/specifications.md#body-parts) and [joint hierarchy](../../../avatar/character-bodies/specifications.md#rigging).



## Combine head geometry

At this point, you should also combine the separate head and face objects within the single `Head_Geo` object. Some templates don't include some face objects, like lashes. To combine the head and face meshes:

1. In the Outliner, hold <kbd>Ctrl</kbd>/<kbd>⌘</kbd> and click the following objects, ending with the `Head_Geo`:

   - `UpperTeeth_Geo`
   - `LowerTeeth_Geo`
   - `Tongue_Geo`
   - `RightLash_Geo`
   - `RightEye_Geo`
   - `LeftLash_Geo`
   - `LeftEye_Geo`
   - `Head_Geo`

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Template-Face-Objects.png)

   

   When selecting multiple head objects, make sure that the `Head_Geo` is highlighted as yellow, indicating it as the main object that the others merge into. This correctly preserves the custom properties stored in the head mesh. You can achieve this by selecting the head last in the Outliner.
   


1. While in **Object** mode, right-click in the viewport and select **Join** from the contextual menu. The objects combine as a single `Head_Geo` object.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Cleanup_01.mp4)

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
