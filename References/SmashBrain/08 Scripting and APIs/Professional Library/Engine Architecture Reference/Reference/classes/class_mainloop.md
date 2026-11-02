---
title: "Godot 4.7 - MainLoop"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_mainloop.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_mainloop.rst) · [Unmodified local source](../../Source%20Files/classes/class_mainloop.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MainLoop


**Inherits:** [Object](class_object.md)

**Inherited By:** [SceneTree](class_scenetree.md)

Abstract base class for the game's main loop.



## Description


**MainLoop** is the abstract base class for a Godot project's game loop. It is inherited by [SceneTree](class_scenetree.md), which is the default game loop implementation used in Godot projects, though it is also possible to write and use one's own **MainLoop** subclass instead of the scene tree.

Upon the application start, a **MainLoop** implementation must be provided to the OS; otherwise, the application will exit. This happens automatically (and a [SceneTree](class_scenetree.md) is created) unless a **MainLoop** [Script](class_script.md) is provided from the command line (with e.g. `godot -s my_loop.gd`) or the [ProjectSettings.application/run/main_loop_type](class_projectsettings.md) project setting is overwritten.

Here is an example script implementing a simple **MainLoop**:




```gdscript
class_name CustomMainLoop
extends MainLoop

var time_elapsed = 0

func _initialize():
    print("Initialized:")
    print("  Starting time: %s" % str(time_elapsed))

func _process(delta):
    time_elapsed += delta
    # Return true to end the main loop.
    return Input.get_mouse_button_mask() != 0 || Input.is_key_pressed(KEY_ESCAPE)

func _finalize():
    print("Finalized:")
    print("  End time: %s" % str(time_elapsed))
```


```csharp
using Godot;

[GlobalClass]
public partial class CustomMainLoop : MainLoop
{
    private double _timeElapsed = 0;

    public override void _Initialize()
    {
        GD.Print("Initialized:");
        GD.Print($"  Starting Time: {_timeElapsed}");
    }

    public override bool _Process(double delta)
    {
        _timeElapsed += delta;
        // Return true to end the main loop.
        return Input.GetMouseButtonMask() != 0 || Input.IsKeyPressed(Key.Escape);
    }

    private void _Finalize()
    {
        GD.Print("Finalized:");
        GD.Print($"  End Time: {_timeElapsed}");
    }
}
```



## Methods




```text
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`_finalize<class_MainLoop_private_method__finalize>`\ (\ ) |virtual|                                                  |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`_initialize<class_MainLoop_private_method__initialize>`\ (\ ) |virtual|                                              |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`_physics_process<class_MainLoop_private_method__physics_process>`\ (\ delta\: :ref:`float<class_float>`\ ) |virtual| |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`_process<class_MainLoop_private_method__process>`\ (\ delta\: :ref:`float<class_float>`\ ) |virtual|                 |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**on_request_permissions_result**\ (\ permission\: [String](class_string.md), granted\: [bool](class_bool.md)\ ) `🔗`

Emitted when a user responds to a permission request.


----



## Constants




**NOTIFICATION_OS_MEMORY_WARNING** = `2009` `🔗`

Notification received from the OS when the application is exceeding its allocated memory.

Specific to the iOS platform.



**NOTIFICATION_TRANSLATION_CHANGED** = `2010` `🔗`

Notification received when translations may have changed. Can be triggered by the user changing the locale. Can be used to respond to language changes, for example to change the UI strings on the fly. Useful when working with the built-in translation support, like [Object.tr()](class_object.md).



**NOTIFICATION_WM_ABOUT** = `2011` `🔗`

Notification received from the OS when a request for "About" information is sent.

Specific to the macOS platform.



**NOTIFICATION_CRASH** = `2012` `🔗`

Notification received from Godot's crash handler when the engine is about to crash.

Implemented on desktop platforms if the crash handler is enabled.



**NOTIFICATION_OS_IME_UPDATE** = `2013` `🔗`

Notification received from the OS when an update of the Input Method Engine occurs (e.g. change of IME cursor position or composition string).

Implemented on desktop and web platforms.



**NOTIFICATION_APPLICATION_RESUMED** = `2014` `🔗`

Notification received from the OS when the application is resumed.

Specific to the Android and iOS platforms.



**NOTIFICATION_APPLICATION_PAUSED** = `2015` `🔗`

Notification received from the OS when the application is paused.

Specific to the Android and iOS platforms.

**Note:** On iOS, you only have approximately 5 seconds to finish a task started by this signal. If you go over this allotment, iOS will kill the app instead of pausing it.



**NOTIFICATION_APPLICATION_FOCUS_IN** = `2016` `🔗`

Notification received from the OS when the application is focused, i.e. when changing the focus from the OS desktop or a thirdparty application to any open window of the Godot instance.

Implemented on desktop and mobile platforms.



**NOTIFICATION_APPLICATION_FOCUS_OUT** = `2017` `🔗`

Notification received from the OS when the application is defocused, i.e. when changing the focus from any open window of the Godot instance to the OS desktop or a thirdparty application.

Implemented on desktop and mobile platforms.



**NOTIFICATION_TEXT_SERVER_CHANGED** = `2018` `🔗`

Notification received when text server is changed.



**NOTIFICATION_APPLICATION_PIP_MODE_ENTERED** = `2019` `🔗`

Notification received when the application enters picture-in-picture mode.



**NOTIFICATION_APPLICATION_PIP_MODE_EXITED** = `2020` `🔗`

Notification received when the application exits picture-in-picture mode.


----



## Method Descriptions




|void| **_finalize**\ (\ ) |virtual| `🔗`

Called before the program exits.


----



|void| **_initialize**\ (\ ) |virtual| `🔗`

Called once during initialization.


----




Called each physics tick. `delta` is the logical time between physics ticks in seconds and is equal to [Engine.time_scale](class_engine.md) / [Engine.physics_ticks_per_second](class_engine.md). Equivalent to [Node._physics_process()](class_node.md).

If implemented, the method must return a boolean value. `true` ends the main loop, while `false` lets it proceed to the next step.

**Note:** `_physics_process()` may be called up to [Engine.max_physics_steps_per_frame](class_engine.md) times per (idle) frame. This step limit may be reached when the engine is suffering performance issues.

**Note:** Accumulated `delta` may diverge from real world seconds.


----




Called on each idle frame, prior to rendering, and after physics ticks have been processed. `delta` is the time between frames in seconds. Equivalent to [Node._process()](class_node.md).

If implemented, the method must return a boolean value. `true` ends the main loop, while `false` lets it proceed to the next frame.

**Note:** When the engine is struggling and the frame rate is lowered, `delta` will increase. When `delta` is increased, it's capped at a maximum of [Engine.time_scale](class_engine.md) \* [Engine.max_physics_steps_per_frame](class_engine.md) / [Engine.physics_ticks_per_second](class_engine.md). As a result, accumulated `delta` may not represent real world time.

**Note:** When `--fixed-fps` is enabled or the engine is running in Movie Maker mode (see [MovieWriter](class_moviewriter.md)), process `delta` will always be the same for every frame, regardless of how much time the frame took to render.

**Note:** Frame delta may be post-processed by [OS.delta_smoothing](class_os.md) if this is enabled for the project.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [SceneTree](class_scenetree.md) · [Script](class_script.md) · [ProjectSettings](class_projectsettings.md) · [bool](class_bool.md) · [float](class_float.md) · [String](class_string.md) · [Engine](class_engine.md) · [Node](class_node.md) · [MovieWriter](class_moviewriter.md) · [Description](class_os.md)
