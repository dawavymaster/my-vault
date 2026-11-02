---
title: Export character model — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/export-character.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/export-character.md
license: CC-BY-4.0 prose; MIT code samples
---

# Export character model

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/export-character.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

It's important to test your assets multiple times at every point of the asset creation process, whether it is within Blender or after importing into Studio. See [Test characters](../../../avatar/character-bodies/test.md) for more information.



Whether you are exporting your character for testing, or are performing a final export out of Blender, you must apply the appropriate export settings to ensure that Blender exports the proper character data.

To export your character:

1. In the topbar, navigate to **File** > **Export** > **FBX (.fbx)**. The Blender file browser window displays.
1. Set **Path Mode** to **Copy** and enable the **Embed Textures** icon.
1. In the **Include** section, enable **Custom Properties**.
1. Expand the **Armature** section and disable **Add Leaf Bones**.
1. Enable **Bake Animation**, expand the section, then:

   1. Disable **NLA Strips**, **All Actions**, and **Force Start/End Keyframes**.
   1. Set **Simplify** to **0.0**.

1. Click the **Export FBX** button and save the `.fbx` to the directory of your choice.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Export-Settings.png)



After exporting your .fbx file, see [Test character bodies](../../../avatar/character-bodies/test.md) for steps on importing your character model into a test place and verifying your avatar and related components.





After importing the [Model](../../../reference/engine/classes/Model.md) character to Studio, you can now perform the following with this asset:

- [Upload the character](../../../marketplace/publish-to-marketplace.md) to the Marketplace.
- Use the humanoid character on an existing game by applying a [HumanoidDescription](../../../characters/appearance.md#manually-modify-appearance)to the [Model](../../../reference/engine/classes/Model.md) object.
- Save the asset to your [Toolbox](../../../projects/assets/toolbox.md) to share or use within any of your games.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
