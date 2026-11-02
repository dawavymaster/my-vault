---
title: "Godot 4.7 - Groups"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "scripting"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/scripting/groups.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/groups.rst) · [Unmodified local source](../../../Source%20Files/tutorials/scripting/groups.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Groups


Groups in Godot work like tags in other software. You can add a node to as many
groups as you want. Then, in code, you can use the SceneTree to:

- Get a list of nodes in a group.
- Call a method on all nodes in a group.
- Send a notification to all nodes in a group.

This is a useful feature to organize large scenes and decouple code.



## Managing groups


Groups are created by adding a node to a new group name, and likewise they are
removed by removing all nodes from a given group.

There are two ways to add/remove nodes to groups:

- During design, by using the Groups dock in the editor, or the Groups tab in the Globals dock in project settings.
- During execution, by calling [Node.add_to_group()](../../classes/class_node.md)
  or [Node.remove_from_group()](../../classes/class_node.md).


**Tip:** 


    While not strictly required, it's recommended to use the `snake_case` naming
    convention for group names.


### Using the Groups dock


You can create new groups using the Groups dock.


[Source image: groups_dock.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/img/groups_dock.webp)


Select a node in the Scene dock then click the add button with the + symbol.


[Source image: groups_add_new_group_button.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/img/groups_add_new_group_button.webp)


You should now see the Create New Group modal appear. Write the group name in the field.

You can optionally mark the option "Global", which will make the group visible project-wide,
and able to be reused in any project scene. This will also allow you to give it a description.

When done, press Ok to create it.


[Source image: groups_add_new_group_modal.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/img/groups_add_new_group_modal.webp)


You should see the new groups appear in the Groups dock under Scene Groups if the Global option was
unmarked, or under Global Groups if that option was marked.

A selected Node from the Scene dock can be added into groups by marking the checkbox on the left side
of the groups in the Groups dock. The node you had selected when creating a new group will be automatically checked.


[Source image: groups_dock_with_created_groups.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/img/groups_dock_with_created_groups.webp)


All groups present in the project that were marked as Global, created from any scene, will be visible under Global Groups.

Any other group derived from nodes in the current scene will appear under Scene Groups.


**Warning:** The same underlying logic is used for both Global and Scene groups.

             Groups with the same name are considered one and the same. This feature is purely organizational.


[Source image: groups_node_tab_with_multiple_types_of_groups.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/img/groups_node_tab_with_multiple_types_of_groups.webp)


You can manage Global Groups in the Groups tab of the Globals dock, inside Project Settings. There, you will be able to add new
global groups, or change existing groups' names and descriptions.


[Source image: groups_global_groups_settings.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/img/groups_global_groups_settings.webp)



### Using code


You can also manage groups from scripts. The following code adds the node to
which you attach the script to the `guards` group as soon as it enters the
scene tree.


```gdscript
func _ready():
    add_to_group("guards")
```


```csharp
public override void _Ready()
{
    base._Ready();

    AddToGroup("guards");
}
```

Imagine you're creating an infiltration game. When an
enemy spots the player, you want all guards and robots to be on alert.

In the fictional example below, we use `SceneTree.call_group()` to alert all
enemies that the player was spotted.


```gdscript
func _on_player_spotted():
    get_tree().call_group("guards", "enter_alert_mode")
```


```csharp
public void _OnPlayerDiscovered()
{
    GetTree().CallGroup("guards", "enter_alert_mode");
}
```

The above code calls the function `enter_alert_mode` on every member of the
group `guards`.

To get the full list of nodes in the `guards` group as an array, you can call
<class_SceneTree_method_get_nodes_in_group>`:


```gdscript
var guards = get_tree().get_nodes_in_group("guards")
```


```csharp
var guards = GetTree().GetNodesInGroup("guards");
```

The [SceneTree](../../classes/class_scenetree.md) class provides many more useful methods
to interact with scenes, their node hierarchy, and groups. It allows you to
switch scenes easily or reload them, quit the game or pause and unpause it. It
also provides useful signals.

Related: [Scripting hub](../../../Topic%20Hubs/Scripting.md) · [Library index](../../../INDEX.md) · [Node](../../classes/class_node.md) · [SceneTree](../../classes/class_scenetree.md)
