---
title: "Godot 4.7 - Custom GUI controls"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/ui/custom_gui_controls.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: true
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

> **Upstream marks this article outdated.** Verify current behavior before using its advice.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/custom_gui_controls.rst) · [Unmodified local source](../../../Source%20Files/tutorials/ui/custom_gui_controls.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Custom GUI controls



## So many controls...


Yet there are never enough. Creating your own custom controls that act
just the way you want them to is an obsession of almost every GUI
programmer. Godot provides plenty of them, but they may not work exactly
the way you want. Before contacting the developers with a pull-request
to support diagonal scrollbars, at least it will be good to know how to
create these controls easily from script.


## Drawing


For drawing, it is recommended to check the [doc_custom_drawing_in_2d](../2d/custom_drawing_in_2d.md) tutorial.
The same applies. Some functions are worth mentioning due to their
usefulness when drawing, so they will be detailed next:


### Checking control size


Unlike 2D nodes, "size" is important with controls, as it helps to
organize them in proper layouts. For this, the
property is provided. Checking it during `_draw()` is vital to ensure
everything is kept in-bounds.


### Checking focus


Some controls (such as buttons or text editors) might provide input
focus for keyboard or joypad input. Examples of this are entering text
or pressing a button. This is controlled with the
property. When drawing, and if the control supports input focus, it is
always desired to show some sort of indicator (highlight, box, etc.) to
indicate that this is the currently focused control. To check for this
status, the [Control.has_focus()](../../classes/class_control.md) method
exists. Example


```gdscript
func _draw():
    if has_focus():
         draw_selected()
    else:
         draw_normal()
```


```csharp
public override void _Draw()
{
    if (HasFocus())
    {
        DrawSelected()
    }
    else
    {
        DrawNormal();
    }
}
```


## Sizing


As mentioned before, size is important to controls. This allows
them to lay out properly, when set into grids, containers, or anchored.
Controls, most of the time, provide a *minimum size* to help properly
lay them out. For example, if controls are placed vertically on top of
each other using a [VBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_vboxcontainer.html),
the minimum size will make sure your custom control is not squished by
the other controls in the container.

To provide this callback, just override
for example:


```gdscript
func _get_minimum_size():
    return Vector2(30, 30)
```


```csharp
public override Vector2 _GetMinimumSize()
{
    return new Vector2(20, 20);
}
```

Alternatively, set it using a function:


```gdscript
func _ready():
    set_custom_minimum_size(Vector2(30, 30))
```


```csharp
public override void _Ready()
{
    CustomMinimumSize = new Vector2(20, 20);
}
```


## Input


Controls provide a few helpers to make managing input events much easier
than regular nodes.


### Input events


There are a few tutorials about input before this one, but it's worth
mentioning that controls have a special input method that only works
when:

-  The mouse pointer is over the control.
-  The button was pressed over this control (control always
   captures input until button is released)
-  Control provides keyboard/joypad focus via

This function is
To use it, override it in your control. No processing needs to be set.


```gdscript
extends Control

func _gui_input(event):
   if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT and event.pressed:
       print("Left mouse button was pressed!")
```


```csharp
public override void _GuiInput(InputEvent @event)
{
    if (@event is InputEventMouseButton mbe && mbe.ButtonIndex == MouseButton.Left && mbe.Pressed)
    {
        GD.Print("Left mouse button was pressed!");
    }
}
```

For more information about events themselves, check the [doc_inputevent](../inputs/inputevent.md)
tutorial.


### Notifications


Controls also have many useful notifications for which no dedicated callback
exists, but which can be checked with the _notification callback:


```gdscript
func _notification(what):
    match what:
        NOTIFICATION_MOUSE_ENTER:
            pass # Mouse entered the area of this control.
        NOTIFICATION_MOUSE_EXIT:
            pass # Mouse exited the area of this control.
        NOTIFICATION_FOCUS_ENTER:
            pass # Control gained focus.
        NOTIFICATION_FOCUS_EXIT:
            pass # Control lost focus.
        NOTIFICATION_THEME_CHANGED:
            pass # Theme used to draw the control changed;
            # update and redraw is recommended if using a theme.
        NOTIFICATION_VISIBILITY_CHANGED:
            pass # Control became visible/invisible;
            # check new status with is_visible().
        NOTIFICATION_RESIZED:
            pass # Control changed size; check new size
            # with get_size().
        NOTIFICATION_MODAL_CLOSE:
            pass # For modal pop-ups, notification
            # that the pop-up was closed.
```


```csharp
public override void _Notification(int what)
{
    switch (what)
    {
        case NotificationMouseEnter:
            // Mouse entered the area of this control.
            break;

        case NotificationMouseExit:
            // Mouse exited the area of this control.
            break;

        case NotificationFocusEnter:
            // Control gained focus.
            break;

        case NotificationFocusExit:
            // Control lost focus.
            break;

        case NotificationThemeChanged:
            // Theme used to draw the control changed;
            // update and redraw is recommended if using a theme.
            break;

        case NotificationVisibilityChanged:
            // Control became visible/invisible;
            // check new status with is_visible().
            break;

        case NotificationResized:
            // Control changed size; check new size with get_size().
            break;

        case NotificationModalClose:
            // For modal pop-ups, notification that the pop-up was closed.
            break;
    }
}
```

Related: [UI hub](../../../Topic%20Hubs/UI.md) · [Library index](../../../INDEX.md) · [Custom drawing in 2D](../2d/custom_drawing_in_2d.md) · [Control](../../classes/class_control.md) · [Using InputEvent](../inputs/inputevent.md)
