---
title: Highlight — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Highlight.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Highlight.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Highlight

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Highlight.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A visual effect which you can use to call attention to a specific object
within an experience.


The [Highlight](Highlight.md) instance is a visual effect which you can use to call
attention to a specific object within an experience. Every highlight effect
has a silhouette **outline** that surrounds the object and a solid overlay
**interior** that displays over the object. You can customize both of these
components independently to modify the highlight's visual appearance.

<table size="small">
  <tbody>
    <tr>
      <td width="30%">
        

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineTransparency-1.jpg)
        
Base object

        

      </td>
      <td width="30%">
        

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/Adding-Highlight.jpg)
        
White outline, 50% red interior

        

      </td>
      <td width="30%">
        

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/Overview-Yellow-Outline.jpg)
        
Yellow outline, black interior

        

      </td>
    </tr>
  </tbody>
</table>

Useful applications of the highlight effect include:

- Providing visual feedback that an object is important and/or interactable.
- Making distant objects visible through objects that are closer to the user.
- Indicating the current position and status of other characters.

#### Limitations

As a performance limit, Studio only displays 255 simultaneous
[Highlight](Highlight.md) instances on the client at a time. If you exceed this limit,
the additional instances are silently ignored. Note that while a
[Highlight](Highlight.md) with [Enabled](Highlight.md) set to `false`
doesn't display, it still takes one of the 255 available slots, so if you plan
to permanently disable a [Highlight](Highlight.md) instance, it's best to delete it
rather than disable it.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### Highlight.Adornee

The [Instance](Instance.md) that the [Highlight](Highlight.md) is applied to.


The [Instance](Instance.md) for which to apply the [Highlight](Highlight.md), used to
apply the effect to an [Instance](Instance.md) outside of a child/parent
relationship.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Highlight.DepthMode

Controls how the [Highlight](Highlight.md) effect displays with respect to other
objects in the world.


Controls how the [Highlight](Highlight.md) effect displays with respect to other
objects in the world. You can set this property to one of the following
options:

- [AlwaysOnTop](../enums/HighlightDepthMode.md) — Allows the highlight
  to display regardless if there are objects between the camera and the
  highlighted object. This means the viewer is always able to see the
  highlight regardless of what is between the highlighted object and the
  camera.

- [Occluded](../enums/HighlightDepthMode.md) — Hides the highlight if
  there are objects between the camera and the highlighted object. This
  means the viewer is only able to see the object if there are no
  obstructing objects between the highlighted object and the camera's
  view.

<table size="small">
<tbody>
  <tr>
    <td width="50%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/DepthMode-AlwaysOnTop.jpg)
      
DepthMode = AlwaysOnTop

      

    </td>
    <td width="50%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/DepthMode-Occluded.jpg)
      
DepthMode = Occluded

      

    </td>
  </tr>
</tbody>
</table>


**Type:** HighlightDepthMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Highlight.Enabled

Sets whether or not the highlight is enabled.


Sets whether or not the highlight is enabled. This does not impact
performance, but disabled [Highlight](Highlight.md) instances will still take one
of the 255 available slots. If you plan to permanently disable a
[Highlight](Highlight.md) instance, it's best to delete it rather than disable it.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Highlight.FillColor

Sets the [Color3](../datatypes/Color3.md) value of the highlight's interior.


Sets the [Color3](../datatypes/Color3.md) value of the highlight's interior.

<table size="small">
<tbody>
  <tr>
    <td width="30%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillColor-Red.jpg)
      
FillColor = [255, 100, 50]

      

    </td>
    <td width="30%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillColor-Green.jpg)
      
FillColor = [0, 255, 125]

      

    </td>
    <td width="30%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillColor-Blue.jpg)
      
FillColor = [75, 150, 255]

      

    </td>
  </tr>
</tbody>
</table>


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Highlight.FillTransparency

Sets the transparency of the highlight's interior.


Sets the visibility of the highlight's interior to any value between the
default value of **0** (opaque) and **1** (invisible). You can use this
property to determine how much of the object's existing color you want
viewers to see.

<table size="small">
<tbody>
  <tr>
    <td width="30%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillTransparency-0.jpg)
      
FillTransparency = 0

      

    </td>
    <td width="30%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillTransparency-Half.jpg)
      
FillTransparency = 0.5

      

    </td>
    <td width="30%">
      

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/FillTransparency-1.jpg)
      
FillTransparency = 1

      

    </td>
  </tr>
</tbody>
</table>


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Highlight.OutlineColor

Sets the [Color3](../datatypes/Color3.md) value of the highlight's outline.


Sets the [Color3](../datatypes/Color3.md) value of the highlight's outline.

<table size="small">
<tbody>
  <tr>
    <td width="30%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineColor-Red.jpg)
      
OutlineColor = [255, 100, 50]

      

    </td>
    <td width="30%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineColor-Green.jpg)
      
OutlineColor = [0, 255, 125]

      

    </td>
    <td width="30%">
      

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineColor-Blue.jpg)
      
OutlineColor = [75, 150, 255]

      

    </td>
  </tr>
</tbody>
</table>


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Highlight.OutlineTransparency

Sets the transparency of the highlight's outline.


Sets the visibility of the highlight's outline to a value between **0**
(opaque) and **1** (transparent).

<table size="small">
<tbody>
  <tr>
    <td width="30%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineTransparency-0.jpg)
      
OutlineTransparency = 0

      

    </td>
    <td width="30%">
      

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/OutlineTransparency-1.jpg)
      
OutlineTransparency = 1

      

    </td>
    <td width="30%">
    </td>
  </tr>
</tbody>
</table>


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#highlight) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
