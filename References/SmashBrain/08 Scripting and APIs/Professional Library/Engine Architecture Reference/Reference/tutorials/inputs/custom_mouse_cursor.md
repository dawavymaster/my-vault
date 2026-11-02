---
title: "Godot 4.7 - Customizing the mouse cursor"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "inputs"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/inputs/custom_mouse_cursor.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/inputs/custom_mouse_cursor.rst) · [Unmodified local source](../../../Source%20Files/tutorials/inputs/custom_mouse_cursor.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Customizing the mouse cursor


You might want to change the appearance of the mouse cursor in your game in
order to suit the overall design. There are two ways to customize the mouse
cursor:

1. Using project settings. This is simpler, but more limited.
2. Using a script. This is more customizable, but involves scripting.


**Note:** 


    You could display a "software" mouse cursor by hiding the mouse cursor and
    moving a Sprite2D to the cursor position in a `_process()` method, but
    this will add at least one frame of latency compared to a "hardware" mouse
    cursor. Therefore, it's recommended to use the approach described here
    whenever possible.

    If you have to use the "software" approach, consider adding an extrapolation step
    to better display the actual mouse input.


## Using project settings


Open the **Project Settings** and go to **Display > Mouse Cursor**. You will see the settings
and [Tooltip Position Offset](../../classes/class_projectsettings.md).


[Source image: cursor_project_settings.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/inputs/img/cursor_project_settings.webp)


**Custom Image** is the desired image that you would like to set as the mouse cursor.
**Custom Hotspot** is the point in the image that you would like to use as the cursor's detection point.


**Warning:** 


    The custom image **must** be 256×256 pixels at most. To avoid rendering
    issues, sizes of 128×128 or smaller are recommended.

    On the web platform, the maximum allowed cursor image size is 128×128.


## Using a script


Create a Node and attach the following script.


```gdscript
extends Node


# Load the custom images for the mouse cursor.
var arrow = load("res://arrow.png")
var beam = load("res://beam.png")


func _ready():
    # Changes only the arrow shape of the cursor.
    # This is similar to changing it in the project settings.
    Input.set_custom_mouse_cursor(arrow)

    # Changes a specific shape of the cursor (here, the I-beam shape).
    Input.set_custom_mouse_cursor(beam, Input.CURSOR_IBEAM)
```


```csharp
using Godot;

public partial class MyNode : Node
{
    public override void _Ready()
    {
        // Load the custom images for the mouse cursor.
        var arrow = ResourceLoader.Load("res://arrow.png");
        var beam = ResourceLoader.Load("res://beam.png");

        // Changes only the arrow shape of the cursor.
        // This is similar to changing it in the project settings.
        Input.SetCustomMouseCursor(arrow);

        // Changes a specific shape of the cursor (here, the I-beam shape).
        Input.SetCustomMouseCursor(beam, Input.CursorShape.Ibeam);
    }
}
```


**Seealso:** 


    Check [Input.set_custom_mouse_cursor()](../../classes/class_input.md)'s
    documentation for more information on usage and platform-specific caveats.


## Cursor list


There are multiple mouse cursors you can define, documented in the
depends on your use case.

Related: [Inputs hub](../../../Topic%20Hubs/Inputs.md) · [Library index](../../../INDEX.md) · [ProjectSettings](../../classes/class_projectsettings.md) · [Input](../../classes/class_input.md)
