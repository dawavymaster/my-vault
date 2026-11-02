---
title: "Godot 4.7 - Navigation debug tools"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/navigation/navigation_debug_tools.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/navigation_debug_tools.rst) · [Unmodified local source](../../../Source%20Files/tutorials/navigation/navigation_debug_tools.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Navigation debug tools



**Note:** 


    The debug tools, properties and functions are only available in Godot debug builds.
    Do not use any of them in code that will be part of a release build.


## Enabling navigation debug


The navigation debug visualizations are enabled by default inside the editor.
To visualize navigation meshes and connections at runtime too, enable the option **Visible Navigation** in the editor **Debug** menu.


[Source image: navigation_debug_toggle.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/navigation_debug_toggle.png)


In Godot debug builds the navigation debug can also be toggled through the NavigationServer singletons from scripts.


```gdscript
NavigationServer2D.set_debug_enabled(false)
NavigationServer3D.set_debug_enabled(true)
```


```csharp
NavigationServer2D.SetDebugEnabled(false);
NavigationServer3D.SetDebugEnabled(true);
```

Debug visualizations are currently based on Nodes in the SceneTree. If the [NavigationServer2D](../../classes/class_navigationserver2d.md) or [NavigationServer3D](../../classes/class_navigationserver3d.md)
APIs are used exclusively then changes will not be reflected by the debug navigation tools.


## Navigation debug settings


The appearance of navigation debug can be changed in the ProjectSettings under `debug/shapes/navigation`.
Certain debug features can also be enabled or disabled at will but may require a scene restart to take effect.


[Source image: nav_debug_settings.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/nav_debug_settings.png)



## Debug navigation mesh polygons


If `enable_edge_lines` is enabled, the edges of navigation mesh polygons will be highlighted.
If `enable_edge_lines_xray` is also enabled, the edges of navigation meshes will be visible through geometry.

If `enable_geometry_face_random_color` is enabled, the color of each navigation mesh face will be mixed with a random color that is itself mixed with the color specified in `geometry_face_color`.


[Source image: nav_debug_xray_edge_lines.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/nav_debug_xray_edge_lines.png)



## Debug edge connections


When two navigation meshes are connected within `edge_connection_margin` distance, the connection is overlaid.
The color of the overlay is controlled by `edge_connection_color`.
The connections can be made visible through geometry with `enable_edge_connections_xray`.


[Source image: nav_edge_connection2d.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/nav_edge_connection2d.gif)



[Source image: nav_edge_connection3d.gif](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/nav_edge_connection3d.gif)



**Note:** 


    Edge connections are only visible when the NavigationServer is active.


## Debug performance


To measure NavigationServer performance a dedicated monitor exists that can be found within the Editor Debugger under *Debugger->Monitors->Navigation Process*.


[Source image: navigation_debug_performance1.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/navigation_debug_performance1.webp)


Navigation Process shows how long the NavigationServer spends updating its internals this update frame in milliseconds.
Navigation Process works similar to Process for visual frame rendering and Physics Process for collision and fixed updates.

Navigation Process accounts for all updates to **navigation maps**, **navigation regions** and **navigation agents** as well as all the **avoidance calculations** for the update frame.


**Note:** 


    Navigation Process does NOT include pathfinding performance cause pathfinding operates on the navigation map data independently from the server process update.

Navigation Process should be in general kept as low and as stable as possible for runtime performance to avoid frame rate issues.
Note that since the NavigationServer process update happens in the middle of the physics update an increase in Navigation Process will automatically increase Physics Process by the same amount.

Navigation also provides more detailed statistics about the current navigation related objects and navigation map composition on the NavigationServer.


[Source image: navigation_debug_performance2.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/navigation/img/navigation_debug_performance2.webp)


Navigation statistics shown here can not be judged as good or bad for performance as it depends entirely on the project what can be considered as reasonable or horribly excessive.

Navigation statistics help with identifying performance bottlenecks that are less obvious because the source might not always have a visible representation.
E.g. pathfinding performance issues created by overly detailed navigation meshes with thousand of edges / polygons or problems caused by procedural navigation gone wrong.

Related: [Navigation hub](../../../Topic%20Hubs/Navigation.md) · [Library index](../../../INDEX.md) · [NavigationServer2D](../../classes/class_navigationserver2d.md) · [NavigationServer3D](../../classes/class_navigationserver3d.md)
