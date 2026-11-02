---
title: UI 9-slice design — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/9-slice.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/9-slice.md
license: CC-BY-4.0 prose; MIT code samples
---

# UI 9-slice design

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/9-slice.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

When creating UI with custom borders and corners, you'll often need to render elements at different aspect ratios and visually surround [localized text](../production/localization/index.md) or other contents of unknown dimensions.
This lets you create UI elements of varying sizes without distorting the borders or corners.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Comparison-Without.png)
    
Without 9-Slice

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Comparison-With.png)
    
With 9-Slice

  

</GridContainer>

Under the **9-slice** approach, one image (a single Roblox image asset) is
internally divided into nine sub-images, each with different scaling rules.
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Concept-Diagram.png)

<table>
    <thead>
        <tr>
            <th>Sub-image</th>
            <th>Scaling</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>1</strong> <strong>3</strong> <strong>7</strong> <strong>9</strong> (corners)</td>
            <td>none</td>
        </tr>
        <tr>
            <td><strong>2</strong> <strong>8</strong> (top/bottom edges)</td>
            <td>horizontal</td>
        </tr>
        <tr>
            <td><strong>4</strong> <strong>6</strong> (left/right edges)</td>
            <td>vertical</td>
        </tr>
        <tr>
            <td><strong>5</strong> (center)</td>
            <td>horizontal + vertical</td>
        </tr>
    </tbody>
</table>

## Studio editor

Slice configuration is possible by directly setting the [ScaleType](../reference/engine/enums/ScaleType.md) and slice properties on an image label or button, but Studio's built-in **9-Slice Editor** is more intuitive.

### Opening the editor

To open the visual **9-Slice Editor** in Studio:

1. Select an [ImageLabel](../reference/engine/classes/ImageLabel.md) or [ImageButton](../reference/engine/classes/ImageButton.md) with a valid asset ID entered into its **Image** field.

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Properties-Image.png)

1. Set the **ScaleType** property to **Slice**.

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Properties-ScaleType.png)

1. Click on the **SliceCenter** property that appears, then click on the **&hellip;** within the row.

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Properties-SliceCenter.png)

1. In the window that opens, 4 red lines overlay the image, representing the edges of the slices. The source image size is also displayed.

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Editor-View.png)

### Set offsets

In Studio, drag the red lines to set the **offsets** from the left, right, top,
and bottom edges of the image.



If you need better precision, enter offset values
in the fields on the right side of the editor window.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Offset-Diagram.png)

As you reposition the dragger lines, the UI element automatically updates to show the result.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Example-A-Editor.png)
    
Slice setup

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Example-A-ImageLabel.png)
    
Result on 500×200 ImageLabel

  

</GridContainer>

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Example-B-Editor.png)
    
Slice setup

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/9-slice/9-Slice-Example-B-ImageLabel.png)
    
Result on 500×200 ImageLabel

  

</GridContainer>



The offset values are different from the UI object's <strong>SliceCenter</strong> property values and represent the number of pixels between an edge of the source image and the dragger associated with that side.

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
