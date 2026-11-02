---
title: "Godot 4.7 - When and how to avoid using nodes for everything"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "best-practices"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/best_practices/node_alternatives.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/best_practices/node_alternatives.rst) · [Unmodified local source](../../../Source%20Files/tutorials/best_practices/node_alternatives.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# When and how to avoid using nodes for everything


Nodes are cheap to produce, but even they have their limits. A project may
have tens of thousands of nodes all doing things. The more complex their
behavior though, the larger the strain each one adds to a project's
performance.

Godot provides more lightweight objects for creating APIs which nodes use.
Be sure to keep these in mind as options when designing how you wish to build
your project's features.

1. [Object](../../classes/class_object.md): The ultimate lightweight object, the original
   Object must use manual memory management. With that said, it isn't too
   difficult to create one's own custom data structures, even node structures,
   that are also lighter than the [Node](../../classes/class_node.md) class.

   - **Example:** See the [Tree](../../classes/class_tree.md) node. It supports a high level
     of customization for a table of content with an arbitrary number of
     rows and columns. The data that it uses to generate its visualization
     though is actually a tree of [TreeItem](../../classes/class_treeitem.md) Objects.

   - **Advantages:** Simplifying one's API to smaller scoped objects helps improve
     its accessibility and improve iteration time. Rather than working with the
     entire Node library, one creates an abbreviated set of Objects from which
     a node can generate and manage the appropriate sub-nodes.


**Note:** 


       One should be careful when handling them. One can store an Object
       into a variable, but these references can become invalid without warning.
       For example, if the object's creator decides to delete it out of nowhere,
       this would trigger an error state when one next accesses it.

2. [RefCounted](../../classes/class_refcounted.md): Only a little more complex than Object.
   They track references to themselves, only deleting loaded memory when no
   further references to themselves exist. These are useful in the majority of
   cases where one needs data in a custom class.

   - **Example:** See the [FileAccess](../../classes/class_fileaccess.md) object. It functions
     just like a regular Object except that one need not delete it themselves.

   - **Advantages:** same as the Object.

3. [Resource](../../classes/class_resource.md): Only slightly more complex than RefCounted.
   They have the innate ability to serialize/deserialize (i.e. save and load)
   their object properties to/from Godot resource files.

   - **Example:** Scripts, PackedScene (for scene files), and other types like
     each of the [AudioEffect](../../classes/class_audioeffect.md) classes. Each of these
     can be saved and loaded, therefore they extend from Resource.

   - **Advantages:** Much has
     on [Resource](../../classes/class_resource.md)'s advantages over traditional data
     storage methods. In the context of using Resources over Nodes though,
     their main advantage is in Inspector-compatibility. While nearly as
     lightweight as Object/RefCounted, they can still display and export
     properties in the Inspector. This allows them to fulfill a purpose much
     like sub-Nodes on the usability front, but also improve performance if
     one plans to have many such Resources/Nodes in their scenes.

Related: [Best Practices hub](../../../Topic%20Hubs/Best%20Practices.md) · [Library index](../../../INDEX.md) · [Object](../../classes/class_object.md) · [Node](../../classes/class_node.md) · [Tree](../../classes/class_tree.md) · [TreeItem](../../classes/class_treeitem.md) · [RefCounted](../../classes/class_refcounted.md) · [FileAccess](../../classes/class_fileaccess.md) · [Resource](../../classes/class_resource.md) · [AudioEffect](../../classes/class_audioeffect.md) · [Resources](../scripting/resources.md)
