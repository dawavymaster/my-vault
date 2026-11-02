---
title: "Godot 4.7 - TextureButton"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_texturebutton.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_texturebutton.rst) · [Unmodified local source](../../Source%20Files/classes/class_texturebutton.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TextureButton


**Inherits:** [BaseButton](class_basebutton.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Texture-based button. Supports Pressed, Hover, Disabled and Focused states.



## Description


**TextureButton** has the same functionality as [Button](class_button.md), except it uses sprites instead of Godot's [Theme](class_theme.md) resource. It is faster to create, but it doesn't support localization like more complex [Control](class_control.md)\ s.

See also [BaseButton](class_basebutton.md) which contains common properties and methods associated with this node.

**Note:** Setting a texture for the "normal" state (`texture_normal`) is recommended. If `texture_normal` is not set, the **TextureButton** will still receive input events and be clickable, but the user will not be able to see it unless they activate another one of its states with a texture assigned (e.g., hover over it to show `texture_hover`).



## Tutorials


- [3D Voxel Demo](https://godotengine.org/asset-library/asset/2755)



## Properties




```text
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                            | :ref:`flip_h<class_TextureButton_property_flip_h>`                           | ``false`` |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                            | :ref:`flip_v<class_TextureButton_property_flip_v>`                           | ``false`` |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                            | :ref:`ignore_texture_size<class_TextureButton_property_ignore_texture_size>` | ``false`` |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`StretchMode<enum_TextureButton_StretchMode>` | :ref:`stretch_mode<class_TextureButton_property_stretch_mode>`               | ``2``     |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`BitMap<class_BitMap>`                        | :ref:`texture_click_mask<class_TextureButton_property_texture_click_mask>`   |           |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`Texture2D<class_Texture2D>`                  | :ref:`texture_disabled<class_TextureButton_property_texture_disabled>`       |           |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`Texture2D<class_Texture2D>`                  | :ref:`texture_focused<class_TextureButton_property_texture_focused>`         |           |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`Texture2D<class_Texture2D>`                  | :ref:`texture_hover<class_TextureButton_property_texture_hover>`             |           |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`Texture2D<class_Texture2D>`                  | :ref:`texture_normal<class_TextureButton_property_texture_normal>`           |           |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`Texture2D<class_Texture2D>`                  | :ref:`texture_pressed<class_TextureButton_property_texture_pressed>`         |           |
+----------------------------------------------------+------------------------------------------------------------------------------+-----------+
```



----



## Enumerations




enum **StretchMode**: `🔗`




Scale to fit the node's bounding rectangle.




Tile inside the node's bounding rectangle.




The texture keeps its original size and stays in the bounding rectangle's top-left corner.




The texture keeps its original size and stays centered in the node's bounding rectangle.




Scale the texture to fit the node's bounding rectangle, but maintain the texture's aspect ratio.




Scale the texture to fit the node's bounding rectangle, center it, and maintain its aspect ratio.




Scale the texture so that the shorter side fits the bounding rectangle. The other side clips to the node's limits.


----



## Property Descriptions






- |void| **set_flip_h**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flipped_h**\ (\ )

If `true`, texture is flipped horizontally.


----





- |void| **set_flip_v**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flipped_v**\ (\ )

If `true`, texture is flipped vertically.


----





- |void| **set_ignore_texture_size**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_ignore_texture_size**\ (\ )

If `true`, the size of the texture won't be considered for minimum size calculation, so the **TextureButton** can be shrunk down past the texture size.


----





- |void| **set_stretch_mode**\ (\ value\: `StretchMode`\ )
- `StretchMode` **get_stretch_mode**\ (\ )

Controls the texture's behavior when you resize the node's bounding rectangle. See the `StretchMode` constants for available options.


----





- |void| **set_click_mask**\ (\ value\: [BitMap](class_bitmap.md)\ )
- [BitMap](class_bitmap.md) **get_click_mask**\ (\ )

Pure black and white [BitMap](class_bitmap.md) image to use for click detection. On the mask, white pixels represent the button's clickable area. Use it to create buttons with curved shapes.


----





- |void| **set_texture_disabled**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture_disabled**\ (\ )

Texture to display when the node is disabled. See [BaseButton.disabled](class_basebutton.md). If not assigned, the **TextureButton** displays `texture_normal` instead.


----





- |void| **set_texture_focused**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture_focused**\ (\ )

Texture to *overlay on the base texture* when the node has mouse or keyboard focus. Because `texture_focused` is displayed on top of the base texture, a partially transparent texture should be used to ensure the base texture remains visible. A texture that represents an outline or an underline works well for this purpose. To disable the focus visual effect, assign a fully transparent texture of any size. Note that disabling the focus visual effect will harm keyboard/controller navigation usability, so this is not recommended for accessibility reasons.


----





- |void| **set_texture_hover**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture_hover**\ (\ )

Texture to display when the mouse hovers over the node. If not assigned, the **TextureButton** displays `texture_normal` instead when hovered over.


----





- |void| **set_texture_normal**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture_normal**\ (\ )

Texture to display by default, when the node is **not** in the disabled, hover or pressed state. This texture is still displayed in the focused state, with `texture_focused` drawn on top.


----





- |void| **set_texture_pressed**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture_pressed**\ (\ )

Texture to display on mouse down over the node, if the node has keyboard focus and the player presses the Enter key or if the player presses the [BaseButton.shortcut](class_basebutton.md) key. If not assigned, the **TextureButton** displays `texture_hover` instead when pressed.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [BaseButton](class_basebutton.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Button](class_button.md) · [Theme](class_theme.md) · [bool](class_bool.md) · [BitMap](class_bitmap.md) · [Texture2D](class_texture2d.md)
