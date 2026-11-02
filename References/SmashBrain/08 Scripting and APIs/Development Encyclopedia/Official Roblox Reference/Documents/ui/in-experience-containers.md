---
title: In-game UI containers — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/in-experience-containers.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/in-experience-containers.md
license: CC-BY-4.0 prose; MIT code samples
---

# In-game UI containers

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/in-experience-containers.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

In-game UI containers hold [GuiObjects](../reference/engine/classes/GuiObject.md) that you want to display within your game's 3D world.

- A [SurfaceGui](../reference/engine/classes/SurfaceGui.md) allows for the rendering of UI objects onto a part's surface in the 3D world while also allowing for basic user interaction to occur.
- A [BillboardGui](../reference/engine/classes/BillboardGui.md) is a container for UI objects to appear in the 3D space but always face the camera.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/Showcase.mp4)


## Surface UI

Similar to [Decals](../reference/engine/classes/Decal.md) and [Textures](../reference/engine/classes/Texture.md), UI objects such as [TextLabels](../reference/engine/classes/TextLabel.md) and [ImageLabels](../reference/engine/classes/ImageLabel.md) parented to a [SurfaceGui](../reference/engine/classes/SurfaceGui.md) face the same direction as the surface they're on, editable through the [SurfaceGui.Face](../reference/engine/classes/SurfaceGui.md) property.

[Upstream media: SurfaceGui on a 3D part in the place with an ImageLabel child to depict a screen console.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/SurfaceGui-Diagram.jpg)

To apply a [SurfaceGui](../reference/engine/classes/SurfaceGui.md) to an in-game [BasePart](../reference/engine/classes/BasePart.md), simply parent it to that part and set the [SurfaceGui.Face](../reference/engine/classes/SurfaceGui.md) property. Child UI objects then appear on that face of the parent part.



	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Part-SurfaceGui-ImageLabel.png)
	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/SurfaceGui-Face-Top.png)
	




Alternatively, you can place the [SurfaceGui](../reference/engine/classes/SurfaceGui.md) inside a container like [StarterGui](../reference/engine/classes/StarterGui.md) and then set its [Adornee](../reference/engine/classes/SurfaceGui.md) property to any [BasePart](../reference/engine/classes/BasePart.md), as well as the target [Face](../reference/engine/classes/SurfaceGui.md). Setting [Adornee](../reference/engine/classes/SurfaceGui.md) overrides direct parent association, allowing for more flexibility in placement since it can be set from a script during runtime.



	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterGui-SurfaceGui.png)
	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/SurfaceGui-Adornee-Face.png)
	






Interactive UI elements like [ImageButtons](../reference/engine/classes/ImageButton.md) and [TextButtons](../reference/engine/classes/TextButton.md) inside a [SurfaceGui](../reference/engine/classes/SurfaceGui.md) will only receive user input if they are parented to the player's [PlayerGui](../reference/engine/classes/PlayerGui.md), typically via placing the [SurfaceGui](../reference/engine/classes/SurfaceGui.md) inside [StarterGui](../reference/engine/classes/StarterGui.md) as noted above. Additionally, the part's [CanQuery](../reference/engine/classes/BasePart.md) property must be `true` for the interactive UI element to receive input.





To assist in choosing the correct face for a [SurfaceGui](../reference/engine/classes/SurfaceGui.md), right-click the target part and select **Show&nbsp;Orientation&nbsp;Indicator**. This displays a blue circle with an **F** and a line attached to the object's [Front](../reference/engine/enums/NormalId.md) face, and a green arrow that points in the direction of the object's [Top](../reference/engine/enums/NormalId.md) face.



### Size and position

The "canvas" of a [SurfaceGui](../reference/engine/classes/SurfaceGui.md) occupies the entire [Face](../reference/engine/classes/SurfaceGui.md) of the parent or [Adornee](../reference/engine/classes/SurfaceGui.md) part. As a best practice, it's recommended that you use **scale** values for the [size](position-and-size.md#size) and [position](position-and-size.md#position) of child UI objects like [ImageLabels](../reference/engine/classes/ImageLabel.md). You can also apply a [UIAspectRatioConstraint](../reference/engine/classes/UIAspectRatioConstraint.md) to children of the [SurfaceGui](../reference/engine/classes/SurfaceGui.md) to maintain their desired aspect ratio regardless of the face's size.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/SurfaceGui-Sizing.mp4)


### Occlusion mode

The [AlwaysOnTop](../reference/engine/classes/SurfaceGui.md) property determines whether the [SurfaceGui](../reference/engine/classes/SurfaceGui.md) will render over top of 3D content or be occluded by it. When set to `false` (default), the [SurfaceGui](../reference/engine/classes/SurfaceGui.md) renders like other 3D content and is occluded by other 3D objects. When set to `true`, it always renders over top of 3D content and it is not influenced by [brightness/light](#brightness-and-light-influence) in the 3D environment.

### Brightness and light influence

[Brightness](../reference/engine/classes/SurfaceGui.md) and [LightInfluence](../reference/engine/classes/SurfaceGui.md) work in conjunction to determine how environmental light affects the UI content of the [SurfaceGui](../reference/engine/classes/SurfaceGui.md).

[Brightness](../reference/engine/classes/SurfaceGui.md) determines the factor by which emitted light is scaled in a range of `0` to `1000`, letting you match the [SurfaceGui](../reference/engine/classes/SurfaceGui.md) to its environment. For instance, a video billboard can be brightened inside a dark room by increasing [Brightness](../reference/engine/classes/SurfaceGui.md) to `10`.

[LightInfluence](../reference/engine/classes/SurfaceGui.md) controls how much the [SurfaceGui](../reference/engine/classes/SurfaceGui.md) is influenced by lighting in the place, in a range from `0` to `1`. Setting this to `1` means that surrounding lighting has complete control over the appearance, while setting it to `0` means that the lighting has no effect.





### Brightness = 0


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/SurfaceGui-Brightness-0.jpg)




### Brightness = 10


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/SurfaceGui-Brightness-10.jpg)







Note that [Brightness](../reference/engine/classes/SurfaceGui.md) is inaccessible in Studio and has no effect when either [LightInfluence](../reference/engine/classes/SurfaceGui.md) is `1` or [AlwaysOnTop](../reference/engine/classes/SurfaceGui.md) is `true`.



### Distance visibility

[MaxDistance](../reference/engine/classes/SurfaceGui.md) controls how far from the camera the [SurfaceGui](../reference/engine/classes/SurfaceGui.md) will be displayed before it stops rendering. A value of `0` means there is no limit and it will render infinitely far away. The default value of `1000` works fine for most cases.

For [SurfaceGuis](../reference/engine/classes/SurfaceGui.md) that appear outdoors, it's recommended that [MaxDistance](../reference/engine/classes/SurfaceGui.md) is high enough to ensure that the container's UI is sufficiently small on the screen when it appears or disappears, minimizing the sudden pop‑in/out effect.

### Display order

If multiple [SurfaceGui](../reference/engine/classes/SurfaceGui.md) containers exist on the same face, you can layer them by Z‑index through their [ZOffset](../reference/engine/classes/SurfaceGui.md) property (changing this does not visually "lift" or "sink" the container from the surface).

## Billboard UI

The [BillboardGui](../reference/engine/classes/BillboardGui.md) container displays UI objects in the 3D space but, unlike [SurfaceGui](../reference/engine/classes/SurfaceGui.md), children of a [BillboardGui](../reference/engine/classes/BillboardGui.md) always face the camera. This container is useful for displaying front‑facing info above in-game objects such as health meters or names above player characters, markers to guide players to an object in the 3D world, and more.

[Upstream media: BillboardGui with a TextLabel describing the screen console it floats above.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/BillboardGui-Diagram.jpg)

To link a [BillboardGui](../reference/engine/classes/BillboardGui.md) to an in-game [BasePart](../reference/engine/classes/BasePart.md) or [Attachment](../reference/engine/classes/Attachment.md), simply parent it to that part or attachment and, if desired, adjust its [size/position](#size-and-position-1).



	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Part-BillboardGui-ImageLabel.png)
	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Part-Attachment-BillboardGui-ImageLabel.png)
	




Alternatively, you can place the [BillboardGui](../reference/engine/classes/BillboardGui.md) inside a container like [StarterGui](../reference/engine/classes/StarterGui.md) and then set its [Adornee](../reference/engine/classes/BillboardGui.md) property to any [BasePart](../reference/engine/classes/BasePart.md) or [Attachment](../reference/engine/classes/Attachment.md). This method offers more flexibility in placement since [Adornee](../reference/engine/classes/BillboardGui.md) can be set from a script during runtime, for example to place a [BillboardGui](../reference/engine/classes/BillboardGui.md) over the head of player characters during runtime.



Interactive UI elements like [ImageButtons](../reference/engine/classes/ImageButton.md) and [TextButtons](../reference/engine/classes/TextButton.md) inside a [BillboardGui](../reference/engine/classes/BillboardGui.md) will only receive user input if they are parented to the player's [PlayerGui](../reference/engine/classes/PlayerGui.md), typically via placing the [BillboardGui](../reference/engine/classes/BillboardGui.md) inside [StarterGui](../reference/engine/classes/StarterGui.md) as noted above.



### Size and position

For billboard sizing, the [scale](position-and-size.md#size) components of the [Size](../reference/engine/classes/BillboardGui.md) property set the billboard's stud size in 3D space. For example, a setting of 
`{10, 0},{2, 0}`
 
([UDim2.fromScale(10, 2)](https://create.roblox.com/docs/reference/engine/datatypes/UDim2.md%29)
 forms a billboard with a 10:2 aspect ratio that scales larger or smaller depending on its distance from the camera.

For positioning, the [StudsOffset](../reference/engine/classes/BillboardGui.md) property shifts the billboard canvas on the **X** axis (left/right), **Y** axis (up/down), and **Z** axis (forward/back) relative to the camera.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/BillboardGui-Sizing-Positioning.mp4)




When creating a size-scaled [BillboardGui](../reference/engine/classes/BillboardGui.md) that contains a [TextLabel](../reference/engine/classes/TextLabel.md), it's useful to enable the label's [TextScaled](../reference/engine/classes/TextLabel.md) property so that its text scales along with the billboard canvas as the camera distance changes.



### Occlusion mode

The [AlwaysOnTop](../reference/engine/classes/BillboardGui.md) property determines whether the [BillboardGui](../reference/engine/classes/BillboardGui.md) will render over top of 3D content or be occluded by it. When set to `false` (default), the [BillboardGui](../reference/engine/classes/BillboardGui.md) renders like other 3D content and is occluded by other 3D objects. When set to `true`, it always renders over top of 3D content and it is not influenced by [brightness/light](#brightness-and-light-influence-1) in the 3D environment.

### Brightness and light influence

[Brightness](../reference/engine/classes/BillboardGui.md) and [LightInfluence](../reference/engine/classes/BillboardGui.md) work in conjunction to determine how environmental light affects the UI content of the [BillboardGui](../reference/engine/classes/BillboardGui.md).

[Brightness](../reference/engine/classes/BillboardGui.md) determines the factor by which emitted light is scaled in a range of `0` to `1000`, letting you match the [BillboardGui](../reference/engine/classes/BillboardGui.md) to its environment. For instance, a video billboard can be brightened inside a dark room by increasing [Brightness](../reference/engine/classes/BillboardGui.md) to `10`.

[LightInfluence](../reference/engine/classes/BillboardGui.md) controls how much the [BillboardGui](../reference/engine/classes/BillboardGui.md) is influenced by lighting in the place, in a range from `0` to `1`. Setting this to `1` means that surrounding lighting has complete control over the appearance, while setting it to `0` means that the lighting has no effect.





### LightInfluence = 1


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/BillboardGui-LightInfluence-1.jpg)




### LightInfluence = 0


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/BillboardGui-LightInfluence-0.jpg)







Note that [Brightness](../reference/engine/classes/BillboardGui.md) is inaccessible in Studio and has no effect when either [LightInfluence](../reference/engine/classes/BillboardGui.md) is `1` or [AlwaysOnTop](../reference/engine/classes/BillboardGui.md) is `true`.



### Distance visibility

[MaxDistance](../reference/engine/classes/BillboardGui.md) controls how far from the camera the [BillboardGui](../reference/engine/classes/BillboardGui.md) will be displayed before it stops rendering. A value of `0` or `inf` (default) means there is no limit and it will render infinitely far away.

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
