---
title: Highlighting objects — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: effects/highlighting.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/highlighting.md
license: CC-BY-4.0 prose; MIT code samples
---

# Highlighting objects

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/effects/highlighting.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The [Highlight](../reference/engine/classes/Highlight.md) instance is a visual effect which you can use to call attention to a specific object within a game. Every highlight effect has a silhouette **outline** that surrounds the object and a solid overlay
**interior** that displays over the object. You can customize both of these components independently to modify the highlight's visual appearance.

<GridContainer numColumns="3">
  

    [Upstream media: A tree mesh against a grey background.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineTransparency-1.jpg)
    
Base object

  

  

    [Upstream media: The same tree mesh with a yellow outline and a black highlight interior.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/Overview-Yellow-Outline.jpg)
    
Yellow outline and black interior

  

  

    [Upstream media: The same tree mesh with a black outline and a yellow highlight interior.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/Overview-Yellow-Interior.jpg)
    
Black outline and yellow interior

  

</GridContainer>

Useful applications of the highlight effect include:

- Providing visual feedback that an object is important and/or interactable.
- Making distant objects visible through objects that are closer to the user.
- Indicating the current position and status of other characters.

## Add highlights

As a performance limit, Studio only displays 255 simultaneous [Highlight](../reference/engine/classes/Highlight.md) instances on the client-side at a time. If you add more than this limit, the additional [Highlight](../reference/engine/classes/Highlight.md) instances are silently ignored.

Note also that highlights on low-end devices may be more pixelated but will otherwise look the same as on other devices with any combination of settings.

### Parent to objects

To add a highlight effect to an object, you can parent a new [Highlight](../reference/engine/classes/Highlight.md) directly to the object.

1. In the **Explorer** window, hover over either a [Model](../reference/engine/classes/Model.md) or a [BasePart](../reference/engine/classes/BasePart.md), then click the &CirclePlus; button. A contextual menu displays.
2. From the menu, insert a **Highlight**. The highlight displays on the object with its default property values that create a white outline and a red tint overlay.

   [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/Adding-Highlight.jpg)

### Set the adornee

Alternatively, you can place the [Highlight](../reference/engine/classes/Highlight.md) instance outside of a child/parent relationship either within the workspace, [StarterPlayer](../reference/engine/classes/StarterPlayer.md), [StarterGui](../reference/engine/classes/StarterGui.md), [StarterPack](../reference/engine/classes/StarterPack.md), or [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md), then set its [Adornee](../reference/engine/classes/Highlight.md) property to the [Model](../reference/engine/classes/Model.md) or [BasePart](../reference/engine/classes/BasePart.md) that you want to highlight.

## Customize highlights

You can change the properties of a [Highlight](../reference/engine/classes/Highlight.md) instance to create interesting visual effects that properly highlight objects in theme with your game.

### OutlineColor

The [OutlineColor](../reference/engine/classes/Highlight.md) property sets the [Color3](../reference/engine/datatypes/Color3.md) value of the highlight's outline.

<GridContainer numColumns="3">
  

    [Upstream media: A tree mesh with red outline.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineColor-Red.jpg)
    
OutlineColor = [255, 100, 50]

  

  

    [Upstream media: A tree mesh with green outline.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineColor-Green.jpg)
    
OutlineColor = [0, 255, 125]

  

  

    [Upstream media: A tree mesh with blue outline.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineColor-Blue.jpg)
    
OutlineColor = [75, 150, 255]

  

</GridContainer>

### OutlineTransparency

The [OutlineTransparency](../reference/engine/classes/Highlight.md) property sets the visibility of the highlight's outline to any value between the default value of **0** (opaque) and **1** (invisible).

<GridContainer numColumns="3">
  

    [Upstream media: A tree mesh with black opaque outline.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineTransparency-0.jpg)
    
OutlineTransparency = 0

  

  

    [Upstream media: A tree mesh with transparent outline.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineTransparency-1.jpg)
    
OutlineTransparency = 1

  

</GridContainer>

### FillColor

The [FillColor](../reference/engine/classes/Highlight.md) property sets the [Color3](../reference/engine/datatypes/Color3.md) value of the highlight's interior.

<GridContainer numColumns="3">
  

    [Upstream media: A tree mesh with a red fill.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillColor-Red.jpg)
    
FillColor = [255, 100, 50]

  

  

    [Upstream media: A tree mesh with a red fill.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillColor-Green.jpg)
    
FillColor = [0, 255, 125]

  

  

    [Upstream media: A tree mesh with a blue fill.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillColor-Blue.jpg)
    
FillColor = [75, 150, 255]

  

</GridContainer>

### FillTransparency

The [FillTransparency](../reference/engine/classes/Highlight.md) property sets the visibility of the highlight's interior to any value between the default value of **0** (opaque) and **1** (invisible). You can use this property to determine how much of the object's existing color you want viewers to see.

<GridContainer numColumns="3">
  

    [Upstream media: A tree mesh with an opaque black fill.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillTransparency-0.jpg)
    
FillTransparency = 0

  

  

    [Upstream media: A tree mesh with a semi-transparent black fill.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillTransparency-Half.jpg)
    
FillTransparency = 0.5

  

  

    [Upstream media: A tree mesh with a transparent black fill.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillTransparency-1.jpg)
    
FillTransparency = 1

  

</GridContainer>

### DepthMode

The [DepthMode](../reference/engine/classes/Highlight.md) property controls how the effect displays with respect to other objects in the world.

- [AlwaysOnTop](../reference/engine/enums/HighlightDepthMode.md) — Allows the highlight to display regardless if there are objects between the camera and the highlighted object. This means the viewer is always able to see the highlight regardless of what is between the highlighted object and the camera.

- [Occluded](../reference/engine/enums/HighlightDepthMode.md) — Hides the highlight if there are objects between the camera and the highlighted object. This means the viewer is only able to see the object if there are no obstructing objects between the highlighted object and the camera's view.





### AlwaysOnTop


[Upstream media: Two objects are behind pillars, but because their AlwayOnTop property is set to true, you can still see the objects and their highlight.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/DepthMode-AlwaysOnTop.jpg)




### Occluded


[Upstream media: Two objects are behind pillars, but because their Occuluded property is set to true, you can only see the objects and their highlight in areas where they are unobstructed.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/DepthMode-Occluded.jpg)





### Enabled

The [Enabled](../reference/engine/classes/Highlight.md) property allows you to quickly enable or disable the highlight **without any impact on performance**.



While a disabled [Highlight](../reference/engine/classes/Highlight.md) doesn't display, it still takes one of the 255 available [Highlight](../reference/engine/classes/Highlight.md) slots. If you plan to permanently disable a [Highlight](../reference/engine/classes/Highlight.md) instance, it's best to delete the highlight rather than disable it.



## Performance tips

While you have a lot of options to customize [Highlight](../reference/engine/classes/Highlight.md) instances, the following tips are recommended to increase your game's performance on all devices:

- Adding or removing a [Highlight](../reference/engine/classes/Highlight.md) can cause a geometry rebuilding step that might lead to performance spikes and extra draw calls. If you want to change a [Highlight](../reference/engine/classes/Highlight.md) instance's appearance or temporarily hide/display it on an object, it's best to customize the properties of the [Highlight](../reference/engine/classes/Highlight.md) instance directly, as changing any property of the [Highlight](../reference/engine/classes/Highlight.md) instance is lightweight and doesn't impact performance.

- Roblox draws objects in a back to front order, which can cause problems if you embed objects with a child [Highlight](../reference/engine/classes/Highlight.md) inside other objects that also have children [Highlight](../reference/engine/classes/Highlight.md) instances. For this reason, it's best to keep objects with [Highlight](../reference/engine/classes/Highlight.md) instances outside of a parent/child relationship with other objects with [Highlight](../reference/engine/classes/Highlight.md) instances.

- The first [Highlight](../reference/engine/classes/Highlight.md) rendered on the screen incurs most of the performance cost (up to 1 millisecond of GPU time on mobile devices). For additional highlights beyond the first, you should not see a significant performance impact on any platform.

- On mobile devices, highlights are more costly on performance when they cover more of the screen. On other platforms, highlights have the same performance cost regardless of their screen coverage.

- On all platforms, highlights that are not visible on the screen (whether disabled or fully transparent) incur no performance cost.

Related: [Subject index](../../Indexes/effects.md) · [Reference home](../../INDEX.md)
