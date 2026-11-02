---
title: "Godot 4.7 - Scene Unique Nodes"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "scripting"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/scripting/scene_unique_nodes.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/scene_unique_nodes.rst) · [Unmodified local source](../../../Source%20Files/tutorials/scripting/scene_unique_nodes.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Scene Unique Nodes



## Introduction


Using `get_node()` to reference nodes from a script can sometimes be fragile.
If you move a button in a UI scene from one panel to another, the button's node
path changes, and if a script uses `get_node()` with a hard-coded node path,
the script will not be able to find the button anymore.

In situations like this, the node can be turned into a scene
unique node to avoid having to update the script every time
the node's path is changed.


## Creation and usage


There are two ways to create a scene unique node.

In the Scene tree dock, right-click on a node and select
**Access as Unique Name** in the context menu.


[Source image: unique_name.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/img/unique_name.webp)


After selecting the option, the node will now have a percent symbol (**%**) next
to its name in the scene tree:


[Source image: percent.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/img/percent.webp)


You can also do this while renaming the node by adding "%" to the beginning of the name.
Once you confirm, the percent symbol will appear next to its name.

You can now use the node in your script. For example, you can reference it with
a `get_node()` method call by typing the % symbol, followed by the node's
name:



```gdscript
get_node("%RedButton").text = "Hello"
%RedButton.text = "Hello" # Shorter syntax
```


```csharp
GetNode<Button>("%RedButton").Text = "Hello";
```


## Same-scene limitation


A scene unique node can only be retrieved by a node inside the same scene. To
demonstrate this limitation, consider this example **Player** scene that
instances a **Sword** scene:


[Source image: unique_name_scene_instance_example.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/img/unique_name_scene_instance_example.webp)


Here are the results of `get_node()` calls inside the **Player** script:

- `get_node("%Eyes")` returns the **Eyes** node.
- `get_node("%Hilt")` returns `null`.

These are the results of `get_node()` calls inside the **Sword** script:

- `get_node("%Eyes")` returns `null`.
- `get_node("%Hilt")` returns the **Hilt** node.

If a script has access to a node in another scene, it can call `get_node()` on
that node to get scene unique nodes from that node's scene. This also works in a
node path, which avoids multiple `get_node()` calls. Here are two ways to get
the **Hilt** node from the **Player** script using scene unique nodes:

- `get_node("Hand/Sword").get_node("%Hilt")` returns the **Hilt** node.
- `get_node("Hand/Sword/%Hilt")` also returns the **Hilt** node.

Scene unique names don't only work at the end of a node path. They can be used
in the middle to navigate from one node to another. For example, the **Sword** node
is marked as a scene unique node in the **Player** scene, so this is possible:

- `get_node("%Sword/%Hilt")` returns the **Hilt** node.


## Alternatives


Scene unique nodes are a useful tool to navigate a scene. However, there are
some situations where other techniques may be better.

A [Group](groups.md) allows locating a node (or a group of many nodes)
from any other node, no matter what scene the two nodes are located in.

A [Singleton (Autoload)](singletons_autoload.md) is an always loaded node
that can be accessed directly by any node regardless of the scene. These are useful
when some data or functionality is shared globally.

without knowing its full path. This seems similar to a scene unique node, but
this method is able to find nodes in nested scenes, and doesn't require marking
the node in the scene editor in any way. However, this method is slow. Scene
unique nodes are cached by Godot and are fast to retrieve, but each time the
method is called, `find_child()` needs to check every descendant (every child,
grandchild, and so on).

Related: [Scripting hub](../../../Topic%20Hubs/Scripting.md) · [Library index](../../../INDEX.md) · [Groups](groups.md) · [Singletons (Autoload)](singletons_autoload.md) · [Node](../../classes/class_node.md)
