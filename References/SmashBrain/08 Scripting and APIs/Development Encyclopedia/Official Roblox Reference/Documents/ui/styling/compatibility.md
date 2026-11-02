---
title: UI styling compatibility — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/styling/compatibility.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/styling/compatibility.md
license: CC-BY-4.0 prose; MIT code samples
---

# UI styling compatibility

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/styling/compatibility.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The following tables outline all of the classes and associated properties which can be styled. Additional support may be added over time, so please bookmark this page for reference.

## UI objects

### GuiObject

[GuiObject](../../reference/engine/classes/GuiObject.md) is an abstract class from which most UI classes inherit, including [frames](../frames.md), [labels](../labels.md), [buttons](../buttons.md), and more.

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[GuiObject.Active](../../reference/engine/classes/GuiObject.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[GuiObject.AnchorPoint](../../reference/engine/classes/GuiObject.md)</td>
    <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
  </tr>
  <tr>
    <td>[GuiObject.AutomaticSize](../../reference/engine/classes/GuiObject.md)</td>
    <td>[AutomaticSize](../../reference/engine/enums/AutomaticSize.md)</td>
  </tr>
  <tr>
    <td>[GuiObject.BackgroundColor](../../reference/engine/classes/GuiObject.md)</td>
    <td>[BrickColor](../../reference/engine/datatypes/BrickColor.md)</td>
  </tr>
  <tr>
    <td>[GuiObject.BackgroundColor3](../../reference/engine/classes/GuiObject.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
  </tr>
  <tr>
    <td>[GuiObject.BackgroundTransparency](../../reference/engine/classes/GuiObject.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[GuiObject.BorderColor3](../../reference/engine/classes/GuiObject.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
  </tr>
  <tr>
    <td>[GuiObject.BorderMode](../../reference/engine/classes/GuiObject.md)</td>
    <td>[BorderMode](../../reference/engine/enums/BorderMode.md)</td>
  </tr>
  <tr>
    <td>[GuiObject.BorderSizePixel](../../reference/engine/classes/GuiObject.md)</td>
    <td>integer</td>
  </tr>
  <tr>
    <td>[GuiObject.ClipsDescendants](../../reference/engine/classes/GuiObject.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[GuiObject.Interactable](../../reference/engine/classes/GuiObject.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[GuiObject.LayoutOrder](../../reference/engine/classes/GuiObject.md)</td>
    <td>integer</td>
  </tr>
  <tr>
    <td>[GuiObject.Position](../../reference/engine/classes/GuiObject.md)</td>
    <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
  </tr>
  <tr>
    <td>[GuiObject.Rotation](../../reference/engine/classes/GuiObject.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[GuiObject.Selectable](../../reference/engine/classes/GuiObject.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[GuiObject.SelectionOrder](../../reference/engine/classes/GuiObject.md)</td>
    <td>integer</td>
  </tr>
  <tr>
    <td>[GuiObject.Size](../../reference/engine/classes/GuiObject.md)</td>
    <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
  </tr>
  <tr>
    <td>[GuiObject.SizeConstraint](../../reference/engine/classes/GuiObject.md)</td>
    <td>[SizeConstraint](../../reference/engine/enums/SizeConstraint.md)</td>
  </tr>
  <tr>
    <td>[GuiObject.Transparency](../../reference/engine/classes/GuiObject.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[GuiObject.Visible](../../reference/engine/classes/GuiObject.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[GuiObject.ZIndex](../../reference/engine/classes/GuiObject.md)</td>
    <td>integer</td>
  </tr>
</tbody>
</table>

### GuiButton

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[GuiButton.AutoButtonColor](../../reference/engine/classes/GuiButton.md)</td>
    <td>boolean</td>
  </tr>
</tbody>
</table>

### TextLabel

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[TextLabel.Font](../../reference/engine/classes/TextLabel.md)</td>
    <td>[Font](../../reference/engine/enums/Font.md)</td>
  </tr>
  <tr>
    <td>[TextLabel.FontFace](../../reference/engine/classes/TextLabel.md)</td>
    <td>[Font](../../reference/engine/datatypes/Font.md)</td>
  </tr>
  <tr>
    <td>[TextLabel.LineHeight](../../reference/engine/classes/TextLabel.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[TextLabel.MaxVisibleGraphemes](../../reference/engine/classes/TextLabel.md)</td>
    <td>integer</td>
  </tr>
  <tr>
    <td>[TextLabel.OpenTypeFeatures](../../reference/engine/classes/TextLabel.md)</td>
    <td>string</td>
  </tr>
  <tr>
    <td>[TextLabel.RichText](../../reference/engine/classes/TextLabel.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[TextLabel.Text](../../reference/engine/classes/TextLabel.md)</td>
    <td>string</td>
  </tr>
  <tr>
    <td>[TextLabel.TextColor3](../../reference/engine/classes/TextLabel.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
  </tr>
  <tr>
    <td>[TextLabel.TextDirection](../../reference/engine/classes/TextLabel.md)</td>
    <td>[TextDirection](../../reference/engine/enums/TextDirection.md)</td>
  </tr>
  <tr>
    <td>[TextLabel.TextScaled](../../reference/engine/classes/TextLabel.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[TextLabel.TextSize](../../reference/engine/classes/TextLabel.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[TextLabel.TextStrokeColor3](../../reference/engine/classes/TextLabel.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
  </tr>
  <tr>
    <td>[TextLabel.TextStrokeTransparency](../../reference/engine/classes/TextLabel.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[TextLabel.TextTransparency](../../reference/engine/classes/TextLabel.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[TextLabel.TextTruncate](../../reference/engine/classes/TextLabel.md)</td>
    <td>[TextTruncate](../../reference/engine/enums/TextTruncate.md)</td>
  </tr>
  <tr>
    <td>[TextLabel.TextWrapped](../../reference/engine/classes/TextLabel.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[TextLabel.TextXAlignment](../../reference/engine/classes/TextLabel.md)</td>
    <td>[TextXAlignment](../../reference/engine/enums/TextXAlignment.md)</td>
  </tr>
  <tr>
    <td>[TextLabel.TextYAlignment](../../reference/engine/classes/TextLabel.md)</td>
    <td>[TextYAlignment](../../reference/engine/enums/TextYAlignment.md)</td>
  </tr>
</tbody>
</table>

### TextButton

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[TextButton.Font](../../reference/engine/classes/TextButton.md)</td>
    <td>[Font](../../reference/engine/enums/Font.md)</td>
  </tr>
  <tr>
    <td>[TextButton.FontFace](../../reference/engine/classes/TextButton.md)</td>
    <td>[Font](../../reference/engine/datatypes/Font.md)</td>
  </tr>
  <tr>
    <td>[TextButton.LineHeight](../../reference/engine/classes/TextButton.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[TextButton.MaxVisibleGraphemes](../../reference/engine/classes/TextButton.md)</td>
    <td>integer</td>
  </tr>
  <tr>
    <td>[TextButton.OpenTypeFeatures](../../reference/engine/classes/TextButton.md)</td>
    <td>string</td>
  </tr>
  <tr>
    <td>[TextButton.RichText](../../reference/engine/classes/TextButton.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[TextButton.Text](../../reference/engine/classes/TextButton.md)</td>
    <td>string</td>
  </tr>
  <tr>
    <td>[TextButton.TextColor3](../../reference/engine/classes/TextButton.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
  </tr>
  <tr>
    <td>[TextButton.TextDirection](../../reference/engine/classes/TextButton.md)</td>
    <td>[TextDirection](../../reference/engine/enums/TextDirection.md)</td>
  </tr>
  <tr>
    <td>[TextButton.TextScaled](../../reference/engine/classes/TextButton.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[TextButton.TextSize](../../reference/engine/classes/TextButton.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[TextButton.TextStrokeColor3](../../reference/engine/classes/TextButton.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
  </tr>
  <tr>
    <td>[TextButton.TextStrokeTransparency](../../reference/engine/classes/TextButton.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[TextButton.TextTransparency](../../reference/engine/classes/TextButton.md)</td>
    <td>float</td>
  </tr>
  <tr>
    <td>[TextButton.TextTruncate](../../reference/engine/classes/TextButton.md)</td>
    <td>[TextTruncate](../../reference/engine/enums/TextTruncate.md)</td>
  </tr>
  <tr>
    <td>[TextButton.TextWrapped](../../reference/engine/classes/TextButton.md)</td>
    <td>boolean</td>
  </tr>
  <tr>
    <td>[TextButton.TextXAlignment](../../reference/engine/classes/TextButton.md)</td>
    <td>[TextXAlignment](../../reference/engine/enums/TextXAlignment.md)</td>
  </tr>
  <tr>
    <td>[TextButton.TextYAlignment](../../reference/engine/classes/TextButton.md)</td>
    <td>[TextYAlignment](../../reference/engine/enums/TextYAlignment.md)</td>
  </tr>
</tbody>
</table>

### ImageLabel

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ImageLabel.Image](../../reference/engine/classes/ImageLabel.md)</td>
    <td>`ContentId`</td>
	</tr>
  <tr>
    <td>[ImageLabel.ImageColor3](../../reference/engine/classes/ImageLabel.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[ImageLabel.ImageContent](../../reference/engine/classes/ImageLabel.md)</td>
    <td>[Content](../../reference/engine/datatypes/Content.md)</td>
	</tr>
  <tr>
    <td>[ImageLabel.ImageRectOffset](../../reference/engine/classes/ImageLabel.md)</td>
    <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
	</tr>
  <tr>
    <td>[ImageLabel.ImageRectSize](../../reference/engine/classes/ImageLabel.md)</td>
    <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
	</tr>
  <tr>
    <td>[ImageLabel.ImageTransparency](../../reference/engine/classes/ImageLabel.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[ImageLabel.ResampleMode](../../reference/engine/classes/ImageLabel.md)</td>
    <td>[ResamplerMode](../../reference/engine/enums/ResamplerMode.md)</td>
	</tr>
  <tr>
    <td>[ImageLabel.ScaleType](../../reference/engine/classes/ImageLabel.md)</td>
    <td>[ScaleType](../../reference/engine/enums/ScaleType.md)</td>
	</tr>
  <tr>
    <td>[ImageLabel.SliceCenter](../../reference/engine/classes/ImageLabel.md)</td>
    <td>[Rect](../../reference/engine/datatypes/Rect.md)</td>
	</tr>
  <tr>
    <td>[ImageLabel.SliceScale](../../reference/engine/classes/ImageLabel.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[ImageLabel.TileSize](../../reference/engine/classes/ImageLabel.md)</td>
    <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
	</tr>
</tbody>
</table>

### ImageButton

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ImageButton.HoverImage](../../reference/engine/classes/ImageButton.md)</td>
    <td>`ContentId`</td>
	</tr>
  <tr>
    <td>[ImageButton.HoverImageContent](../../reference/engine/classes/ImageButton.md)</td>
    <td>[Content](../../reference/engine/datatypes/Content.md)</td>
	</tr>
  <tr>
    <td>[ImageButton.Image](../../reference/engine/classes/ImageButton.md)</td>
    <td>`ContentId`</td>
	</tr>
  <tr>
    <td>[ImageButton.ImageColor3](../../reference/engine/classes/ImageButton.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[ImageButton.ImageContent](../../reference/engine/classes/ImageButton.md)</td>
    <td>[Content](../../reference/engine/datatypes/Content.md)</td>
	</tr>
  <tr>
    <td>[ImageButton.ImageRectOffset](../../reference/engine/classes/ImageButton.md)</td>
    <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
	</tr>
  <tr>
    <td>[ImageButton.ImageRectSize](../../reference/engine/classes/ImageButton.md)</td>
    <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
	</tr>
  <tr>
    <td>[ImageButton.ImageTransparency](../../reference/engine/classes/ImageButton.md)</td>
    <td>float</td>
	</tr>
	<tr>
    <td>[ImageButton.PressedImage](../../reference/engine/classes/ImageButton.md)</td>
    <td>`ContentId`</td>
	</tr>
  <tr>
    <td>[ImageButton.PressedImageContent](../../reference/engine/classes/ImageButton.md)</td>
    <td>[Content](../../reference/engine/datatypes/Content.md)</td>
	</tr>
  <tr>
    <td>[ImageButton.ResampleMode](../../reference/engine/classes/ImageButton.md)</td>
    <td>[ResamplerMode](../../reference/engine/enums/ResamplerMode.md)</td>
	</tr>
  <tr>
    <td>[ImageButton.ScaleType](../../reference/engine/classes/ImageButton.md)</td>
    <td>[ScaleType](../../reference/engine/enums/ScaleType.md)</td>
	</tr>
  <tr>
    <td>[ImageButton.SliceCenter](../../reference/engine/classes/ImageButton.md)</td>
    <td>[Rect](../../reference/engine/datatypes/Rect.md)</td>
	</tr>
  <tr>
    <td>[ImageButton.SliceScale](../../reference/engine/classes/ImageButton.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[ImageButton.TileSize](../../reference/engine/classes/ImageButton.md)</td>
    <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
	</tr>
</tbody>
</table>

### InputActionLabel

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[InputActionLabel.FontFace](../../reference/engine/classes/InputActionLabel.md)</td>
    <td>[Font](../../reference/engine/datatypes/Font.md)</td>
	</tr>
  <tr>
    <td>[InputActionLabel.ImageColor3](../../reference/engine/classes/InputActionLabel.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[InputActionLabel.ImageTransparency](../../reference/engine/classes/InputActionLabel.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[InputActionLabel.TextColor3](../../reference/engine/classes/InputActionLabel.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[InputActionLabel.TextSize](../../reference/engine/classes/InputActionLabel.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[InputActionLabel.TextTransparency](../../reference/engine/classes/InputActionLabel.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[InputActionLabel.TextWrapped](../../reference/engine/classes/InputActionLabel.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[InputActionLabel.TextXAlignment](../../reference/engine/classes/InputActionLabel.md)</td>
    <td>[TextXAlignment](../../reference/engine/enums/TextXAlignment.md)</td>
	</tr>
  <tr>
    <td>[InputActionLabel.TextYAlignment](../../reference/engine/classes/InputActionLabel.md)</td>
    <td>[TextYAlignment](../../reference/engine/enums/TextYAlignment.md)</td>
	</tr>
</tbody>
</table>

### TextBox

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[TextBox.ClearTextOnFocus](../../reference/engine/classes/TextBox.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[TextBox.MultiLine](../../reference/engine/classes/TextBox.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[TextBox.PlaceholderColor3](../../reference/engine/classes/TextBox.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[TextBox.PlaceholderText](../../reference/engine/classes/TextBox.md)</td>
    <td>string</td>
	</tr>
  <tr>
    <td>[TextBox.ShowNativeInput](../../reference/engine/classes/TextBox.md)</td>
    <td>string</td>
	</tr>
  <tr>
    <td>[TextBox.TextEditable](../../reference/engine/classes/TextBox.md)</td>
    <td>boolean</td>
	</tr>
</tbody>
</table>

### ScrollingFrame

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ScrollingFrame.AutomaticCanvasSize](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[AutomaticSize](../../reference/engine/enums/AutomaticSize.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.BottomImage](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>`ContentId`</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.BottomImageContent](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[Content](../../reference/engine/datatypes/Content.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.CanvasSize](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.ElasticBehavior](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[ElasticBehavior](../../reference/engine/enums/ElasticBehavior.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.HorizontalScrollBarInset](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[ScrollBarInset](../../reference/engine/enums/ScrollBarInset.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.MidImage](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>`ContentId`</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.MidImageContent](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[Content](../../reference/engine/datatypes/Content.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.ScrollBarImageColor3](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.ScrollBarImageTransparency](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.ScrollBarThickness](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.ScrollingDirection](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[ScrollingDirection](../../reference/engine/enums/ScrollingDirection.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.ScrollingEnabled](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.TopImage](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>`ContentId`</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.TopImageContent](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[Content](../../reference/engine/datatypes/Content.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.VerticalScrollBarInset](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[ScrollBarInset](../../reference/engine/enums/ScrollBarInset.md)</td>
	</tr>
  <tr>
    <td>[ScrollingFrame.VerticalScrollBarPosition](../../reference/engine/classes/ScrollingFrame.md)</td>
    <td>[VerticalScrollBarPosition](../../reference/engine/enums/VerticalScrollBarPosition.md)</td>
	</tr>
</tbody>
</table>

### ViewportFrame

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ViewportFrame.Ambient](../../reference/engine/classes/ViewportFrame.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[ViewportFrame.ImageColor3](../../reference/engine/classes/ViewportFrame.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[ViewportFrame.ImageTransparency](../../reference/engine/classes/ViewportFrame.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[ViewportFrame.LightColor](../../reference/engine/classes/ViewportFrame.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[ViewportFrame.LightDirection](../../reference/engine/classes/ViewportFrame.md)</td>
    <td>[Vector3](../../reference/engine/datatypes/Vector3.md)</td>
	</tr>
</tbody>
</table>

### Path2D

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Path2D.Closed](../../reference/engine/classes/Path2D.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[Path2D.Color3](../../reference/engine/classes/Path2D.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[Path2D.Thickness](../../reference/engine/classes/Path2D.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[Path2D.Visible](../../reference/engine/classes/Path2D.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[Path2D.ZIndex](../../reference/engine/classes/Path2D.md)</td>
    <td>integer</td>
	</tr>
</tbody>
</table>

### CanvasGroup

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[CanvasGroup.GroupColor3](../../reference/engine/classes/CanvasGroup.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[CanvasGroup.GroupTransparency](../../reference/engine/classes/CanvasGroup.md)</td>
    <td>float</td>
	</tr>
</tbody>
</table>

## Appearance modifiers

### UICorner

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UICorner.CornerRadius](../../reference/engine/classes/UICorner.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UICorner.BottomLeftRadius](../../reference/engine/classes/UICorner.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UICorner.BottomRightRadius](../../reference/engine/classes/UICorner.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UICorner.TopLeftRadius](../../reference/engine/classes/UICorner.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UICorner.TopRightRadius](../../reference/engine/classes/UICorner.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
</tbody>
</table>

### UIGradient

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIGradient.Color](../../reference/engine/classes/UIGradient.md)</td>
    <td>[ColorSequence](../../reference/engine/datatypes/ColorSequence.md)</td>
	</tr>
  <tr>
    <td>[UIGradient.Enabled](../../reference/engine/classes/UIGradient.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[UIGradient.Offset](../../reference/engine/classes/UIGradient.md)</td>
    <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
	</tr>
  <tr>
    <td>[UIGradient.Rotation](../../reference/engine/classes/UIGradient.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[UIGradient.Transparency](../../reference/engine/classes/UIGradient.md)</td>
    <td>[NumberSequence](../../reference/engine/datatypes/NumberSequence.md)</td>
	</tr>
</tbody>
</table>

### UIPadding

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIPadding.PaddingBottom](../../reference/engine/classes/UIPadding.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UIPadding.PaddingLeft](../../reference/engine/classes/UIPadding.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UIPadding.PaddingRight](../../reference/engine/classes/UIPadding.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UIPadding.PaddingTop](../../reference/engine/classes/UIPadding.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
</tbody>
</table>

### UIShadow

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIShadow.BlurRadius](../../reference/engine/classes/UIShadow.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UIShadow.Color](../../reference/engine/classes/UIShadow.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[UIShadow.Offset](../../reference/engine/classes/UIShadow.md)</td>
    <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
	</tr>
  <tr>
    <td>[UIShadow.Spread](../../reference/engine/classes/UIShadow.md)</td>
    <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
	</tr>
  <tr>
    <td>[UIShadow.Transparency](../../reference/engine/classes/UIShadow.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[UIShadow.ZIndex](../../reference/engine/classes/UIShadow.md)</td>
    <td>integer</td>
	</tr>
</tbody>
</table>

### UIStroke

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIStroke.ApplyStrokeMode](../../reference/engine/classes/UIStroke.md)</td>
    <td>[ApplyStrokeMode](../../reference/engine/enums/ApplyStrokeMode.md)</td>
	</tr>
  <tr>
    <td>[UIStroke.Color](../../reference/engine/classes/UIStroke.md)</td>
    <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
	</tr>
  <tr>
    <td>[UIStroke.Enabled](../../reference/engine/classes/UIStroke.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[UIStroke.LineJoinMode](../../reference/engine/classes/UIStroke.md)</td>
    <td>[LineJoinMode](../../reference/engine/enums/LineJoinMode.md)</td>
	</tr>
  <tr>
    <td>[UIStroke.Thickness](../../reference/engine/classes/UIStroke.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[UIStroke.Transparency](../../reference/engine/classes/UIStroke.md)</td>
    <td>float</td>
	</tr>
</tbody>
</table>

## Layout structures

### UIListLayout

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIListLayout.HorizontalFlex](../../reference/engine/classes/UIListLayout.md)</td>
    <td>[UIFlexAlignment](../../reference/engine/enums/UIFlexAlignment.md)</td>
	</tr>
  <tr>
    <td>[UIListLayout.HorizontalPadding](../../reference/engine/classes/UIListLayout.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UIListLayout.ItemLineAlignment](../../reference/engine/classes/UIListLayout.md)</td>
    <td>[ItemLineAlignment](../../reference/engine/enums/ItemLineAlignment.md)</td>
	</tr>
  <tr>
    <td>[UIListLayout.Padding](../../reference/engine/classes/UIListLayout.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UIListLayout.VerticalFlex](../../reference/engine/classes/UIListLayout.md)</td>
    <td>[UIFlexAlignment](../../reference/engine/enums/UIFlexAlignment.md)</td>
	</tr>
  <tr>
    <td>[UIListLayout.VerticalPadding](../../reference/engine/classes/UIListLayout.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UIListLayout.Wraps](../../reference/engine/classes/UIListLayout.md)</td>
    <td>boolean</td>
	</tr>
</tbody>
</table>

### UIGridStyleLayout

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIGridStyleLayout.FillDirection](../../reference/engine/classes/UIGridStyleLayout.md)</td>
    <td>[FillDirection](../../reference/engine/enums/FillDirection.md)</td>
	</tr>
  <tr>
    <td>[UIGridStyleLayout.HorizontalAlignment](../../reference/engine/classes/UIGridStyleLayout.md)</td>
    <td>[HorizontalAlignment](../../reference/engine/enums/HorizontalAlignment.md)</td>
	</tr>
  <tr>
    <td>[UIGridStyleLayout.SortOrder](../../reference/engine/classes/UIGridStyleLayout.md)</td>
    <td>[SortOrder](../../reference/engine/enums/SortOrder.md)</td>
	</tr>
  <tr>
    <td>[UIGridStyleLayout.VerticalAlignment](../../reference/engine/classes/UIGridStyleLayout.md)</td>
    <td>[VerticalAlignment](../../reference/engine/enums/VerticalAlignment.md)</td>
	</tr>
</tbody>
</table>

### UIGridLayout

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIGridLayout.CellPadding](../../reference/engine/classes/UIGridLayout.md)</td>
    <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
	</tr>
  <tr>
    <td>[UIGridLayout.CellSize](../../reference/engine/classes/UIGridLayout.md)</td>
    <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
	</tr>
  <tr>
    <td>[UIGridLayout.FillDirectionMaxCells](../../reference/engine/classes/UIGridLayout.md)</td>
    <td>integer</td>
	</tr>
  <tr>
    <td>[UIGridLayout.StartCorner](../../reference/engine/classes/UIGridLayout.md)</td>
    <td>[StartCorner](../../reference/engine/enums/StartCorner.md)</td>
	</tr>
</tbody>
</table>

### UIPageLayout

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIPageLayout.Animated](../../reference/engine/classes/UIPageLayout.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[UIPageLayout.Circular](../../reference/engine/classes/UIPageLayout.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[UIPageLayout.EasingDirection](../../reference/engine/classes/UIPageLayout.md)</td>
    <td>[EasingDirection](../../reference/engine/enums/EasingDirection.md)</td>
	</tr>
  <tr>
    <td>[UIPageLayout.EasingStyle](../../reference/engine/classes/UIPageLayout.md)</td>
    <td>[EasingStyle](../../reference/engine/enums/EasingStyle.md)</td>
	</tr>
  <tr>
    <td>[UIPageLayout.GamepadInputEnabled](../../reference/engine/classes/UIPageLayout.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[UIPageLayout.Padding](../../reference/engine/classes/UIPageLayout.md)</td>
    <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
	</tr>
  <tr>
    <td>[UIPageLayout.ScrollWheelInputEnabled](../../reference/engine/classes/UIPageLayout.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[UIPageLayout.TouchInputEnabled](../../reference/engine/classes/UIPageLayout.md)</td>
    <td>boolean</td>
	</tr>
  <tr>
    <td>[UIPageLayout.TweenTime](../../reference/engine/classes/UIPageLayout.md)</td>
    <td>float</td>
	</tr>
</tbody>
</table>

## Size modifiers and constraints

### UIAspectRatioConstraint

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIAspectRatioConstraint.AspectRatio](../../reference/engine/classes/UIAspectRatioConstraint.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[UIAspectRatioConstraint.AspectType](../../reference/engine/classes/UIAspectRatioConstraint.md)</td>
    <td>[AspectType](../../reference/engine/enums/AspectType.md)</td>
	</tr>
  <tr>
    <td>[UIAspectRatioConstraint.DominantAxis](../../reference/engine/classes/UIAspectRatioConstraint.md)</td>
    <td>[DominantAxis](../../reference/engine/enums/DominantAxis.md)</td>
	</tr>
</tbody>
</table>

### UISizeConstraint

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UISizeConstraint.MaxSize](../../reference/engine/classes/UISizeConstraint.md)</td>
    <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
	</tr>
  <tr>
    <td>[UISizeConstraint.MinSize](../../reference/engine/classes/UISizeConstraint.md)</td>
    <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
	</tr>
</tbody>
</table>

### UITextSizeConstraint

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UITextSizeConstraint.MaxTextSize](../../reference/engine/classes/UITextSizeConstraint.md)</td>
    <td>integer</td>
	</tr>
  <tr>
    <td>[UITextSizeConstraint.MinTextSize](../../reference/engine/classes/UITextSizeConstraint.md)</td>
    <td>integer</td>
	</tr>
</tbody>
</table>

### UIScale

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIScale.Scale](../../reference/engine/classes/UIScale.md)</td>
    <td>float</td>
	</tr>
</tbody>
</table>

### UIFlexItem

<table size="small">
<thead>
  <tr>
    <th>Property</th>
    <th width="40%">Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[UIFlexItem.FlexMode](../../reference/engine/classes/UIFlexItem.md)</td>
    <td>[UIFlexMode](../../reference/engine/enums/UIFlexMode.md)</td>
	</tr>
  <tr>
    <td>[UIFlexItem.GrowRatio](../../reference/engine/classes/UIFlexItem.md)</td>
    <td>float</td>
	</tr>
  <tr>
    <td>[UIFlexItem.ItemLineAlignment](../../reference/engine/classes/UIFlexItem.md)</td>
    <td>[ItemLineAlignment](../../reference/engine/enums/ItemLineAlignment.md)</td>
	</tr>
  <tr>
    <td>[UIFlexItem.ShrinkRatio](../../reference/engine/classes/UIFlexItem.md)</td>
    <td>float</td>
	</tr>
</tbody>
</table>

### StyleQuery

[StyleQuery](../../reference/engine/classes/StyleQuery.md) lets you define conditional breakpoints (like container/media queries) that control when styles apply to the query's parent instance.

<table size="small">
<thead>
 <tr>
  <th>Property</th>
  <th width="40%">Type</th>
 </tr>
</thead>
<tbody>
 <tr>
  <td>[StyleQuery.AspectRatioRange](../../reference/engine/classes/StyleQuery.md)</td>
  <td>[NumberRange](../../reference/engine/datatypes/NumberRange.md)</td>
 </tr>
 <tr>
  <td>[StyleQuery.MaxSize](../../reference/engine/classes/StyleQuery.md)</td>
  <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
 </tr>
 <tr>
  <td>[StyleQuery.MinSize](../../reference/engine/classes/StyleQuery.md)</td>
  <td>[Vector2](../../reference/engine/datatypes/Vector2.md)</td>
 </tr>
 <tr>
  <td>[StyleQuery.PreferredInputType](../../reference/engine/classes/StyleQuery.md)</td>
  <td>[PreferredInput](../../reference/engine/enums/PreferredInput.md)</td>
 </tr>
 <tr>
  <td>[StyleQuery.ReduceMotionEnabled](../../reference/engine/classes/StyleQuery.md)</td>
  <td>boolean</td>
 </tr>
 <tr>
  <td>[StyleQuery.ViewportDisplaySize](../../reference/engine/classes/StyleQuery.md)</td>
  <td>[DisplaySize](../../reference/engine/enums/DisplaySize.md)</td>
 </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/ui.md) · [Reference home](../../../INDEX.md)
