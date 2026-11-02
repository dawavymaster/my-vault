---
title: "Godot 4.7 - C# global classes"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "scripting"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/scripting/c_sharp/c_sharp_global_classes.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/c_sharp/c_sharp_global_classes.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/scripting/c_sharp/c_sharp_global_classes.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# C# global classes


Global classes (also known as named scripts) are types registered in Godot's
editor so they can be used more conveniently.
using the `class_name` keyword at the top of a script. This page describes how
to achieve the same effect in C#.

- Global classes show up in the *Add Node* and *Create Resource* dialogs.
- If an [exported property](c_sharp_exports.md) is a global class, the
  inspector restricts assignment, allowing only instances of that global class
  or any derived classes.

Global classes are registered with the `[GlobalClass]` attribute.


```csharp
using Godot;

[GlobalClass]
public partial class MyNode : Node
{
}
```


**Warning:** 


    The file name must match the class name in **case-sensitive** fashion.
    For example, a global class named "MyNode" must have a file name of
    `MyNode.cs`, not `myNode.cs`.

The `MyNode` type will be registered as a global class with the same name as the type's name.


[Source image: globalclasses_addnode.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/c_sharp/img/globalclasses_addnode.webp)


The *Select a Node* window for the `MyNode` exported property filters the list
of nodes in the scene to match the assignment restriction.


```csharp
public partial class Main : Node
{
    [Export]
    public MyNode MyNode { get; set; }
}
```


[Source image: globalclasses_exportednode.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/c_sharp/img/globalclasses_exportednode.webp)


If a custom type isn't registered as a global class, the assignment is
restricted to the Godot type the custom type is based on. For example, inspector
assignments to an export of the type `MySimpleSprite2D` are restricted to
`Sprite2D` and derived types.


```csharp
public partial class MySimpleSprite2D : Sprite2D
{
}
```

When combined with the `[GlobalClass]` attribute, the `[Icon]` attribute
allows providing a path to an icon to show when the class is displayed in the
editor.


```csharp
using Godot;

[GlobalClass, Icon("res://Stats/StatsIcon.svg")]
public partial class Stats : Resource
{
    [Export]
    public int Strength { get; set; }

    [Export]
    public int Defense { get; set; }

    [Export]
    public int Speed { get; set; }
}
```


[Source image: globalclasses_createresource.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/c_sharp/img/globalclasses_createresource.webp)


The `Stats` class is a custom resource registered as a global class. [Exporting properties](c_sharp_exports.md) of the
type `Stats` will only allow instances of this resource type to be assigned, and the inspector
will let you create and load instances of this type easily.


[Source image: globalclasses_exportedproperty1.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/c_sharp/img/globalclasses_exportedproperty1.webp)



[Source image: globalclasses_exportedproperty2.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/scripting/c_sharp/img/globalclasses_exportedproperty2.webp)



**Warning:** 


    The Godot editor will hide these custom classes with names that begin with the prefix
    "Editor" in the "Create New Node" or "Create New Scene" dialog windows. The classes
    are available for instantiation at runtime via their class names, but are
    automatically hidden by the editor windows along with the built-in editor nodes used
    by the Godot editor.

Related: [Scripting hub](../../../../Topic%20Hubs/Scripting.md) · [Library index](../../../../INDEX.md) · [GDScript reference](../gdscript/gdscript_basics.md) · [C# exported properties](c_sharp_exports.md)
