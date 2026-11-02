---
title: Trails — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: effects/trails.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/trails.md
license: CC-BY-4.0 prose; MIT code samples
---

# Trails

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/trails.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

A [Trail](../reference/engine/classes/Trail.md) is an object that creates a trail between and behind two [Attachment](../reference/engine/classes/Attachment.md) objects as they move through space. Trails are useful to help players visualize movement, such as a sword slashing through the air, projectiles flying to their target, or footprints walking away.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/trail/Showcase.mp4)


After you [create a trail](#create-trails), you can:

- Add a [texture](#texture) to create interesting visuals.
- Set a constant or gradient [color](#color) and/or [transparency](#transparency).
- Modify a trail's [lifetime](#lifetime).
- Specify the texture's [length and mode](#texture-lengthmode) to affect how it scales, repeats, and moves along with the trail's attachments.

## Create trails

Before you begin to create a trail, it's useful to toggle on visibility of attachments so you can more easily discern how their spacing affects the trail's width. You can do so by enabling **Show Constraint Details** from Studio's **View** menu.

The following video demonstrates how attachments that are closer to each other create a trail with a smaller width:

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/trail/Attachment-Width-Between.mp4)


To create a trail on a part:

1. In the **Explorer** window, insert two [Attachments](../reference/engine/classes/Attachment.md) and a [Trail](../reference/engine/classes/Trail.md) object into the part.

   1. Hover over the part and click the **&CirclePlus;** button. A contextual menu displays.
   2. From the menu, insert two **Attachments** and one **Trail**.

      [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Part-Trail-Setup.png)

2. Select the new **Trail** object and assign its attachments. Ensure you assign each attachment property to a different [Attachment](../reference/engine/classes/Attachment.md) object.

   1. In the **Properties** window, select the **Attachment0** property. Your cursor changes.
   2. In the **Explorer** window, select the first attachment you created.
   3. Back in the **Properties** window, select the **Attachment1** property. Your cursor changes.
   4. In the **Explorer** window, select the second attachment you created.

3. Using the [Move](../parts/index.md#move) tool, position both attachments within the part according to how wide you want the trail to be.
4. To see the trail, move the part in any direction and the trail follows.



Trails require attachments to function properly. If you remove either [Attachment](../reference/engine/classes/Attachment.md) object from step 2, the trail stops rendering its texture.



## Customize trails

By experimenting with the following properties, you can customize a trail's visual appearance to make unique gameplay elements like wind gusts, sword slashes, and tire marks from fast cars.



The visual quality of your trails can change depending on the graphics settings on the player's device. To review your trail across quality levels, it's recommended to open [Studio Settings](../studio/setup.md#customization), search for **Editor Quality Level**, and set it to the both the lowest and highest level after you finish customizing your trail.



### Texture

The [Texture](../reference/engine/classes/Trail.md) property renders a texture across the length of the trail. You can set a trail's [Texture](../reference/engine/classes/Trail.md) property to any asset ID. For more information, including how to add or import your own textures, see [here](../projects/assets/manager.md#asset-import).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/trail/Textures.mp4)


### Color

The [Color](../reference/engine/classes/Trail.md) property tints the trail's texture to either a specific hue or a [ColorSequence](../reference/engine/datatypes/ColorSequence.md). The video below shows how a constant color compares with a gradient color across the trail's [lifetime](#lifetime).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/trail/Color-Static-Gradient.mp4)






### Constant Color



1. In the **Explorer** window, select the trail.
2. In the **Properties** window, select the **Color** property. You can either:

   1. Click on the color square to open the **Colors** pop-up window and select a color.
   2. Input three numbers into the RGB color value field.

   [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Color-Input-Options.png)





### Color Gradient



1. In the **Explorer** window, select the trail.
1. In the **Properties** window, click inside the **Color** property field, then click the **&ctdot;** button.

   [Upstream media: Button to open color sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Color-Open-Sequence.png)

   In the color sequence popup, each triangle on the bottom axis is a
   **keypoint** that determines the color value of the trail at that
   point in its lifetime.

	 [Upstream media: Keypoints labeled in color sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-White-Keypoints-Labeled.png)

1. Click the keypoint at the start of the color sequence, click the
   small square next to **Color**, and select a color from the popup window.

	 [Upstream media: Color sequence popup from red to white](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-Red-White.png)

1. If you want the trail to change color near the end of its lifetime, click the keypoint at the end of the color sequence, click the small square next to **Color**, and select a color from the popup window.

   [Upstream media: Color sequence popup from red to purple](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-Red-Purple.png)

1. For more customization, you can:

   - Add another keypoint by clicking anywhere on the graph.
   - Make a color change sooner or later within the gradient by dragging an intermediary keypoint to a new position.
   - Delete an intermediary keypoint by selecting it and clicking the **Delete** button.
   - Reset the entire sequence by clicking the **Reset** button.






### Transparency

The [Transparency](../reference/engine/classes/Trail.md) property sets the transparency of the trail's segments over its [Lifetime](../reference/engine/classes/Trail.md). It can be a consistent value or a [NumberSequence](../reference/engine/datatypes/NumberSequence.md) with ranges from **0** (totally opaque) to **1** (fully clear).





### Constant Opacity



1. In the **Explorer** window, select the trail.
2. In the **Properties** window, select the **Transparency** property.
3. Input the desired opacity for the trail.





### Number Sequence



1. In the **Explorer** window, select the trail.
1. In the **Properties** window, click inside the **Transparency** property field, then click the **&ctdot;** button.

   [Upstream media: Button to open number sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Transparency-Open-Sequence.png)

   In the number sequence popup, each square at the start and end of the graph is a **keypoint** that determines the opacity value of the trail at that
   point along its span. By default, the graph defaults to a straight line and the trail is of consistent opacity.

   [Upstream media: Keypoints labeled in number sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/NumberSequence-0-0-Keypoints-Labeled.png)

1. Perform any of the following actions:

   - To change the opacity at a point, click on a keypoint and either
     drag it up or down, or enter a value in the **Value** field.
   - To insert a new keypoint, click on any point in the graph.
   - To delete a keypoint, select it and click the **Delete** button.
   - Reset the entire sequence by clicking the **Reset** button.

   [Upstream media: Number sequence popup from 0 to 1 to 0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/NumberSequence-0-1-0.png)






### Lifetime

The [Lifetime](../reference/engine/classes/Trail.md) property allows you to set the duration of the trail in seconds. When you decrease the value of this property, the trail moves through the space more quickly and consequently cuts down the length of the trail. This can provide the object with a faster, more animated visual
appearance.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/trail/Lifetime.mp4)


Trail with lifetime of 0.5 (left) vs. trail with lifetime of 3.0 (right)




### Texture length/mode

A trail's [TextureLength](../reference/engine/classes/Trail.md) and [TextureMode](../reference/engine/classes/Trail.md) determine how its [texture](#texture) scales, repeats, and moves along with the trail's attachments.





### Scaling and Repetition



When [TextureMode](../reference/engine/classes/Trail.md) is set to [TextureMode.Wrap](../reference/engine/enums/TextureMode.md) or [TextureMode.Static](../reference/engine/enums/TextureMode.md), the [TextureLength](../reference/engine/classes/Trail.md) property sets the length of the texture as it repeats across the trail's length.

[Upstream media: TextureMode diagram with Wrap mode](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/TextureMode/Wrap-Static.png)

When [TextureMode](../reference/engine/classes/Trail.md) is set to [TextureMode.Stretch](../reference/engine/enums/TextureMode.md), the texture will repeat [TextureLength](../reference/engine/classes/Trail.md) times across the trail's overall length.

[Upstream media: TextureMode diagram with Stretch mode](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/TextureMode/Stretch.png)





### Movement



The [TextureMode](../reference/engine/classes/Trail.md) property also affects the **movement** of the trail's texture as follows:

- If set to [TextureMode.Stretch](../reference/engine/enums/TextureMode.md), the texture will stretch out based on the lifetime of the trail, and shrink inwards if the trail's attachments stop moving.

- If set to [TextureMode.Wrap](../reference/engine/enums/TextureMode.md), the texture will be tiled as the length of the trail changes, but the textures will remain stationary relative to their attachments.

- If set to [TextureMode.Static](../reference/engine/enums/TextureMode.md), the texture will be rolled out as the attachments move, and they will remain in place until their lifetime is met. This setting is ideal for trail textures that should appear "stamped" where rendered, such as paw prints or tire tracks.






### Facing

A trail is a 2D projection existing in 3D space, meaning that it may not be visible from every angle. The [FaceCamera](../reference/engine/classes/Trail.md) property, when set to `true`, ensures that the trail always faces the [CurrentCamera](../reference/engine/classes/Workspace.md), regardless of its orientation.

Related: [Subject index](../../Indexes/effects.md) · [Reference home](../../INDEX.md)
