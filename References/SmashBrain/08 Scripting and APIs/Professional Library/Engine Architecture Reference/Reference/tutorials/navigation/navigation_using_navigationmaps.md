---
title: "Godot 4.7 - Using NavigationMaps"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/navigation/navigation_using_navigationmaps.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/navigation_using_navigationmaps.rst) · [Unmodified local source](../../../Source%20Files/tutorials/navigation/navigation_using_navigationmaps.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using NavigationMaps



[Source image: nav_maps.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/nav_maps.png)


A NavigationMap is an abstract navigation world on the NavigationServer identified by a NavigationServer [RID](../../classes/class_rid.md).

A map can hold and connect a near infinite number of navigation regions with navigation meshes to build the traversable areas of a game world for pathfinding.

A map can contain avoidance agents. Collision avoidance will be calculated based on the agents present in the map.


**Note:** 


    Different NavigationMaps are completely isolated from each other but navigation regions
    and avoidance agents can switch between different maps. Switches will become effective on NavigationServer synchronization.


### Default navigation maps


By default Godot creates a navigation map for each [World2D](https://docs.godotengine.org/en/4.7/classes/class_world2d.html) and [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html) of the root viewport.

The 2D default navigation map RID can be obtained with `get_world_2d().get_navigation_map()` from any [Node2D](../../classes/class_node2d.md) inheriting Node.

The 3D default navigation map RID can be obtained with `get_world_3d().get_navigation_map()` from any [Node3D](../../classes/class_node3d.md) inheriting Node.


```gdscript
extends Node2D

func _ready() -> void:
    var default_navigation_map_rid: RID = get_world_2d().get_navigation_map()
```


```csharp
public partial class MyNode2D : Node2D
{
    public override void _Ready()
    {
        Rid defaultNavigationMapRid = GetWorld2D().NavigationMap;
    }
}
```


```gdscript
extends Node3D

func _ready() -> void:
    var default_navigation_map_rid: RID = get_world_3d().get_navigation_map()
```


```csharp
public partial class MyNode3D : Node3D
{
    public override void _Ready()
    {
        Rid defaultNavigationMapRid = GetWorld3D().NavigationMap;
    }
}
```


### Creating new navigation maps


The NavigationServer can create and support as many navigation maps as required for specific gameplay.
Additional navigation maps are created and handled by using the NavigationServer API
directly e.g. to support different avoidance agent or actor locomotion types.

For example uses of different navigation maps see [doc_navigation_different_actor_types](navigation_different_actor_types.md) and [doc_navigation_different_actor_locomotion](navigation_different_actor_locomotion.md).

Each navigation map individually synchronizes queued changes to its navigation regions and avoidance agents.
A navigation map that has not received changes will consume little to no processing time.
Navigation regions and avoidance agents can only be part of a single navigation map but they can switch map at any time.


**Note:** 


    A navigation map switch will take effect only after the next NavigationServer synchronization.


```gdscript
extends Node2D

func _ready() -> void:
    var new_navigation_map: RID = NavigationServer2D.map_create()
    NavigationServer2D.map_set_active(new_navigation_map, true)
```


```csharp
public partial class MyNode2D : Node2D
{
    public override void _Ready()
    {
        Rid newNavigationMap = NavigationServer2D.MapCreate();
        NavigationServer2D.MapSetActive(newNavigationMap, true);
    }
}
```


```gdscript
extends Node3D

func _ready() -> void:
    var new_navigation_map: RID = NavigationServer3D.map_create()
    NavigationServer3D.map_set_active(new_navigation_map, true)
```


```csharp
public partial class MyNode3D : Node3D
{
    public override void _Ready()
    {
        Rid newNavigationMap = NavigationServer3D.MapCreate();
        NavigationServer3D.MapSetActive(newNavigationMap, true);
    }
}
```


**Note:** 


    There is no difference between navigation maps created with the NavigationServer2D API or the NavigationServer3D API.

Related: [Navigation hub](../../../Topic%20Hubs/Navigation.md) · [Library index](../../../INDEX.md) · [RID](../../classes/class_rid.md) · [Node2D](../../classes/class_node2d.md) · [Node3D](../../classes/class_node3d.md) · [Support different actor types](navigation_different_actor_types.md) · [Support different actor locomotion](navigation_different_actor_locomotion.md)
