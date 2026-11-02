---
title: "Godot 4.7 - Performance"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_performance.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_performance.rst) · [Unmodified local source](../../Source%20Files/classes/class_performance.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Performance


**Inherits:** [Object](class_object.md)

Exposes performance-related data.



## Description


This class provides access to a number of different monitors related to performance, such as memory usage, draw calls, and FPS. These are the same as the values displayed in the **Monitor** tab in the editor's **Debugger** panel. By using the `get_monitor()` method of this class, you can access this data from your code.

You can add custom monitors using the `add_custom_monitor()` method. Custom monitors are available in **Monitor** tab in the editor's **Debugger** panel together with built-in monitors.

**Note:** Some of the built-in monitors are only available in debug mode and will always return `0` when used in a project exported in release mode.

**Note:** Some of the built-in monitors are not updated in real-time for performance reasons, so there may be a delay of up to 1 second between changes.

**Note:** Custom monitors do not support negative values. Negative values are clamped to 0.



## Methods




```text
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_custom_monitor<class_Performance_method_add_custom_monitor>`\ (\ id\: :ref:`StringName<class_StringName>`, callable\: :ref:`Callable<class_Callable>`, arguments\: :ref:`Array<class_Array>` = [], type\: :ref:`MonitorType<enum_Performance_MonitorType>` = 0\ ) |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                                    | :ref:`get_custom_monitor<class_Performance_method_get_custom_monitor>`\ (\ id\: :ref:`StringName<class_StringName>`\ )                                                                                                                                                      |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`StringName<class_StringName>`\] | :ref:`get_custom_monitor_names<class_Performance_method_get_custom_monitor_names>`\ (\ )                                                                                                                                                                                    |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`                  | :ref:`get_custom_monitor_types<class_Performance_method_get_custom_monitor_types>`\ (\ )                                                                                                                                                                                    |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                        | :ref:`get_monitor<class_Performance_method_get_monitor>`\ (\ monitor\: :ref:`Monitor<enum_Performance_Monitor>`\ ) |const|                                                                                                                                                  |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                            | :ref:`get_monitor_modification_time<class_Performance_method_get_monitor_modification_time>`\ (\ )                                                                                                                                                                          |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_custom_monitor<class_Performance_method_has_custom_monitor>`\ (\ id\: :ref:`StringName<class_StringName>`\ )                                                                                                                                                      |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`remove_custom_monitor<class_Performance_method_remove_custom_monitor>`\ (\ id\: :ref:`StringName<class_StringName>`\ )                                                                                                                                                |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Monitor**: `🔗`




The number of frames rendered in the last second. This metric is only updated once per second, even if queried more often. *Higher is better.*




Time it took to complete one frame, in seconds. *Lower is better.*




Time it took to complete one physics frame, in seconds. *Lower is better.*




Time it took to complete one navigation step, in seconds. This includes navigation map updates as well as agent avoidance calculations. *Lower is better.*




Static memory currently used, in bytes. Not available in release builds. *Lower is better.*




Available static memory. Not available in release builds. *Lower is better.*




Largest amount of memory the message queue buffer has used, in bytes. The message queue is used for deferred functions calls and notifications. *Lower is better.*




Number of objects currently instantiated (including nodes). *Lower is better.*




Number of resources currently used. *Lower is better.*




Number of nodes currently instantiated in the scene tree. This also includes the root node. *Lower is better.*




Number of orphan nodes, i.e. nodes which are not parented to a node of the scene tree. *Lower is better.*\ 

**Note:** This is only available in debug mode and will always return `0` when used in a project exported in release mode.




The total number of objects in the last rendered frame. This metric doesn't include culled objects (either via hiding nodes, frustum culling or occlusion culling). *Lower is better.*




The total number of vertices or indices rendered in the last rendered frame. This metric doesn't include primitives from culled objects (either via hiding nodes, frustum culling or occlusion culling). Due to the depth prepass and shadow passes, the number of primitives is always higher than the actual number of vertices in the scene (typically double or triple the original vertex count). *Lower is better.*




The total number of draw calls performed in the last rendered frame. This metric doesn't include culled objects (either via hiding nodes, frustum culling or occlusion culling), since they do not result in draw calls. *Lower is better.*




The amount of video memory used (texture and vertex memory combined, in bytes). Since this metric also includes miscellaneous allocations, this value is always greater than the sum of `RENDER_TEXTURE_MEM_USED` and `RENDER_BUFFER_MEM_USED`. *Lower is better.*




The amount of texture memory used (in bytes). *Lower is better.*




The amount of render buffer memory used (in bytes). *Lower is better.*




Number of active [RigidBody2D](class_rigidbody2d.md) nodes in the game. *Lower is better.*




Number of collision pairs in the 2D physics engine. *Lower is better.*




Number of islands in the 2D physics engine. *Lower is better.*




Number of active [RigidBody3D](class_rigidbody3d.md) and [VehicleBody3D](class_vehiclebody3d.md) nodes in the game. *Lower is better.*




Number of collision pairs in the 3D physics engine. *Lower is better.*




Number of islands in the 3D physics engine. *Lower is better.*




Output latency of the [AudioServer](class_audioserver.md). Equivalent to calling [AudioServer.get_output_latency()](class_audioserver.md), it is not recommended to call this every frame.




Number of active navigation maps in [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md). This also includes the empty default navigation maps created by [World2D](https://docs.godotengine.org/en/4.7/classes/class_world2d.html) and [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html) instances.




Number of active navigation regions in [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md).




Number of active navigation agents processing avoidance in [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md).




Number of active navigation links in [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md).




Number of navigation mesh polygons in [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md).




Number of navigation mesh polygon edges in [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md).




Number of navigation mesh polygon edges that were merged due to edge key overlap in [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md).




Number of polygon edges that are considered connected by edge proximity [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md).




Number of navigation mesh polygon edges that could not be merged in [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md). The edges still may be connected by edge proximity or with links.




Number of active navigation obstacles in the [NavigationServer2D](class_navigationserver2d.md) and [NavigationServer3D](class_navigationserver3d.md).




Number of pipeline compilations that were triggered by the 2D canvas renderer.




Number of pipeline compilations that were triggered by loading meshes. These compilations will show up as longer loading times the first time a user runs the game and the pipeline is required.




Number of pipeline compilations that were triggered by building the surface cache before rendering the scene. These compilations will show up as a stutter when loading a scene the first time a user runs the game and the pipeline is required.




Number of pipeline compilations that were triggered while drawing the scene. These compilations will show up as stutters during gameplay the first time a user runs the game and the pipeline is required.




Number of pipeline compilations that were triggered to optimize the current scene. These compilations are done in the background and should not cause any stutters whatsoever.




Number of active navigation maps in the [NavigationServer2D](class_navigationserver2d.md). This also includes the empty default navigation maps created by [World2D](https://docs.godotengine.org/en/4.7/classes/class_world2d.html) instances.




Number of active navigation regions in the [NavigationServer2D](class_navigationserver2d.md).




Number of active navigation agents processing avoidance in the [NavigationServer2D](class_navigationserver2d.md).




Number of active navigation links in the [NavigationServer2D](class_navigationserver2d.md).




Number of navigation mesh polygons in the [NavigationServer2D](class_navigationserver2d.md).




Number of navigation mesh polygon edges in the [NavigationServer2D](class_navigationserver2d.md).




Number of navigation mesh polygon edges that were merged due to edge key overlap in the [NavigationServer2D](class_navigationserver2d.md).




Number of polygon edges that are considered connected by edge proximity [NavigationServer2D](class_navigationserver2d.md).




Number of navigation mesh polygon edges that could not be merged in the [NavigationServer2D](class_navigationserver2d.md). The edges still may be connected by edge proximity or with links.




Number of active navigation obstacles in the [NavigationServer2D](class_navigationserver2d.md).




Number of active navigation maps in the [NavigationServer3D](class_navigationserver3d.md). This also includes the empty default navigation maps created by [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html) instances.




Number of active navigation regions in the [NavigationServer3D](class_navigationserver3d.md).




Number of active navigation agents processing avoidance in the [NavigationServer3D](class_navigationserver3d.md).




Number of active navigation links in the [NavigationServer3D](class_navigationserver3d.md).




Number of navigation mesh polygons in the [NavigationServer3D](class_navigationserver3d.md).




Number of navigation mesh polygon edges in the [NavigationServer3D](class_navigationserver3d.md).




Number of navigation mesh polygon edges that were merged due to edge key overlap in the [NavigationServer3D](class_navigationserver3d.md).




Number of polygon edges that are considered connected by edge proximity [NavigationServer3D](class_navigationserver3d.md).




Number of navigation mesh polygon edges that could not be merged in the [NavigationServer3D](class_navigationserver3d.md). The edges still may be connected by edge proximity or with links.




Number of active navigation obstacles in the [NavigationServer3D](class_navigationserver3d.md).




Represents the size of the `Monitor` enum.


----



enum **MonitorType**: `🔗`




Monitor output is formatted as an integer value.




Monitor output is formatted as computer memory. Submitted values should represent a number of bytes.




Monitor output is formatted as time in milliseconds. Submitted values should represent a time in seconds (not milliseconds).




Monitor output is formatted as a percentage. Submitted values should represent a fractional value rather than the percentage directly, e.g. `0.5` for `50.00%`.


----



## Method Descriptions




|void| **add_custom_monitor**\ (\ id\: [StringName](class_stringname.md), callable\: [Callable](class_callable.md), arguments\: [Array](class_array.md) = [], type\: `MonitorType` = 0\ ) `🔗`

Adds a custom monitor with the name `id`. You can specify the category of the monitor using slash delimiters in `id` (for example: `"Game/NumberOfNPCs"`). If there is more than one slash delimiter, then the default category is used. The default category is `"Custom"`. Prints an error if given `id` is already present.




```gdscript
func _ready():
    var monitor_value = Callable(self, "get_monitor_value")

    # Adds monitor with name "MyName" to category "MyCategory".
    Performance.add_custom_monitor("MyCategory/MyMonitor", monitor_value)

    # Adds monitor with name "MyName" to category "Custom".
    # Note: "MyCategory/MyMonitor" and "MyMonitor" have same name but different IDs, so the code is valid.
    Performance.add_custom_monitor("MyMonitor", monitor_value)

    # Adds monitor with name "MyName" to category "Custom".
    # Note: "MyMonitor" and "Custom/MyMonitor" have same name and same category but different IDs, so the code is valid.
    Performance.add_custom_monitor("Custom/MyMonitor", monitor_value)

    # Adds monitor with name "MyCategoryOne/MyCategoryTwo/MyMonitor" to category "Custom".
    Performance.add_custom_monitor("MyCategoryOne/MyCategoryTwo/MyMonitor", monitor_value)

func get_monitor_value():
    return randi() % 25
```


```csharp
public override void _Ready()
{
    var monitorValue = new Callable(this, MethodName.GetMonitorValue);

    // Adds monitor with name "MyName" to category "MyCategory".
    Performance.AddCustomMonitor("MyCategory/MyMonitor", monitorValue);
    // Adds monitor with name "MyName" to category "Custom".
    // Note: "MyCategory/MyMonitor" and "MyMonitor" have same name but different ids so the code is valid.
    Performance.AddCustomMonitor("MyMonitor", monitorValue);

    // Adds monitor with name "MyName" to category "Custom".
    // Note: "MyMonitor" and "Custom/MyMonitor" have same name and same category but different ids so the code is valid.
    Performance.AddCustomMonitor("Custom/MyMonitor", monitorValue);

    // Adds monitor with name "MyCategoryOne/MyCategoryTwo/MyMonitor" to category "Custom".
    Performance.AddCustomMonitor("MyCategoryOne/MyCategoryTwo/MyMonitor", monitorValue);
}

public int GetMonitorValue()
{
    return GD.Randi() % 25;
}
```

The debugger calls the callable to get the value of custom monitor. The callable must return a zero or positive integer or floating-point number.

Callables are called with arguments supplied in argument array.


----




Returns the value of custom monitor with given `id`. The callable is called to get the value of custom monitor. See also `has_custom_monitor()`. Prints an error if the given `id` is absent.


----




Returns the names of active custom monitors in an [Array](class_array.md).


----




Returns the `MonitorType` values of active custom monitors in an [Array](class_array.md).


----




Returns the value of one of the available built-in monitors. You should provide one of the `Monitor` constants as the argument, like this:




```gdscript
print(Performance.get_monitor(Performance.TIME_FPS)) # Prints the FPS to the console.
```


```csharp
GD.Print(Performance.GetMonitor(Performance.Monitor.TimeFps)); // Prints the FPS to the console.
```

See `get_custom_monitor()` to query custom performance monitors' values.


----




Returns the last tick in which custom monitor was added/removed (in microseconds since the engine started). This is set to [Time.get_ticks_usec()](class_time.md) when the monitor is updated.


----




Returns `true` if custom monitor with the given `id` is present, `false` otherwise.


----



|void| **remove_custom_monitor**\ (\ id\: [StringName](class_stringname.md)\ ) `🔗`

Removes the custom monitor with given `id`. Prints an error if the given `id` is already absent.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [StringName](class_stringname.md) · [Callable](class_callable.md) · [Array](class_array.md) · [Variant](class_variant.md) · [PackedInt32Array](class_packedint32array.md) · [float](class_float.md) · [int](class_int.md) · [bool](class_bool.md) · [RigidBody2D](class_rigidbody2d.md) · [RigidBody3D](class_rigidbody3d.md) · [VehicleBody3D](class_vehiclebody3d.md) · [AudioServer](class_audioserver.md) · [NavigationServer2D](class_navigationserver2d.md) · [NavigationServer3D](class_navigationserver3d.md) · [Time](class_time.md)
