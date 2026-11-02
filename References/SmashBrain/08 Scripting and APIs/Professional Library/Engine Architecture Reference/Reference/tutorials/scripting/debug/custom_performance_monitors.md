---
title: "Godot 4.7 - Custom performance monitors"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "scripting"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/scripting/debug/custom_performance_monitors.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/debug/custom_performance_monitors.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/scripting/debug/custom_performance_monitors.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Custom performance monitors



## Introduction


As explained in the [doc_debugger_panel](debugger_panel.md) documentation, Godot features a
**Debugger > Monitors** bottom panel that allows tracking various values with
graphs showing their evolution over time. The data for those graphs is sourced
from the engine's [class_Performance](../../../classes/class_performance.md) singleton.

Godot lets you declare custom values to be displayed in the Monitors tab.
Example use cases for custom performance monitors include:

- Displaying performance metrics that are specific to your project. For
  instance, in a voxel game, you could create a performance monitor to track the
  number of chunks that are loaded every second.
- Displaying in-game metrics that are not strictly related to performance, but
  are still useful to graph for debugging purposes. For instance, you could
  track the number of enemies present in the game to make sure your spawning
  mechanic works as intended.


## Creating a custom performance monitor


In this example, we'll create a custom performance monitor to track how many
enemies are present in the currently running project.

The main scene features a [class_Timer](../../../classes/class_timer.md) node with the following script attached:


```text
extends Timer


func _ready():
    # The slash delimiter is used to determine the category of the monitor.
    # If there is no slash in the monitor name, a generic "Custom" category
    # will be used instead.
    Performance.add_custom_monitor("game/enemies", get_enemy_count)
    timeout.connect(_on_timeout)
    # Spawn 20 enemies per second.
    wait_time = 0.05
    start()


func _on_timeout():
    var enemy = preload("res://enemy.tscn").instantiate()
    get_parent().add_child(enemy)


# This function is called every time the performance monitor is queried
# (this occurs once per second in the editor, more if called manually).
# The function must return a number greater than or equal to 0 (int or float).
func get_enemy_count():
    return get_tree().get_nodes_in_group("enemies").size()
```

The second parameter of
is a [class_Callable](../../../classes/class_callable.md).

`enemy.tscn` is a scene with a Node2D root node and Timer child node. The
Node2D has the following script attached:


```text
extends Node2D


func _ready():
    add_to_group("enemies")
    $Timer.timeout.connect(_on_timer_timeout)
    # Despawn enemies 2.5 seconds after they spawn.
    $Timer.wait_time = 2.5
    $Timer.start()


func _on_timer_timeout():
    queue_free()
```

In this example, since we spawn 20 enemies per second, and each enemy despawns
2.5 seconds after they spawn, we expect the number of enemies present in the
scene to stabilize to 50. We can make sure about this by looking at the graph.

To visualize the graph created from this custom performance monitor, run the
project, switch to the editor while the project is running and open **Debugger >
Monitors** at the bottom of the editor window. Scroll down to the newly
available **Game** section and check **Enemies**. You should see a graph
appearing as follows:


[Source figure: custom_performance_monitors_graph_example.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/debug/img/custom_performance_monitors_graph_example.webp)


   Example editor graph from a custom performance monitor


**Note:** 


    The performance monitor handling code doesn't have to live in the same
    script as the nodes themselves. You may choose to move the performance
    monitor registration and getter function to an [autoload](../singletons_autoload.md) instead.


## Querying a performance monitor in a project


If you wish to display the value of the performance monitor in the running
project's window (rather than the editor), use
`Performance.get_custom_monitor("category/name")` to fetch the value of the
custom monitor. You can display the value using a [class_Label](../../../classes/class_label.md),
etc.

This method can be used in exported projects as well (debug and release mode),
which allows you to create visualizations outside the editor.

Related: [Scripting hub](../../../../Topic%20Hubs/Scripting.md) · [Library index](../../../../INDEX.md) · [Debugger panel](debugger_panel.md) · [Performance](../../../classes/class_performance.md) · [Timer](../../../classes/class_timer.md) · [Callable](../../../classes/class_callable.md) · [Singletons (Autoload)](../singletons_autoload.md) · [Label](../../../classes/class_label.md) · [RichTextLabel](../../../classes/class_richtextlabel.md) · [Custom drawing in 2D](../../2d/custom_drawing_in_2d.md) · [3D text](../../3d/3d_text.md)
