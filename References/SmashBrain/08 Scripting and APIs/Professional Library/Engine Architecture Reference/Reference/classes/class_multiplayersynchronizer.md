---
title: "Godot 4.7 - MultiplayerSynchronizer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_multiplayersynchronizer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_multiplayersynchronizer.rst) · [Unmodified local source](../../Source%20Files/classes/class_multiplayersynchronizer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MultiplayerSynchronizer


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

Synchronizes properties from the multiplayer authority to the remote peers.



## Description


By default, **MultiplayerSynchronizer** synchronizes configured properties to all peers.

Visibility can be handled directly with `set_visibility_for()` or as-needed with `add_visibility_filter()` and `update_visibility()`.

\ [MultiplayerSpawner](class_multiplayerspawner.md)\ s will handle nodes according to visibility of synchronizers as long as the node at `root_path` was spawned by one.

Internally, **MultiplayerSynchronizer** uses [MultiplayerAPI.object_configuration_add()](class_multiplayerapi.md) to notify synchronization start passing the [Node](class_node.md) at `root_path` as the `object` and itself as the `configuration`, and uses [MultiplayerAPI.object_configuration_remove()](class_multiplayerapi.md) to notify synchronization end in a similar way.

**Note:** Synchronization is not supported for [Object](class_object.md) type properties, like [Resource](class_resource.md). Properties that are unique to each peer, like the instance IDs of [Object](class_object.md)\ s (see [Object.get_instance_id()](class_object.md)) or [RID](class_rid.md)\ s, will also not work in synchronization.



## Properties




```text
+--------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------+--------------------+
| :ref:`float<class_float>`                                                      | :ref:`delta_interval<class_MultiplayerSynchronizer_property_delta_interval>`                 | ``0.0``            |
+--------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`                                                        | :ref:`public_visibility<class_MultiplayerSynchronizer_property_public_visibility>`           | ``true``           |
+--------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------+--------------------+
| :ref:`SceneReplicationConfig<class_SceneReplicationConfig>`                    | :ref:`replication_config<class_MultiplayerSynchronizer_property_replication_config>`         |                    |
+--------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------+--------------------+
| :ref:`float<class_float>`                                                      | :ref:`replication_interval<class_MultiplayerSynchronizer_property_replication_interval>`     | ``0.0``            |
+--------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------+--------------------+
| :ref:`NodePath<class_NodePath>`                                                | :ref:`root_path<class_MultiplayerSynchronizer_property_root_path>`                           | ``NodePath("..")`` |
+--------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------+--------------------+
| :ref:`VisibilityUpdateMode<enum_MultiplayerSynchronizer_VisibilityUpdateMode>` | :ref:`visibility_update_mode<class_MultiplayerSynchronizer_property_visibility_update_mode>` | ``0``              |
+--------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------+--------------------+
```




## Methods




```text
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`add_visibility_filter<class_MultiplayerSynchronizer_method_add_visibility_filter>`\ (\ filter\: :ref:`Callable<class_Callable>`\ )                  |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`get_visibility_for<class_MultiplayerSynchronizer_method_get_visibility_for>`\ (\ peer\: :ref:`int<class_int>`\ ) |const|                            |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`remove_visibility_filter<class_MultiplayerSynchronizer_method_remove_visibility_filter>`\ (\ filter\: :ref:`Callable<class_Callable>`\ )            |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_visibility_for<class_MultiplayerSynchronizer_method_set_visibility_for>`\ (\ peer\: :ref:`int<class_int>`, visible\: :ref:`bool<class_bool>`\ ) |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`update_visibility<class_MultiplayerSynchronizer_method_update_visibility>`\ (\ for_peer\: :ref:`int<class_int>` = 0\ )                              |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**delta_synchronized**\ (\ ) `🔗`

Emitted when a new delta synchronization state is received by this synchronizer after the properties have been updated.


----



**synchronized**\ (\ ) `🔗`

Emitted when a new synchronization state is received by this synchronizer after the properties have been updated.


----



**visibility_changed**\ (\ for_peer\: [int](class_int.md)\ ) `🔗`

Emitted when visibility of `for_peer` is updated. See `update_visibility()`.


----



## Enumerations




enum **VisibilityUpdateMode**: `🔗`




Visibility filters are updated during process frames (see [Node.NOTIFICATION_INTERNAL_PROCESS](class_node.md)).




Visibility filters are updated during physics frames (see [Node.NOTIFICATION_INTERNAL_PHYSICS_PROCESS](class_node.md)).




Visibility filters are not updated automatically, and must be updated manually by calling `update_visibility()`.


----



## Property Descriptions






- |void| **set_delta_interval**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_delta_interval**\ (\ )

Time interval between delta synchronizations. Used when the replication is set to [SceneReplicationConfig.REPLICATION_MODE_ON_CHANGE](class_scenereplicationconfig.md). If set to `0.0` (the default), delta synchronizations happen every network process frame.


----





- |void| **set_visibility_public**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_visibility_public**\ (\ )

Whether synchronization should be visible to all peers by default. See `set_visibility_for()` and `add_visibility_filter()` for ways of configuring fine-grained visibility options.


----





- |void| **set_replication_config**\ (\ value\: [SceneReplicationConfig](class_scenereplicationconfig.md)\ )
- [SceneReplicationConfig](class_scenereplicationconfig.md) **get_replication_config**\ (\ )

Resource containing which properties to synchronize.


----





- |void| **set_replication_interval**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_replication_interval**\ (\ )

Time interval between synchronizations. Used when the replication is set to [SceneReplicationConfig.REPLICATION_MODE_ALWAYS](class_scenereplicationconfig.md). If set to `0.0` (the default), synchronizations happen every network process frame.


----





- |void| **set_root_path**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_root_path**\ (\ )

Node path that replicated properties are relative to.

If `root_path` was spawned by a [MultiplayerSpawner](class_multiplayerspawner.md), the node will be also be spawned and despawned based on this synchronizer visibility options.


----





- |void| **set_visibility_update_mode**\ (\ value\: `VisibilityUpdateMode`\ )
- `VisibilityUpdateMode` **get_visibility_update_mode**\ (\ )

Specifies when visibility filters are updated.


----



## Method Descriptions




|void| **add_visibility_filter**\ (\ filter\: [Callable](class_callable.md)\ ) `🔗`

Adds a peer visibility filter for this synchronizer.

\ `filter` should take a peer ID [int](class_int.md) and return a [bool](class_bool.md).


----




Queries the current visibility for peer `peer`.


----



|void| **remove_visibility_filter**\ (\ filter\: [Callable](class_callable.md)\ ) `🔗`

Removes a peer visibility filter from this synchronizer.


----



|void| **set_visibility_for**\ (\ peer\: [int](class_int.md), visible\: [bool](class_bool.md)\ ) `🔗`

Sets the visibility of `peer` to `visible`. If `peer` is `0`, the value of `public_visibility` will be updated instead.


----



|void| **update_visibility**\ (\ for_peer\: [int](class_int.md) = 0\ ) `🔗`

Updates the visibility of `for_peer` according to visibility filters. If `for_peer` is `0` (the default), all peers' visibilties are updated.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [MultiplayerSpawner](class_multiplayerspawner.md) · [MultiplayerAPI](class_multiplayerapi.md) · [Resource](class_resource.md) · [RID](class_rid.md) · [float](class_float.md) · [bool](class_bool.md) · [SceneReplicationConfig](class_scenereplicationconfig.md) · [NodePath](class_nodepath.md) · [Callable](class_callable.md) · [int](class_int.md)
