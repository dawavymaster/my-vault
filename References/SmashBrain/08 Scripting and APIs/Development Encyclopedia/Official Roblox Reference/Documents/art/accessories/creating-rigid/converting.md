---
title: Use the Accessory Fitting Tool — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating-rigid/converting.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating-rigid/converting.md
license: CC-BY-4.0 prose; MIT code samples
---

# Use the Accessory Fitting Tool

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating-rigid/converting.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

After importing your asset into Studio, you can begin **fitting** your imported object to a mannequin and **converting** the [Model](../../../reference/engine/classes/Model.md) object into a [Accessory](../../../reference/engine/classes/Accessory.md). When fitting and converting your accessory, it's important to use the [Accessory Fitting Tool](../../../avatar/accessory-fitting-tool.md) (AFT) to correctly preview the placement and apply the correct configurations to your accessory.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating-rigid/Converting.mp4)


To fit and generate your accessory:

1. In the **Avatar** tab, click **Accessory** to open the AFT. The **Accessory Fitting Tool** panel displays.
1. In the panel:

   1. Select the **Part** field, then in the **Explorer** window, select the rigid accessory [MeshPart](../../../reference/engine/classes/MeshPart.md) object.
   1. Back in the panel, click the **Next** button. The **Asset Type** page displays.

1. In the **Asset Type** page:

   1. Set asset type to **Accessory**, then use the dropdown menu to choose the location of where you want the rigid accessory to attach to a character's body. This tutorial sets it to **Back**.
   1. Click the **Next** button. A preview panel displays with a default character wearing your rigid accessory.

1. Using both the AFT preview window and the viewport, adjust the position, scale, and rotation of the rigid accessory.

   1. Use the AFT preview window and the default character as an accurate preview of how your asset fits on the character. The clothing mannequin in the viewport does not accurately portray how rigid accessories attach.
   1. In the viewport, use the **Move**, **Scale**, and **Rotate** tools to adjust the positioning of your rigid accessory.
   1. If you accidentally select something else, click back into the AFT panel to reselect the accessory and resume your adjustments using the transformation tools.

1. After previewing and fitting your asset, click the **Generate MeshPart Accessory** button. Your 3D model populates in your project as an [Accessory](../../../reference/engine/classes/Accessory.md) object.
1. Test your accessory by equipping it to a character and using the **Avatar Setup** tool.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating-rigid/Testing.mp4)




After successful fitting and converting, your 3D model populates in your project as a [Accessory](../../../reference/engine/classes/Accessory.md). With your new [Accessory](../../../reference/engine/classes/Accessory.md) you can perform any of the following:

- [Upload the accessory](publishing.md) to the Marketplace.
- Use the accessory in your current game by equipping it to character models with a [`HumanoidDescription`](../../../characters/appearance.md#manually-modify-appearance), or by dragging and dropping the accessory under the appropriate character [Model](../../../reference/engine/classes/Model.md) object.
- Save the accessory to your [Toolbox](../../../projects/assets/toolbox.md) to share or use within any of your games.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
