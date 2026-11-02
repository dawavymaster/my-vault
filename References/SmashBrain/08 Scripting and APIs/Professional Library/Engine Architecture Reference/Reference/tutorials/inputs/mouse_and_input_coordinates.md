---
title: "Godot 4.7 - Mouse and input coordinates"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "inputs"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/inputs/mouse_and_input_coordinates.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/inputs/mouse_and_input_coordinates.rst) · [Unmodified local source](../../../Source%20Files/tutorials/inputs/mouse_and_input_coordinates.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Mouse and input coordinates



## About


The reason for this small tutorial is to clear up many common mistakes
about input coordinates, obtaining mouse position and screen resolution,
etc.


## Hardware display coordinates


Using hardware coordinates makes sense in the case of writing complex
UIs meant to run on PC, such as editors, MMOs, tools, etc. However, it does
not make as much sense outside of that scope.


## Viewport display coordinates


Godot uses viewports to display content, and viewports can be scaled by
several options (see [doc_multiple_resolutions](../rendering/multiple_resolutions.md) tutorial). Use, then, the
functions in nodes to obtain the mouse coordinates and viewport size,
for example:


```gdscript
func _input(event):
    # Mouse in viewport coordinates.
    if event is InputEventMouseButton:
        print("Mouse Click/Unclick at: ", event.position)
    elif event is InputEventMouseMotion:
        print("Mouse Motion at: ", event.position)

    # Print the size of the viewport.
    print("Viewport Resolution is: ", get_viewport().get_visible_rect().size)
```


```csharp
public override void _Input(InputEvent @event)
{
    // Mouse in viewport coordinates.
    if (@event is InputEventMouseButton eventMouseButton)
    {
        GD.Print("Mouse Click/Unclick at: ", eventMouseButton.Position);
    }
    else if (@event is InputEventMouseMotion eventMouseMotion)
    {
        GD.Print("Mouse Motion at: ", eventMouseMotion.Position);
    }

    // Print the size of the viewport.
    GD.Print("Viewport Resolution is: ", GetViewport().GetVisibleRect().Size);
}
```

Alternatively, it's possible to ask the viewport for the mouse position:


```gdscript
get_viewport().get_mouse_position()
```


```csharp
GetViewport().GetMousePosition();
```


**Note:** 


    When the mouse mode is set to `Input.MOUSE_MODE_CAPTURED`, the `event.position`
    value from `InputEventMouseMotion` is the center of the screen.
    Use `event.relative` instead of `event.position` and `event.velocity`
    to process mouse movement and position changes.

    When implementing features such as mouselook, it's recommended to use
    `event.screen_relative` and `event.screen_velocity` instead of `event.relative`
    and `event.velocity` so that mouse movement behaves the same across

Related: [Inputs hub](../../../Topic%20Hubs/Inputs.md) · [Library index](../../../INDEX.md) · [Multiple resolutions](../rendering/multiple_resolutions.md)
