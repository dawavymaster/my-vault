---
title: "Godot 4.7 - Support different actor area access"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/navigation/navigation_different_actor_area_access.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/navigation_different_actor_area_access.rst) · [Unmodified local source](../../../Source%20Files/tutorials/navigation/navigation_different_actor_area_access.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Support different actor area access



[Source image: nav_actor_doors.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/nav_actor_doors.png)


A typical example for different area access in gameplay are doors that connect rooms
with different navigation meshes and are not accessible by all actors all the time.

Add a NavigationRegion at the door position.
Add an appropriate navigation mesh the size of the door that can connect with the surrounding navigation meshes.
In order to control access, enable / disable navigation layer bits so path queries
that use the same navigation layer bits can find a path through the "door" navigation mesh.

The bitmask can act as a set of door keys or abilities and only actors with at least
one matching and enabled bit layer in their pathfinding query will find a path through this region.
See [doc_navigation_advanced_using_navigationlayers](navigation_using_navigationlayers.md) for more information on how to work with navigation layers and the bitmask.


[Source image: nav_actor_doorbitmask.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/nav_actor_doorbitmask.png)


The entire "door" region can also be enabled / disable if required but if disabled will block access for all path queries.

Prefer working with navigation layers in path queries whenever possible as enabling or disabling
navigation layers on a region triggers a costly recalculation of the navigation map connections.


**Warning:** 


    Changing navigation layers will only affect new path queries but not automatically update existing paths.

Related: [Navigation hub](../../../Topic%20Hubs/Navigation.md) · [Library index](../../../INDEX.md) · [Using NavigationLayers](navigation_using_navigationlayers.md)
