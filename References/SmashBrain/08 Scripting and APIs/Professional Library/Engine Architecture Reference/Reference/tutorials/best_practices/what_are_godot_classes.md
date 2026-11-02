---
title: "Godot 4.7 - Applying object-oriented principles in Godot"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "best-practices"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/best_practices/what_are_godot_classes.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/best_practices/what_are_godot_classes.rst) · [Unmodified local source](../../../Source%20Files/tutorials/best_practices/what_are_godot_classes.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Applying object-oriented principles in Godot


The engine offers two main ways to create reusable objects: scripts and scenes. Neither of these
technically define classes under the hood.

Still, many best practices using Godot involve applying object-oriented programming principles to
the scripts and scenes that compose your game. That is why it's useful to understand how we can
think of them as classes.

This guide briefly explains how scripts and scenes work in the engine's core to help you understand
how they work under the hood.


## How scripts work in the engine


The engine provides built-in classes like [Node](../../classes/class_node.md). You can extend those to create
derived types using a script.

These scripts are not technically classes. Instead, they are resources that tell the engine a
sequence of initializations to perform on one of the engine's built-in classes.

Godot's internal classes have methods that register a class's data with a [ClassDB](../../classes/class_classdb.md). This database provides runtime access to class information. `ClassDB` contains
information about classes like:

- Properties.
- Methods.
- Constants.
- Signals.

This `ClassDB` is what objects check against when performing an operation like accessing a
property or calling a method. It checks the database's records and the object's base types' records
to see if the object supports the operation.

Attaching a [Script](../../classes/class_script.md) to your object extends the methods, properties, and signals
available from the `ClassDB`.


**Note:** 


    Even scripts that don't use the `extends` keyword implicitly inherit from the engine's base
    `extends` keyword from code. Since they extend `RefCounted` though, you cannot attach them to
    a [Node](../../classes/class_node.md).


## Scenes


The behavior of scenes has many similarities to classes, so it can make sense to think of a scene as
a class. Scenes are reusable, instantiable, and inheritable groups of nodes. Creating a scene is
similar to having a script that creates nodes and adds them as children using `add_child()`.

We often pair a scene with a scripted root node that makes use of the scene's nodes. As such,
the script extends the scene by adding behavior through imperative code.

The content of a scene helps to define:

- What nodes are available to the script.
- How they are organized.
- How they are initialized.
- What signal connections they have with each other.

Why is any of this important to scene organization? Because instances of scenes *are* objects. As a
result, many object-oriented principles that apply to written code also apply to scenes: single
responsibility, encapsulation, and others.

The scene is *always an extension of the script attached to its root node*, so you can interpret it
as part of a class.

Most of the techniques explained in this best practices series build on this point.

Related: [Best Practices hub](../../../Topic%20Hubs/Best%20Practices.md) · [Library index](../../../INDEX.md) · [Node](../../classes/class_node.md) · [ClassDB](../../classes/class_classdb.md) · [Script](../../classes/class_script.md) · [RefCounted](../../classes/class_refcounted.md)
