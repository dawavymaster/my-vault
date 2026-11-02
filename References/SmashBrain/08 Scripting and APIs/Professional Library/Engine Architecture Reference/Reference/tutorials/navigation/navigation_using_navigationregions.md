---
title: "Godot 4.7 - Using NavigationRegions"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/navigation/navigation_using_navigationregions.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/navigation_using_navigationregions.rst) · [Unmodified local source](../../../Source%20Files/tutorials/navigation/navigation_using_navigationregions.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using NavigationRegions


NavigationRegions are the visual Node representation of a **region** of the navigation **map** on the NavigationServer.
Each NavigationRegion node holds a resource for the navigation mesh data.

Both 2D and 3D version are available as [NavigationRegion2D](../../classes/class_navigationregion2d.md)
and [NavigationRegion3D](../../classes/class_navigationregion3d.md) respectively.

Individual NavigationRegions upload their 2D NavigationPolygon or 3D NavigationMesh resource data to the NavigationServer.
The NavigationServer map turns this information into a combined navigation map for pathfinding.

To create a navigation region using the scene tree add a `NavigationRegion2D` or `NavigationRegion3D` node to the scene.
All regions require a navigation mesh resource to function. See [doc_navigation_using_navigationmeshes](navigation_using_navigationmeshes.md) to learn how to create and apply navigation meshes.

NavigationRegions will automatically push `global_transform` changes to the region on the NavigationServer which makes them suitable for moving platforms.
The NavigationServer will attempt to connect the navigation meshes of individual regions when they are close enough. For more details see [doc_navigation_connecting_navmesh](navigation_connecting_navmesh.md).
To connect NavigationRegions over arbitrary distances see [doc_navigation_using_navigationlinks](navigation_using_navigationlinks.md) to learn how to create and use `NavigationLinks`.


**Warning:** 


    While changing the transform of a NavigationRegion node does update the region position on the
    NavigationServer, changing the scale does not. A navigation mesh resource has no scale and needs
    to be fully updated when source geometry changes scale.

Regions can be enabled / disabled and if disabled will not contribute to future pathfinding queries.


**Note:** 


    Existing paths will not be automatically updated when a region gets enabled / disabled.


### Creating new navigation regions


New NavigationRegion nodes will automatically register to the default world navigation map for their 2D/3D dimension.

The region RID can then be obtained from NavigationRegion Nodes with `get_rid()`.


```gdscript
extends NavigationRegion2D

var navigationserver_region_rid: RID = get_rid()
```


```csharp
public partial class MyNavigationRegion2D : NavigationRegion2D
{
    public override void _Ready()
    {
        Rid navigationServerRegionRid = GetRid();
    }
}
```


```gdscript
extends NavigationRegion3D

var navigationserver_region_rid: RID = get_rid()
```


```csharp
public partial class MyNavigationRegion3D : NavigationRegion3D
{
    public override void _Ready()
    {
        Rid navigationServerRegionRid = GetRid();
    }
}
```

New regions can also be created with the NavigationServer API and added to any existing map.

If regions are created with the NavigationServer API directly they need to be assigned a navigation map manually.


```gdscript
extends Node2D

func _ready() -> void:
    var new_region_rid: RID = NavigationServer2D.region_create()
    var default_map_rid: RID = get_world_2d().get_navigation_map()
    NavigationServer2D.region_set_map(new_region_rid, default_map_rid)
```


```csharp
public partial class MyNode2D : Node2D
{
    public override void _Ready()
    {
        Rid newRegionRid = NavigationServer2D.RegionCreate();
        Rid defaultMapRid = GetWorld2D().NavigationMap;
        NavigationServer2D.RegionSetMap(newRegionRid, defaultMapRid);
    }
}
```


```gdscript
extends Node3D

func _ready() -> void:
    var new_region_rid: RID = NavigationServer3D.region_create()
    var default_map_rid: RID = get_world_3d().get_navigation_map()
    NavigationServer3D.region_set_map(new_region_rid, default_map_rid)
```


```csharp
public partial class MyNode3D : Node3D
{
    public override void _Ready()
    {
        Rid newRegionRid = NavigationServer3D.RegionCreate();
        Rid defaultMapRid = GetWorld3D().NavigationMap;
        NavigationServer3D.RegionSetMap(newRegionRid, defaultMapRid);
    }
}
```


**Note:** 


    Navigation regions can only be assigned to a single navigation map.
    If an existing region is assigned to a new navigation map it will leave the old map.

Related: [Navigation hub](../../../Topic%20Hubs/Navigation.md) · [Library index](../../../INDEX.md) · [NavigationRegion2D](../../classes/class_navigationregion2d.md) · [NavigationRegion3D](../../classes/class_navigationregion3d.md) · [Using navigation meshes](navigation_using_navigationmeshes.md) · [Connecting navigation meshes](navigation_connecting_navmesh.md) · [Using NavigationLinks](navigation_using_navigationlinks.md)
