---
title: "Godot 4.7 - Handling quit requests"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "inputs"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/inputs/handling_quit_requests.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/inputs/handling_quit_requests.rst) · [Unmodified local source](../../../Source%20Files/tutorials/inputs/handling_quit_requests.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Handling quit requests



## Quitting


Most platforms have the option to request the application to quit. On
desktops, this is usually done with the "x" icon on the window title bar.
On mobile devices, the app can quit at any time while it is suspended
to the background.


## Handling the notification


On desktop and web platforms, [Node](../../classes/class_node.md) receives a special
`NOTIFICATION_WM_CLOSE_REQUEST` notification when quitting is requested from
the window manager.

Handling the notification is done as follows (on any node):


```gdscript
func _notification(what):
    if what == NOTIFICATION_WM_CLOSE_REQUEST:
        get_tree().quit() # default behavior
```


```csharp
public override void _Notification(int what)
{
    if (what == NotificationWMCloseRequest)
    {
        GetTree().Quit(); // default behavior
    }
}
```

It is important to note that by default, Godot apps have the built-in
behavior to quit when quit is requested from the window manager. This
can be changed, so that the user can take care of the complete quitting
procedure:


```gdscript
get_tree().set_auto_accept_quit(false)
```


```csharp
GetTree().AutoAcceptQuit = false;
```


## On mobile devices


There is no direct equivalent to `NOTIFICATION_WM_CLOSE_REQUEST` on mobile
platforms. Due to the nature of mobile operating systems, the only place
that you can run code prior to quitting is when the app is being suspended to
the background. On both Android and iOS, the app can be killed while suspended
at any time by either the user or the OS. A way to plan ahead for this
possibility is to utilize `NOTIFICATION_APPLICATION_PAUSED` in order to
perform any needed actions as the app is being suspended.


**Note:** On iOS, you only have approximately 5 seconds to finish a task started by this signal. If you go over this allotment, iOS will kill the app instead of pausing it.


On Android, pressing the Back button will exit the application if
**Application > Config > Quit On Go Back** is checked in the Project Settings
(which is the default). This will fire `NOTIFICATION_WM_GO_BACK_REQUEST`.



## Sending your own quit notification


While forcing the application to close can be done by calling
the `NOTIFICATION_WM_CLOSE_REQUEST` to the nodes in the scene tree.
Quitting by calling [SceneTree.quit](../../classes/class_scenetree.md) will
not allow custom actions to complete (such as saving, confirming the quit,
or debugging), even if you try to delay the line that forces the quit.

Instead, if you want to notify the nodes in the scene tree about the upcoming
program termination, you should send the notification yourself:


```gdscript
get_tree().root.propagate_notification(NOTIFICATION_WM_CLOSE_REQUEST)
```


```csharp
GetTree().Root.PropagateNotification((int)NotificationWMCloseRequest);
```

Sending this notification will inform all nodes about the program termination,
but will not terminate the program itself *unlike in 3.X*. In order to achieve
the previous behavior, [SceneTree.quit](../../classes/class_scenetree.md) should
be called after the notification.

Related: [Inputs hub](../../../Topic%20Hubs/Inputs.md) · [Library index](../../../INDEX.md) · [Node](../../classes/class_node.md) · [SceneTree](../../classes/class_scenetree.md)
