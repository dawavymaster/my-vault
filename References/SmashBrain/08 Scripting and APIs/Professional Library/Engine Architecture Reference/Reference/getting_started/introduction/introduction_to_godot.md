---
title: "Godot 4.7 - Introduction to Godot"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "introduction"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "getting_started/introduction/introduction_to_godot.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/introduction_to_godot.rst) · [Unmodified local source](../../../Source%20Files/getting_started/introduction/introduction_to_godot.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Introduction to Godot


This article is here to help you figure out whether Godot might be a good fit
for you. We will introduce some broad features of the engine to give you a feel
for what you can achieve with it and answer questions such as "what do I need to
know to get started?".

This is by no means an exhaustive overview. We will introduce many more features
in this getting started series.


## What is Godot?


Godot is a general-purpose 2D and 3D game engine designed to support all sorts
of projects. You can use it to create games or applications you can then release
on desktop or mobile, as well as on the web.

You can also create console games with it, although you either need strong
programming skills or a developer to port the game for you.


**Note:** For information about console support, see the [Godot website](https://godotengine.org/consoles/).



## What can the engine do?


Godot was initially developed in-house by an Argentinian game studio. Its
development started in 2001, and the engine was rewritten and improved
tremendously since its open source release in 2014.

Some examples of games created with Godot include Cassette Beasts, PVKK, and
Usagi Shima. As for applications, the open source pixel art drawing program
Pixelorama is powered by Godot, and so is the voxel RPG creator RPG in a Box.
You can find many more examples in the [Official Showcase](https://godotengine.org/showcase/).


[Source figure: introduction_usagi_shima.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/introduction_usagi_shima.webp)


   Usagi Shima


[Source figure: introduction_cassette_beasts.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/introduction_cassette_beasts.webp)


   Cassette Beasts


[Source figure: introduction_pvkk.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/introduction_pvkk.webp)


   PVKK: Planetenverteidigungskanonenkommandant


[Source figure: introduction_rpg_in_a_box.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/introduction_rpg_in_a_box.webp)


   RPG in a Box


## How does it work and look?


Godot comes with a fully-fledged game editor with integrated tools to answer the
most common needs. It includes a code editor, an animation editor, a tilemap
editor, a shader editor, a debugger, a profiler, and more.


[Source image: introduction_editor.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/introduction_editor.webp)


The team strives to offer a feature-rich game editor with a consistent user
experience. While there is always room for improvement, the user interface keeps
getting refined.

Of course, if you prefer, you can work with external programs. We officially
support importing 3D scenes designed in Blender_ and maintain plugins to code in
VSCode_ and Emacs_ for GDScript and C#. We also support Visual Studio for C# on
Windows.


[Source image: introduction_vscode.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/getting_started/introduction/img/introduction_vscode.png)



## Programming languages


Let's talk about the available programming languages.

You can code your games using [GDScript](https://docs.godotengine.org/en/4.7/tutorials/scripting/gdscript/index.html), a
Godot-specific and tightly integrated language with a lightweight syntax, or
These are the two main scripting languages we support.

With the [GDExtension](https://docs.godotengine.org/en/4.7/engine_details/engine_api/gdextension/what_is_gdextension.html) technology, you can also
write gameplay or high-performance algorithms in [C++](https://docs.godotengine.org/en/4.7/tutorials/scripting/cpp/index.html) or
You can use this technology to integrate third-party libraries and other
Software Development Kits (SDK) in the engine.

Of course, you can also directly add modules and features to the engine, as it's
completely free and open source.



## What do I need to know to use Godot?


Godot is a feature-packed game engine. With its thousands of features, there is
a lot to learn. To make the most of it, you need good programming foundations.
While we try to make the engine accessible, you will benefit a lot from knowing
how to think like a programmer first.

Godot relies on the object-oriented programming paradigm. Being comfortable with
concepts such as classes and objects will help you code efficiently in it.

If you are entirely new to programming, GDQuest's *Learn GDScript From Zero*
is a free and open source interactive tutorial for absolute beginners to
learn to program with Godot's GDScript language. It is available as a
[desktop application](https://gdquest.itch.io/learn-godot-gdscript)
or [in the browser](https://gdquest.github.io/learn-gdscript).

We will provide you with more Godot-specific learning resources in

In the next part, you will get an overview of the engine's essential concepts.

Related: [Introduction hub](../../../Topic%20Hubs/Introduction.md) · [Library index](../../../INDEX.md) · [Learning new features](learning_new_features.md)
