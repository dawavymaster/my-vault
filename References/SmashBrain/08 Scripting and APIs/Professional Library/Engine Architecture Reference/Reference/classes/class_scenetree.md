---
title: "Godot 4.7 - SceneTree"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_scenetree.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_scenetree.rst) · [Unmodified local source](../../Source%20Files/classes/class_scenetree.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SceneTree


**Inherits:** [MainLoop](class_mainloop.md) **<** [Object](class_object.md)

Manages the game loop via a hierarchy of nodes.



## Description


As one of the most important classes, the **SceneTree** manages the hierarchy of nodes in a scene, as well as scenes themselves. Nodes can be added, fetched and removed. The whole scene tree (and thus the current scene) can be paused. Scenes can be loaded, switched and reloaded.

You can also use the **SceneTree** to organize your nodes into **groups**: every node can be added to as many groups as you want to create, e.g. an "enemy" group. You can then iterate these groups or even call methods and set properties on all the nodes belonging to any given group.

**SceneTree** is the default [MainLoop](class_mainloop.md) implementation used by the engine, and is thus in charge of the game loop.



## Tutorials


- [SceneTree](../tutorials/scripting/scene_tree.md)

- [Multiple resolutions](../tutorials/rendering/multiple_resolutions.md)



## Properties




```text
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`auto_accept_quit<class_SceneTree_property_auto_accept_quit>`           | ``true``  |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`Node<class_Node>`     | :ref:`current_scene<class_SceneTree_property_current_scene>`                 |           |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`debug_collisions_hint<class_SceneTree_property_debug_collisions_hint>` | ``false`` |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`debug_navigation_hint<class_SceneTree_property_debug_navigation_hint>` | ``false`` |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`debug_paths_hint<class_SceneTree_property_debug_paths_hint>`           | ``false`` |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`Node<class_Node>`     | :ref:`edited_scene_root<class_SceneTree_property_edited_scene_root>`         |           |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`multiplayer_poll<class_SceneTree_property_multiplayer_poll>`           | ``true``  |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`paused<class_SceneTree_property_paused>`                               | ``false`` |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`physics_interpolation<class_SceneTree_property_physics_interpolation>` | ``false`` |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`quit_on_go_back<class_SceneTree_property_quit_on_go_back>`             | ``true``  |
+-----------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`Window<class_Window>` | :ref:`root<class_SceneTree_property_root>`                                   |           |
+-----------------------------+------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`call_group<class_SceneTree_method_call_group>`\ (\ group\: :ref:`StringName<class_StringName>`, method\: :ref:`StringName<class_StringName>`, ...\ ) |vararg|                                                                                              |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`call_group_flags<class_SceneTree_method_call_group_flags>`\ (\ flags\: :ref:`int<class_int>`, group\: :ref:`StringName<class_StringName>`, method\: :ref:`StringName<class_StringName>`, ...\ ) |vararg|                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                  | :ref:`change_scene_to_file<class_SceneTree_method_change_scene_to_file>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                               |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                  | :ref:`change_scene_to_node<class_SceneTree_method_change_scene_to_node>`\ (\ node\: :ref:`Node<class_Node>`\ )                                                                                                                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                  | :ref:`change_scene_to_packed<class_SceneTree_method_change_scene_to_packed>`\ (\ packed_scene\: :ref:`PackedScene<class_PackedScene>`\ )                                                                                                                         |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`SceneTreeTimer<class_SceneTreeTimer>`            | :ref:`create_timer<class_SceneTree_method_create_timer>`\ (\ time_sec\: :ref:`float<class_float>`, process_always\: :ref:`bool<class_bool>` = true, process_in_physics\: :ref:`bool<class_bool>` = false, ignore_time_scale\: :ref:`bool<class_bool>` = false\ ) |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Tween<class_Tween>`                              | :ref:`create_tween<class_SceneTree_method_create_tween>`\ (\ )                                                                                                                                                                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Node<class_Node>`                                | :ref:`get_first_node_in_group<class_SceneTree_method_get_first_node_in_group>`\ (\ group\: :ref:`StringName<class_StringName>`\ )                                                                                                                                |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`get_frame<class_SceneTree_method_get_frame>`\ (\ ) |const|                                                                                                                                                                                                 |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`MultiplayerAPI<class_MultiplayerAPI>`            | :ref:`get_multiplayer<class_SceneTree_method_get_multiplayer>`\ (\ for_path\: :ref:`NodePath<class_NodePath>` = NodePath("")\ ) |const|                                                                                                                          |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`get_node_count<class_SceneTree_method_get_node_count>`\ (\ ) |const|                                                                                                                                                                                       |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                  | :ref:`get_node_count_in_group<class_SceneTree_method_get_node_count_in_group>`\ (\ group\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                        |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Node<class_Node>`\]   | :ref:`get_nodes_in_group<class_SceneTree_method_get_nodes_in_group>`\ (\ group\: :ref:`StringName<class_StringName>`\ )                                                                                                                                          |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Tween<class_Tween>`\] | :ref:`get_processed_tweens<class_SceneTree_method_get_processed_tweens>`\ (\ )                                                                                                                                                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`has_group<class_SceneTree_method_has_group>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                     |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`is_accessibility_enabled<class_SceneTree_method_is_accessibility_enabled>`\ (\ ) |const|                                                                                                                                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                | :ref:`is_accessibility_supported<class_SceneTree_method_is_accessibility_supported>`\ (\ ) |const|                                                                                                                                                               |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`notify_group<class_SceneTree_method_notify_group>`\ (\ group\: :ref:`StringName<class_StringName>`, notification\: :ref:`int<class_int>`\ )                                                                                                                |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`notify_group_flags<class_SceneTree_method_notify_group_flags>`\ (\ call_flags\: :ref:`int<class_int>`, group\: :ref:`StringName<class_StringName>`, notification\: :ref:`int<class_int>`\ )                                                                |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`queue_delete<class_SceneTree_method_queue_delete>`\ (\ obj\: :ref:`Object<class_Object>`\ )                                                                                                                                                                |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`quit<class_SceneTree_method_quit>`\ (\ exit_code\: :ref:`int<class_int>` = 0\ )                                                                                                                                                                            |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                  | :ref:`reload_current_scene<class_SceneTree_method_reload_current_scene>`\ (\ )                                                                                                                                                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`set_group<class_SceneTree_method_set_group>`\ (\ group\: :ref:`StringName<class_StringName>`, property\: :ref:`String<class_String>`, value\: :ref:`Variant<class_Variant>`\ )                                                                             |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`set_group_flags<class_SceneTree_method_set_group_flags>`\ (\ call_flags\: :ref:`int<class_int>`, group\: :ref:`StringName<class_StringName>`, property\: :ref:`String<class_String>`, value\: :ref:`Variant<class_Variant>`\ )                             |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`set_multiplayer<class_SceneTree_method_set_multiplayer>`\ (\ multiplayer\: :ref:`MultiplayerAPI<class_MultiplayerAPI>`, root_path\: :ref:`NodePath<class_NodePath>` = NodePath("")\ )                                                                      |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                 | :ref:`unload_current_scene<class_SceneTree_method_unload_current_scene>`\ (\ )                                                                                                                                                                                   |
+--------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**node_added**\ (\ node\: [Node](class_node.md)\ ) `🔗`

Emitted when the `node` enters this tree.


----



**node_configuration_warning_changed**\ (\ node\: [Node](class_node.md)\ ) `🔗`

Emitted when the `node`'s [Node.update_configuration_warnings()](class_node.md) is called. Only emitted in the editor.


----



**node_removed**\ (\ node\: [Node](class_node.md)\ ) `🔗`

Emitted when the `node` exits this tree.


----



**node_renamed**\ (\ node\: [Node](class_node.md)\ ) `🔗`

Emitted when the `node`'s [Node.name](class_node.md) is changed.


----



**physics_frame**\ (\ ) `🔗`

Emitted immediately before [Node._physics_process()](class_node.md) is called on every node in this tree.


----



**process_frame**\ (\ ) `🔗`

Emitted immediately before [Node._process()](class_node.md) is called on every node in this tree.


----



**scene_changed**\ (\ ) `🔗`

Emitted after the new scene is added to scene tree and initialized. Can be used to reliably access `current_scene` when changing scenes.


```text
# This code should be inside an autoload.
get_tree().change_scene_to_file(other_scene_path)
await get_tree().scene_changed
print(get_tree().current_scene) # Prints the new scene.
```


----



**tree_changed**\ (\ ) `🔗`

Emitted any time the tree's hierarchy changes (nodes being moved, renamed, etc.).


----



**tree_process_mode_changed**\ (\ ) `🔗`

Emitted when the [Node.process_mode](class_node.md) of any node inside the tree is changed. Only emitted in the editor, to update the visibility of disabled nodes.


----



## Enumerations




enum **GroupCallFlags**: `🔗`




Call nodes within a group with no special behavior (default).




Call nodes within a group in reverse tree hierarchy order (all nested children are called before their respective parent nodes).




Call nodes within a group at the end of the current frame (can be either process or physics frame), similar to [Object.call_deferred()](class_object.md).




Call nodes within a group only once, even if the call is executed many times in the same frame. Must be combined with `GROUP_CALL_DEFERRED` to work.

**Note:** Different arguments are not taken into account. Therefore, when the same call is executed with different arguments, only the first call will be performed.


----



## Property Descriptions






- |void| **set_auto_accept_quit**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_auto_accept_quit**\ (\ )

If `true`, the application automatically accepts quitting requests.

For mobile platforms, see `quit_on_go_back`.


----





- |void| **set_current_scene**\ (\ value\: [Node](class_node.md)\ )
- [Node](class_node.md) **get_current_scene**\ (\ )

The root node of the currently loaded main scene, usually as a direct child of `root`. See also `change_scene_to_file()`, `change_scene_to_packed()`, and `reload_current_scene()`.

**Warning:** Setting this property directly may not work as expected, as it does *not* add or remove any nodes from this tree.


----





- |void| **set_debug_collisions_hint**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_debugging_collisions_hint**\ (\ )

If `true`, collision shapes will be visible when running the game from the editor for debugging purposes.

**Note:** This property is not designed to be changed at run-time. Changing the value of `debug_collisions_hint` while the project is running will not have the desired effect.


----





- |void| **set_debug_navigation_hint**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_debugging_navigation_hint**\ (\ )

If `true`, navigation polygons will be visible when running the game from the editor for debugging purposes.

**Note:** This property is not designed to be changed at run-time. Changing the value of `debug_navigation_hint` while the project is running will not have the desired effect.


----





- |void| **set_debug_paths_hint**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_debugging_paths_hint**\ (\ )

If `true`, curves from [Path2D](https://docs.godotengine.org/en/4.7/classes/class_path2d.html) and [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) nodes will be visible when running the game from the editor for debugging purposes.

**Note:** This property is not designed to be changed at run-time. Changing the value of `debug_paths_hint` while the project is running will not have the desired effect.


----





- |void| **set_edited_scene_root**\ (\ value\: [Node](class_node.md)\ )
- [Node](class_node.md) **get_edited_scene_root**\ (\ )

The root of the scene currently being edited in the editor. This is usually a direct child of `root`.

**Note:** This property does nothing in release builds.


----





- |void| **set_multiplayer_poll_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_multiplayer_poll_enabled**\ (\ )

If `true` (default value), enables automatic polling of the [MultiplayerAPI](class_multiplayerapi.md) for this SceneTree during `process_frame`.

If `false`, you need to manually call [MultiplayerAPI.poll()](class_multiplayerapi.md) to process network packets and deliver RPCs. This allows running RPCs in a different loop (e.g. physics, thread, specific time step) and for manual [Mutex](class_mutex.md) protection when accessing the [MultiplayerAPI](class_multiplayerapi.md) from threads.


----





- |void| **set_pause**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_paused**\ (\ )

If `true`, the scene tree is considered paused. This causes the following behavior:

- 2D and 3D physics will be stopped, as well as collision detection and related signals.

- Depending on each node's [Node.process_mode](class_node.md), their [Node._process()](class_node.md), [Node._physics_process()](class_node.md) and [Node._input()](class_node.md) callback methods may not called anymore.


----





- |void| **set_physics_interpolation_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_physics_interpolation_enabled**\ (\ )

If `true`, the renderer will interpolate the transforms of objects (both physics and non-physics) between the last two transforms, so that smooth motion is seen even when physics ticks do not coincide with rendered frames.

The default value of this property is controlled by [ProjectSettings.physics/common/physics_interpolation](class_projectsettings.md).

**Note:** Although this is a global setting, finer control of individual branches of the **SceneTree** is possible using [Node.physics_interpolation_mode](class_node.md).


----





- |void| **set_quit_on_go_back**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_quit_on_go_back**\ (\ )

If `true`, the application quits automatically when navigating back (e.g. using the system "Back" button on Android).

To handle 'Go Back' button when this option is disabled, use [DisplayServer.WINDOW_EVENT_GO_BACK_REQUEST](class_displayserver.md).


----





- [Window](class_window.md) **get_root**\ (\ )

The tree's root [Window](class_window.md). This is top-most [Node](class_node.md) of the scene tree, and is always present. An absolute [NodePath](class_nodepath.md) always starts from this node. Children of the root node may include the loaded `current_scene`, as well as any [AutoLoad](../tutorials/scripting/singletons_autoload.md) configured in the Project Settings.

**Warning:** Do not delete this node. This will result in unstable behavior, followed by a crash.


----



## Method Descriptions




|void| **call_group**\ (\ group\: [StringName](class_stringname.md), method\: [StringName](class_stringname.md), ...\ ) |vararg| `🔗`

Calls `method` on each node inside this tree added to the given `group`. You can pass arguments to `method` by specifying them at the end of this method call. Nodes that cannot call `method` (either because the method doesn't exist or the arguments do not match) are ignored. See also `set_group()` and `notify_group()`.

**Note:** This method acts immediately on all selected nodes at once, which may cause stuttering in some performance-intensive situations.

**Note:** In C#, `method` must be in snake_case when referring to built-in Godot methods. Prefer using the names exposed in the `MethodName` class to avoid allocating a new [StringName](class_stringname.md) on each call.


----



|void| **call_group_flags**\ (\ flags\: [int](class_int.md), group\: [StringName](class_stringname.md), method\: [StringName](class_stringname.md), ...\ ) |vararg| `🔗`

Calls the given `method` on each node inside this tree added to the given `group`. Use `flags` to customize this method's behavior (see `GroupCallFlags`). Additional arguments for `method` can be passed at the end of this method. Nodes that cannot call `method` (either because the method doesn't exist or the arguments do not match) are ignored.


```text
# Calls "hide" to all nodes of the "enemies" group, at the end of the frame and in reverse tree order.
get_tree().call_group_flags(
        SceneTree.GROUP_CALL_DEFERRED | SceneTree.GROUP_CALL_REVERSE,
        "enemies", "hide")
```

**Note:** In C#, `method` must be in snake_case when referring to built-in Godot methods. Prefer using the names exposed in the `MethodName` class to avoid allocating a new [StringName](class_stringname.md) on each call.


----




Changes the running scene to the one at the given `path`, after loading it into a [PackedScene](class_packedscene.md) and creating a new instance.

Returns [@GlobalScope.OK](class_@globalscope.md) on success, [@GlobalScope.ERR_CANT_OPEN](class_@globalscope.md) if the `path` cannot be loaded into a [PackedScene](class_packedscene.md), or [@GlobalScope.ERR_CANT_CREATE](class_@globalscope.md) if that scene cannot be instantiated.

**Note:** See `change_scene_to_node()` for details on the order of operations.


----




Changes the running scene to the provided [Node](class_node.md). Useful when you want to set up the new scene before changing.

Returns [@GlobalScope.OK](class_@globalscope.md) on success, [@GlobalScope.ERR_INVALID_PARAMETER](class_@globalscope.md) if the `node` is `null`, or [@GlobalScope.ERR_UNCONFIGURED](class_@globalscope.md) if the `node` is already inside the scene tree.

**Note:** Operations happen in the following order when `change_scene_to_node()` is called:

1. The current scene node is immediately removed from the tree. From that point, [Node.get_tree()](class_node.md) called on the current (outgoing) scene will return `null`. `current_scene` will be `null` too, because the new scene is not available yet.

2. At the end of the frame, the formerly current scene, already removed from the tree, will be deleted (freed from memory) and then the new scene node will be added to the tree. [Node.get_tree()](class_node.md) and `current_scene` will be back to working as usual.

This ensures that both scenes aren't running at the same time, while still freeing the previous scene in a safe way similar to [Node.queue_free()](class_node.md).

If you want to reliably access the new scene, await the `scene_changed` signal.

**Warning:** After using this method, the **SceneTree** will take ownership of the node and will free it automatically when changing scene again. Any references you had to that node will become invalid.


----




Changes the running scene to a new instance of the given [PackedScene](class_packedscene.md) (which must be valid).

Returns [@GlobalScope.OK](class_@globalscope.md) on success, [@GlobalScope.ERR_CANT_CREATE](class_@globalscope.md) if the scene cannot be instantiated, or [@GlobalScope.ERR_INVALID_PARAMETER](class_@globalscope.md) if the scene is invalid.

**Note:** See `change_scene_to_node()` for details on the order of operations.


----




Returns a new [SceneTreeTimer](https://docs.godotengine.org/en/4.7/classes/class_scenetreetimer.html). After `time_sec` in seconds have passed, the timer will emit [SceneTreeTimer.timeout](https://docs.godotengine.org/en/4.7/classes/class_scenetreetimer.html) and will be automatically freed.

If `process_always` is `false`, the timer will be paused when setting `paused` to `true`.

If `process_in_physics` is `true`, the timer will update at the end of the physics frame, instead of the process frame.

If `ignore_time_scale` is `true`, the timer will ignore [Engine.time_scale](class_engine.md) and update with the real, elapsed time.

This method is commonly used to create a one-shot delay timer, as in the following example:




```gdscript
func some_function():
    print("start")
    await get_tree().create_timer(1.0).timeout
    print("end")
```


```csharp
public async Task SomeFunction()
{
    GD.Print("start");
    await ToSignal(GetTree().CreateTimer(1.0f), SceneTreeTimer.SignalName.Timeout);
    GD.Print("end");
}
```

**Note:** The timer is always updated *after* all of the nodes in the tree. A node's [Node._process()](class_node.md) method would be called before the timer updates (or [Node._physics_process()](class_node.md) if `process_in_physics` is set to `true`).


----




Creates and returns a new [Tween](class_tween.md) processed in this tree. The Tween will start automatically on the next process frame or physics frame (depending on its [TweenProcessMode](class_tween.md)).

**Note:** A [Tween](class_tween.md) created using this method is not bound to any [Node](class_node.md). It may keep working until there is nothing left to animate. If you want the [Tween](class_tween.md) to be automatically killed when the [Node](class_node.md) is freed, use [Node.create_tween()](class_node.md) or [Tween.bind_node()](class_tween.md).


----




Returns the first [Node](class_node.md) found inside the tree, that has been added to the given `group`, in scene hierarchy order. Returns `null` if no match is found. See also `get_nodes_in_group()`.


----




Returns how many physics process steps have been processed, since the application started. This is *not* a measurement of elapsed time. See also `physics_frame`. For the number of frames rendered, see [Engine.get_process_frames()](class_engine.md).


----




Searches for the [MultiplayerAPI](class_multiplayerapi.md) configured for the given path, if one does not exist it searches the parent paths until one is found. If the path is empty, or none is found, the default one is returned. See `set_multiplayer()`.


----




Returns the number of nodes inside this tree.


----




Returns the number of nodes assigned to the given group.


----




Returns an [Array](class_array.md) containing all nodes inside this tree, that have been added to the given `group`, in scene hierarchy order.


----




Returns an [Array](class_array.md) of currently existing [Tween](class_tween.md)\ s in the tree, including paused tweens.


----




Returns `true` if a node added to the given group `name` exists in the tree.


----




Returns `true` if accessibility features are enabled, and accessibility information updates are actively processed.


----




Returns `true` if accessibility features are supported by the OS and enabled in project settings.


----



|void| **notify_group**\ (\ group\: [StringName](class_stringname.md), notification\: [int](class_int.md)\ ) `🔗`

Calls [Object.notification()](class_object.md) with the given `notification` to all nodes inside this tree added to the `group`. See also [Godot notifications](../tutorials/best_practices/godot_notifications.md) and `call_group()` and `set_group()`.

**Note:** This method acts immediately on all selected nodes at once, which may cause stuttering in some performance-intensive situations.


----



|void| **notify_group_flags**\ (\ call_flags\: [int](class_int.md), group\: [StringName](class_stringname.md), notification\: [int](class_int.md)\ ) `🔗`

Calls [Object.notification()](class_object.md) with the given `notification` to all nodes inside this tree added to the `group`. Use `call_flags` to customize this method's behavior (see `GroupCallFlags`).


----



|void| **queue_delete**\ (\ obj\: [Object](class_object.md)\ ) `🔗`

Queues the given `obj` to be deleted, calling its [Object.free()](class_object.md) at the end of the current frame. This method is similar to [Node.queue_free()](class_node.md).


----



|void| **quit**\ (\ exit_code\: [int](class_int.md) = 0\ ) `🔗`

Quits the application at the end of the current iteration, with the given `exit_code`.

By convention, an exit code of `0` indicates success, whereas any other exit code indicates an error. For portability reasons, it should be between `0` and `125` (inclusive).

**Note:** On iOS this method doesn't work. Instead, as recommended by the [iOS Human Interface Guidelines](https://developer.apple.com/library/archive/qa/qa1561/_index.html), the user is expected to close apps via the Home button.


----




Reloads the currently active scene, replacing `current_scene` with a new instance of its original [PackedScene](class_packedscene.md).

Returns [@GlobalScope.OK](class_@globalscope.md) on success, [@GlobalScope.ERR_UNCONFIGURED](class_@globalscope.md) if no `current_scene` is defined, [@GlobalScope.ERR_CANT_OPEN](class_@globalscope.md) if `current_scene` cannot be loaded into a [PackedScene](class_packedscene.md), or [@GlobalScope.ERR_CANT_CREATE](class_@globalscope.md) if the scene cannot be instantiated.


----



|void| **set_group**\ (\ group\: [StringName](class_stringname.md), property\: [String](class_string.md), value\: [Variant](class_variant.md)\ ) `🔗`

Sets the given `property` to `value` on all nodes inside this tree added to the given `group`. Nodes that do not have the `property` are ignored. See also `call_group()` and `notify_group()`.

**Note:** This method acts immediately on all selected nodes at once, which may cause stuttering in some performance-intensive situations.

**Note:** In C#, `property` must be in snake_case when referring to built-in Godot properties. Prefer using the names exposed in the `PropertyName` class to avoid allocating a new [StringName](class_stringname.md) on each call.


----



|void| **set_group_flags**\ (\ call_flags\: [int](class_int.md), group\: [StringName](class_stringname.md), property\: [String](class_string.md), value\: [Variant](class_variant.md)\ ) `🔗`

Sets the given `property` to `value` on all nodes inside this tree added to the given `group`. Nodes that do not have the `property` are ignored. Use `call_flags` to customize this method's behavior (see `GroupCallFlags`).

**Note:** In C#, `property` must be in snake_case when referring to built-in Godot properties. Prefer using the names exposed in the `PropertyName` class to avoid allocating a new [StringName](class_stringname.md) on each call.


----



|void| **set_multiplayer**\ (\ multiplayer\: [MultiplayerAPI](class_multiplayerapi.md), root_path\: [NodePath](class_nodepath.md) = NodePath("")\ ) `🔗`

Sets a custom [MultiplayerAPI](class_multiplayerapi.md) with the given `root_path` (controlling also the relative subpaths), or override the default one if `root_path` is empty.

**Note:** No [MultiplayerAPI](class_multiplayerapi.md) must be configured for the subpath containing `root_path`, nested custom multiplayers are not allowed. I.e. if one is configured for `"/root/Foo"` setting one for `"/root/Foo/Bar"` will cause an error.

**Note:** `set_multiplayer()` should be called *before* the child nodes are ready at the given `root_path`. If multiplayer nodes like [MultiplayerSpawner](class_multiplayerspawner.md) or [MultiplayerSynchronizer](class_multiplayersynchronizer.md) are added to the tree before the custom multiplayer API is set, they will not work.


----



|void| **unload_current_scene**\ (\ ) `🔗`

If a current scene is loaded, calling this method will unload it.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [MainLoop](class_mainloop.md) · [Object](class_object.md) · [bool](class_bool.md) · [Node](class_node.md) · [Window](class_window.md) · [StringName](class_stringname.md) · [int](class_int.md) · [@GlobalScope](class_@globalscope.md) · [String](class_string.md) · [PackedScene](class_packedscene.md) · [float](class_float.md) · [Tween](class_tween.md) · [MultiplayerAPI](class_multiplayerapi.md) · [NodePath](class_nodepath.md) · [Array](class_array.md) · [Variant](class_variant.md) · [Mutex](class_mutex.md) · [ProjectSettings](class_projectsettings.md) · [DisplayServer](class_displayserver.md) · [Engine](class_engine.md) · [MultiplayerSpawner](class_multiplayerspawner.md) · [MultiplayerSynchronizer](class_multiplayersynchronizer.md) · [Using SceneTree](../tutorials/scripting/scene_tree.md) · [Multiple resolutions](../tutorials/rendering/multiple_resolutions.md)
