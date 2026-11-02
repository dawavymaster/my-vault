---
title: "Godot 4.7 - MultiplayerSpawner"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_multiplayerspawner.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_multiplayerspawner.rst) · [Unmodified local source](../../Source%20Files/classes/class_multiplayerspawner.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MultiplayerSpawner


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

Automatically replicates spawnable nodes from the authority to other multiplayer peers.



## Description


Spawnable scenes can be configured in the editor or through code (see `add_spawnable_scene()`).

Also supports custom node spawns through `spawn()`, calling `spawn_function` on all peers.

Internally, **MultiplayerSpawner** uses [MultiplayerAPI.object_configuration_add()](class_multiplayerapi.md) to notify spawns passing the spawned node as the `object` and itself as the `configuration`, and [MultiplayerAPI.object_configuration_remove()](class_multiplayerapi.md) to notify despawns in a similar way.



## Properties




```text
+---------------------------------+-------------------------------------------------------------------------+------------------+
| :ref:`Callable<class_Callable>` | :ref:`spawn_function<class_MultiplayerSpawner_property_spawn_function>` |                  |
+---------------------------------+-------------------------------------------------------------------------+------------------+
| :ref:`int<class_int>`           | :ref:`spawn_limit<class_MultiplayerSpawner_property_spawn_limit>`       | ``0``            |
+---------------------------------+-------------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`spawn_path<class_MultiplayerSpawner_property_spawn_path>`         | ``NodePath("")`` |
+---------------------------------+-------------------------------------------------------------------------+------------------+
```




## Methods




```text
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`add_spawnable_scene<class_MultiplayerSpawner_method_add_spawnable_scene>`\ (\ path\: :ref:`String<class_String>`\ )    |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`clear_spawnable_scenes<class_MultiplayerSpawner_method_clear_spawnable_scenes>`\ (\ )                                  |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_spawnable_scene<class_MultiplayerSpawner_method_get_spawnable_scene>`\ (\ index\: :ref:`int<class_int>`\ ) |const| |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_spawnable_scene_count<class_MultiplayerSpawner_method_get_spawnable_scene_count>`\ (\ ) |const|                    |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Node<class_Node>`     | :ref:`spawn<class_MultiplayerSpawner_method_spawn>`\ (\ data\: :ref:`Variant<class_Variant>` = null\ )                       |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**despawned**\ (\ node\: [Node](class_node.md)\ ) `🔗`

Emitted when a spawnable scene or custom spawn was despawned by the multiplayer authority. Only called on remote peers.


----



**spawned**\ (\ node\: [Node](class_node.md)\ ) `🔗`

Emitted when a spawnable scene or custom spawn was spawned by the multiplayer authority. Only called on remote peers.


----



## Property Descriptions






- |void| **set_spawn_function**\ (\ value\: [Callable](class_callable.md)\ )
- [Callable](class_callable.md) **get_spawn_function**\ (\ )

Method called on all peers when a custom `spawn()` is requested by the authority. Will receive the `data` parameter, and should return a [Node](class_node.md) that is not in the scene tree.

**Note:** The returned node should **not** be added to the scene with [Node.add_child()](class_node.md). This is done automatically.


----





- |void| **set_spawn_limit**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_spawn_limit**\ (\ )

Maximum number of nodes allowed to be spawned by this spawner. Includes both spawnable scenes and custom spawns.

When set to `0` (the default), there is no limit.


----





- |void| **set_spawn_path**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_spawn_path**\ (\ )

Path to the spawn root. Spawnable scenes that are added as direct children are replicated to other peers.


----



## Method Descriptions




|void| **add_spawnable_scene**\ (\ path\: [String](class_string.md)\ ) `🔗`

Adds a scene path to spawnable scenes, making it automatically replicated from the multiplayer authority to other peers when added as children of the node pointed by `spawn_path`.


----



|void| **clear_spawnable_scenes**\ (\ ) `🔗`

Clears all spawnable scenes. Does not despawn existing instances on remote peers.


----




Returns the spawnable scene path by index.


----




Returns the count of spawnable scene paths.


----




Requests a custom spawn, with `data` passed to `spawn_function` on all peers. Returns the locally spawned node instance already inside the scene tree, and added as a child of the node pointed by `spawn_path`.

**Note:** Spawnable scenes are spawned automatically. `spawn()` is only needed for custom spawns.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [MultiplayerAPI](class_multiplayerapi.md) · [Callable](class_callable.md) · [int](class_int.md) · [NodePath](class_nodepath.md) · [String](class_string.md) · [Variant](class_variant.md)
