---
title: "Godot 4.7 - Change scenes manually"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "scripting"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/scripting/change_scenes_manually.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/change_scenes_manually.rst) · [Unmodified local source](../../../Source%20Files/tutorials/scripting/change_scenes_manually.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Change scenes manually


Sometimes it helps to have more control over how you swap scenes around.
A [Viewport](../../classes/class_viewport.md)'s child nodes will render to the image
it generates. This holds true even for nodes outside of the "current"
scene. Autoloads fall into this category, and also scenes which you
instantiate and add to the tree at runtime:


```gdscript
var simultaneous_scene = preload("res://levels/level2.tscn").instantiate()

func _add_a_scene_manually():
    # This is like autoloading the scene, only
    # it happens after already loading the main scene.
    get_tree().root.add_child(simultaneous_scene)
```


```csharp
public Node simultaneousScene;

public MyClass()
{
    simultaneousScene = ResourceLoader.Load<PackedScene>("res://levels/level2.tscn").Instantiate();
}

public void _AddASceneManually()
{
    // This is like autoloading the scene, only
    // it happens after already loading the main scene.
    GetTree().Root.AddChild(simultaneousScene);
}
```

To complete the cycle and swap out the new scene with the old one,
you have a choice to make. Many strategies exist for removing a scene
from view of the [Viewport](../../classes/class_viewport.md). The tradeoffs involve
balancing operation speed and memory consumption, as well as balancing data
access and integrity.

1. **Delete the existing scene.**
   will delete the current scene immediately. You can also delete the
   main scene. Assuming the root node's name is "Main", you could do
   `get_node("/root/Main").free()` to delete the whole scene.

    - Unloads memory.

        - Pro: RAM is no longer dragging the dead weight.

        - Con: Returning to that scene is now more expensive since it must be
          loaded back into memory again (takes time AND memory). Not a problem
          if returning soon is unnecessary.

        - Con: No longer have access to that scene's data. Not a problem if
          using that data soon is unnecessary.

        - Note: It can be useful to preserve the data in a soon-to-be-deleted
          scene by re-attaching one or more of its nodes to a different scene,
          or even directly to the [SceneTree](../../classes/class_scenetree.md).

    - Processing stops.

        - Pro: No nodes means no processing, physics processing, or input
          handling. The CPU is available to work on the new scene's contents.

        - Con: Those nodes' processing and input handling no longer operate.
          Not a problem if using the updated data is unnecessary.

2. **Hide the existing scene.** By changing the visibility or collision
   detection of the nodes, you can hide the entire node sub-tree from the
   player's perspective. Use

    - Memory still exists.

        - Pro: You can still access the data if needed.

        - Pro: There's no need to move any more nodes around to save data.

        - Con: More data is being kept in memory, which will be become a problem
          on memory-sensitive platforms like web or mobile.

    - Processing continues.

        - Pro: Data continues to receive processing updates, so the scene will
          keep any data within it that relies on delta time or frame data
          updated.

        - Pro: Nodes are still members of groups (since groups belong to the

        - Con: The CPU's attention is now divided between both scenes. Too much
          load could result in low frame rates. You should be sure to test
          performance as you go to ensure the target platform can support the
          load from this approach.

3. **Remove the existing scene from the tree.** Assign a variable
   to the existing scene's root node. Then use
   scene from the tree. To attach it later, use

    - Memory still exists (similar pros/cons as hiding it from view).

    - Processing stops (similar pros/cons as deleting it completely).

    - Pro: This variation of "hiding" it is much easier to show/hide. Rather
      than potentially keeping track of multiple changes to the scene, you
      only need to call the add/remove_child methods. This is similar to
      disabling game objects in other engines.

    - Con: Unlike with hiding it from view only, the data contained within
      the scene will become stale if it relies on delta time, input, groups,
      or other data that is derived from [SceneTree](../../classes/class_scenetree.md)
      access.

There are also cases where you may wish to have many scenes present at the same
time, such as adding your own singleton at runtime, or preserving
a scene's data between scene changes (adding the scene to the root node).


```gdscript
get_tree().root.add_child(scene)
```


```csharp
GetTree().Root.AddChild(scene);
```

Another case may be displaying multiple scenes at the same time using
rendering different content in different parts of the screen (e.g. minimaps,
split-screen multiplayer).

Each option will have cases where it is best appropriate, so you must examine
the effects of each approach, and determine what path best fits your unique
situation.

Related: [Scripting hub](../../../Topic%20Hubs/Scripting.md) · [Library index](../../../INDEX.md) · [Viewport](../../classes/class_viewport.md) · [SceneTree](../../classes/class_scenetree.md) · [CanvasItem](../../classes/class_canvasitem.md) · [Node](../../classes/class_node.md) · [SubViewportContainer](../../classes/class_subviewportcontainer.md)
