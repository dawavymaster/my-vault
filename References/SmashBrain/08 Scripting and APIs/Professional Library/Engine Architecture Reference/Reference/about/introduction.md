---
title: "Godot 4.7 - Introduction"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "about"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "about/introduction.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/about/introduction.rst) · [Unmodified local source](../../Source%20Files/about/introduction.rst) · [CC-BY-3.0 license](../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Introduction



```gdscript
func _ready():
    print("Hello world!")
```


```csharp
public override void _Ready()
{
    GD.Print("Hello world!");
}
```

Welcome to the official documentation of **Godot Engine**, the free and open source
community-driven 2D and 3D game engine! Behind this mouthful, you will find a
powerful yet user-friendly tool that you can use to develop any kind of game,
for any platform and with no usage restriction whatsoever.

This page gives a broad overview of the engine and of this documentation,
so that you know where to start if you are a beginner or
where to look if you need information on a specific feature.


## Before you start


The [Tutorials and resources](../community/tutorials.md) page lists
video tutorials contributed by the community. If you prefer video to text,
consider checking them out. Otherwise, [Getting Started](https://docs.godotengine.org/en/4.7/getting_started/introduction/index.html)
is a great starting point.

In case you have trouble with one of the tutorials or your project,
you can find help on the various [Community channels](https://godotengine.org/community/),
especially the Godot [Discord](https://discord.gg/godotengine) community and
[Forum](https://forum.godotengine.org/).


## About Godot Engine


A game engine is a complex tool and difficult to present in a few words.
Here's a quick synopsis, which you are free to reuse
if you need a quick write-up about Godot Engine:

    Godot Engine is a feature-packed, cross-platform game engine to create 2D
    and 3D games from a unified interface. It provides a comprehensive set of
    common tools, so that users can focus on making games without having to
    reinvent the wheel. Games can be exported with one click to a number of
    platforms, including the major desktop platforms (Linux, macOS, Windows),
    mobile platforms (Android, iOS), as well as Web-based platforms and consoles.

    Godot is completely free and open source under the [permissive MIT
    license](complying_with_licenses.md). No strings attached, no royalties,
    nothing. Users' games are theirs, down to the last line of engine code.
    Godot's development is fully independent and community-driven, empowering
    users to help shape their engine to match their expectations.
    It is supported by the [Godot Foundation](https://godot.foundation/)
    not-for-profit.



## Organization of the documentation


This documentation is organized into several sections:

- **About** contains this introduction as well as
  information about the engine, its history, its licensing, authors, etc. It
  also contains the [doc_faq](faq.md).
- **Getting Started** contains all necessary information on using the engine to
  make games. It starts with the [doc_getting_started_intro](https://docs.godotengine.org/en/4.7/getting_started/introduction/index.html) section which
  should be the entry point for all new users. **This is the best place to start
  if you're new!**
- The **Manual** can be read or referenced as needed,
  in any order. It contains feature-specific tutorials and documentation.
- **Engine details** contains sections intended for advanced users and contributors,
  with information on compiling the engine, working on the editor,
  or developing C++ modules.
- **Community** is dedicated to the life of Godot's community and contains a list of
  recommended third-party tutorials and materials outside of this documentation.
  It also provides details on the Asset Store. It also used to list Godot
  communities, which are now listed on the [Godot website](https://godotengine.org/community/).
- Finally, the **Class reference** documents the full Godot API,
  also available directly within the engine's script editor.
  You can find information on all classes, functions, signals and so on here.

In addition to this documentation, you may also want to take a look at the
various [Godot demo projects](https://github.com/godotengine/godot-demo-projects).


## About this documentation


Members of the Godot Engine community continuously write, correct, edit, and
improve this documentation. We are always looking for more help. You can also
contribute by opening Github issues or translating the documentation into your language.
If you are interested in helping, see [How to contribute](https://contributing.godotengine.org/en/latest/organization/how_to_contribute.html)
and [Writing documentation](https://contributing.godotengine.org/en/latest/documentation/manual/index.html),
or get in touch with the [Documentation team](https://godotengine.org/teams/#documentation)
on [Godot Contributors Chat](https://chat.godotengine.org/).

All documentation content is licensed under the permissive Creative Commons Attribution 3.0
([CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)) license,
with attribution to "*Juan Linietsky, Ariel Manzur, and the Godot Engine community*"
unless otherwise noted.

*Have fun reading and making games with Godot Engine!*

Related: [About hub](../../Topic%20Hubs/About.md) · [Library index](../../INDEX.md) · [Tutorials and resources](../community/tutorials.md) · [Complying with licenses](complying_with_licenses.md) · [Frequently asked questions](faq.md)
