---
title: Beams — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: effects/beams.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/beams.md
license: CC-BY-4.0 prose; MIT code samples
---

# Beams

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/beams.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

A [Beam](../reference/engine/classes/Beam.md) is an object that renders a [Texture](../reference/engine/classes/Texture.md) between two [Attachment](../reference/engine/classes/Attachment.md) objects. By setting beam properties, you can:

- Add a [texture](#texture) and [color gradient](#color) to create interesting visuals like waterfalls and force fields.
- Modify a beam's [transparency](#transparency) so that it fades over time.
- Warp its shape by changing the [width](#width) or [curve](#curve) of each attachment point.
- Specify the texture's [length and mode](#texture-lengthmode) to affect how it repeats across the beam's length.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/Showcase.mp4)


## Create beams

Before you begin to create a beam, it's useful to toggle on visibility of attachments so you can see where the beam starts and ends. You can do so by enabling **Show Constraint Details** from Studio's **View** menu.

To create a beam:

1. Create two parts and position them a short distance from each other. One will act as the start of the beam and the other as the end of the beam. Group the parts into a [Model](../reference/engine/classes/Model.md).
2. In the **Explorer** window, add an [Attachment](../reference/engine/classes/Attachment.md) object to each part:

   1. Hover over one part and click the &CirclePlus; button. A contextual menu displays.
   2. From the contextual menu, insert an **Attachment**.
   3. Repeat for the other part.

3. In the **Explorer** window, add a [Beam](../reference/engine/classes/Beam.md) object to the model:

   1. Hover over the model and click the &CirclePlus; button. A contextual menu displays.
   2. From the contextual menu, insert a **Beam**.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Model-Beam-Setup.png)

4. Select the new **Beam** object and assign its attachments. Ensure you assign each attachment property to a different [Attachment](../reference/engine/classes/Attachment.md) object.

   1. In the **Properties** window, select the **Attachment0** property. Your cursor changes.
   2. In the **Explorer** window, select the attachment of the part you want to be the start of your beam.
   3. Back in the **Properties** window, select the **Attachment1** property. Your cursor changes.
   4. In the **Explorer** window, select the attachment of the part you want to be the end of your beam.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/Default-Beam.png)

Default beam between two attachments






Beams require attachments to function properly. If you remove either attachment object from step 4, the beam stops rendering its texture.



## Customize beams

By experimenting with the following properties, you can customize a beam's visual appearance to make unique gameplay elements like force fields, waterfalls, and pathway obstacles.


  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/laser-traps-with-beams/laserTrap_beamExamples.mp4)





The visual quality of your beams can change depending on the graphics settings on the player's device. To review your beam across quality levels, it's recommended to open [Studio Settings](../studio/setup.md#customization), search for **Editor Quality Level**, and set it to the both the lowest and highest level after you finish customizing your beam.



### Texture

The [Texture](../reference/engine/classes/Beam.md) property renders that texture across the length of the beam. You can set a beam's [Texture](../reference/engine/classes/Beam.md) property to any asset ID. For more information, including how to add or upload your own textures, see [here](../projects/assets/manager.md#asset-import).

[Upstream media: A texture of dark gray circles against a grey background emits between two attachments.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/Texture-Applied.png)

A beam renders its texture using two triangles drawn between [Segments](../reference/engine/classes/Beam.md), and the segments are laid out between the two attachment points' orientation. When you rotate attachment points in different directions, segments also rotate.

[Upstream media: The same texture from the previous image is now curved because the attachments are in different orientations.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/Attachments-Rotated.png)

### Color

The [Color](../reference/engine/classes/Beam.md) property tints the beam's texture to either a specific hue, or to a gradient [ColorSequence](../reference/engine/datatypes/ColorSequence.md) across its entire span.





### Constant Color



1. In the **Explorer** window, select the beam.
2. In the **Properties** window, select the **Color** property. You can either:

   1. Click on the color square to open the **Colors** pop-up window and select a color.
   2. Input three numbers into the RGB color value field.

   [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Color-Input-Options.png)





### Color Gradient



1. In the **Explorer** window, select the beam.
1. In the **Properties** window, click inside the **Color** property field, then click the **&ctdot;** button.

   [Upstream media: Button to open color sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Color-Open-Sequence.png)

   In the color sequence popup, each triangle on the bottom axis is a
   **keypoint** that determines the color value of the beam at that
   point along its span.

	 [Upstream media: Keypoints labeled in color sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-White-Keypoints-Labeled.png)

1. Click the keypoint at the start of the color sequence, click the
   small square next to **Color**, and select a color from the popup window.

	 [Upstream media: Color sequence popup from red to white](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-Red-White.png)

1. If you want the beam to change color near the end of its span, click the keypoint at the end of the color sequence, click the small square next to **Color**, and select a color from the popup window.

   [Upstream media: Color sequence popup from red to purple](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-Red-Purple.png)

1. For more customization, you can:

   - Add another keypoint by clicking anywhere on the graph.
   - Make a color change sooner or later within the gradient by dragging an intermediary keypoint to a new position.
   - Delete an intermediary keypoint by selecting it and clicking the **Delete** button.
   - Reset the entire sequence by clicking the **Reset** button.

   [Upstream media: Color sequence popup from red to cyan to purple](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/ColorSequence-Red-Cyan-Purple.png)

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/ColorSequence-Applied.png)






### Transparency

The [Transparency](../reference/engine/classes/Beam.md) property sets the transparency of the beam as a consistent value or as a [NumberSequence](../reference/engine/datatypes/NumberSequence.md) with ranges from **0** (totally opaque) to **1** (fully clear).





### Constant Opacity



1. In the **Explorer** window, select the beam.
1. In the **Properties** window, select the **Transparency** property.
1. Input the desired opacity for the beam.





### Number Sequence



1. In the **Explorer** window, select the beam.
1. In the **Properties** window, click inside the **Transparency** property field, then click the **&ctdot;** button.

   [Upstream media: Button to open number sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Transparency-Open-Sequence.png)

   In the number sequence popup, each square at the start and end of the graph is a **keypoint** that determines the opacity value of the beam at that
   point along its span. By default, the graph defaults to a straight line and the beam is of consistent opacity.

   [Upstream media: Keypoints labeled in number sequence popup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/NumberSequence-0-0-Keypoints-Labeled.png)

1. Perform any of the following actions:

   - To change the opacity at a point, click on a keypoint and either
     drag it up or down, or enter a value in the **Value** field.
   - To insert a new keypoint, click on any point in the graph.
   - To delete a keypoint, select it and click the **Delete** button.
   - Reset the entire sequence by clicking the **Reset** button.

   [Upstream media: Number sequence popup from 0 to 1 to 0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/NumberSequence-0-1-0.png)

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/Transparency-Applied.png)






### Width

You can set the beam's width in studs at each endpoint by configuring the
[Width0](../reference/engine/classes/Beam.md) and [Width1](../reference/engine/classes/Beam.md) properties. A higher value equates to a larger width and a lower value equates to a smaller width. If you set either value to smaller than 0, Studio sets it back to **0**.

The beam below has a [Width0](../reference/engine/classes/Beam.md) value of **0.5** and a
[Width1](../reference/engine/classes/Beam.md) value of **3**.

[Upstream media: A texture emits between two attachments. The texture starts with a small width and ends with a large width.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/Width-Adjusted.png)

### Texture length/mode

A beam's [TextureLength](../reference/engine/classes/Beam.md) and [TextureMode](../reference/engine/classes/Beam.md) determine how its [texture](#texture) repeats across its length.

When [TextureMode](../reference/engine/classes/Beam.md) is set to [TextureMode.Wrap](../reference/engine/enums/TextureMode.md) or [TextureMode.Static](../reference/engine/enums/TextureMode.md), the texture repetitions will equal the beam's overall length (in&nbsp;studs) divided by its [TextureLength](../reference/engine/classes/Beam.md).

[Upstream media: TextureMode diagram with Wrap or Static mode](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/TextureMode/Wrap-Static.png)



When [TextureMode](../reference/engine/classes/Beam.md) is set to [TextureMode.Stretch](../reference/engine/enums/TextureMode.md), the texture will repeat [TextureLength](../reference/engine/classes/Beam.md) times across the beam's overall length.

[Upstream media: TextureMode diagram with Stretch mode](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/TextureMode/Stretch.png)



### Facing

A beam is a 2D projection existing in 3D space, meaning that it may not be visible from every angle. The [FaceCamera](../reference/engine/classes/Beam.md) property, when set to `true`, ensures that the beam always faces the [CurrentCamera](../reference/engine/classes/Workspace.md), regardless of its orientation.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/FaceCamera.mp4)


Default vs. FaceCamera




### Curve

Beams are configured to use a cubic Bézier curve formed by four control points. This means they are not constrained to straight lines and the curve of the beam can be modified by changing [CurveSize0](../reference/engine/classes/Beam.md), [CurveSize1](../reference/engine/classes/Beam.md), and the orientation of the beam's [Attachments](../reference/engine/classes/Attachment.md).

- **P0** — The start of the beam; position of [Attachment0](../reference/engine/classes/Beam.md).
- **P1** — [CurveSize0](../reference/engine/classes/Beam.md) studs away from [Attachment0](../reference/engine/classes/Beam.md), in the positive **X** direction of [Attachment0](../reference/engine/classes/Beam.md).
- **P2** — [CurveSize1](../reference/engine/classes/Beam.md) studs away from [Attachment1](../reference/engine/classes/Beam.md), in the negative **X** direction of [Attachment1](../reference/engine/classes/Beam.md).
- **P3** — The end of the beam; position of [Attachment1](../reference/engine/classes/Beam.md).

[Upstream media: Beam curvature diagram](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/Beam/Curvature-Diagram.png)

[Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/lighting-and-effects/beam/Curves-Applied.png)

Related: [Subject index](../../Indexes/effects.md) · [Reference home](../../INDEX.md)
