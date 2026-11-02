---
title: Remove extra bones — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/remove-extra-bones.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/remove-extra-bones.md
license: CC-BY-4.0 prose; MIT code samples
---

# Remove extra bones

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/remove-extra-bones.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The helper bones used to help place the head geometries also require removal to validate correctly. While these extra bones do not include any skinning data, do not delete any of the facial animation bones parented within DynamicHead, as these include important skinning data that drives facial animation.



Failure to [combine head geometry](combine-head-geometry.md) and remove head bones will cause issues with validation, as the character will no longer adhere to the standard [geometry](../../../avatar/character-bodies/specifications.md#body-parts) and [joint hierarchy](../../../avatar/character-bodies/specifications.md#rigging).



Remove the additional head bones by selecting them and deleting them in edit mode:

1. If required for your template, toggle visibility on your **Armature** object. The bones display in the viewport.
1. In the Outliner, expand the character's armature object and find the **Joints** object that parents the bone structure of the character.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Select-Joint-Objects.png)

1. Expand the **Joints** object's hierarchy by holding <kbd>Shift</kbd> and clicking the expansion dropdown.
1. In the viewport, select any bone and switch to **Edit** mode.
1. Under the `Head` joint, hold <kbd>Shift</kbd> and select all the head child joints except `DynamicHead`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Select-Bone-Objects.png)

1. With the extra head bones selected, right-click in the viewport and select **Delete Selected Bones** from the contextual menu.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Cleanup_01-1.mp4)

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
