---
title: "Godot 4.7 - Introduction"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "best-practices"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/best_practices/introduction_best_practices.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/best_practices/introduction_best_practices.rst) · [Unmodified local source](../../../Source%20Files/tutorials/best_practices/introduction_best_practices.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Introduction


This series is a collection of best practices to help you work efficiently with
Godot.

Godot allows for a great amount of flexibility in how you structure a project's
codebase and break it down into scenes. Each approach has its pros and
cons, and they can be hard to weigh until you've worked with the engine for long enough.

There are always many ways to structure your code and solve specific programming
problems. It would be impossible to cover them all here.

That is why each article starts from a real-world problem. We will break down
each problem in fundamental questions, suggest solutions, analyze the pros and
cons of each option, and highlight the best course of action for the problem at hand.

You should start by reading [doc_what_are_godot_classes](what_are_godot_classes.md). It explains how
Godot's nodes and scenes relate to classes and objects in other
Object-Oriented programming languages. It will help you make sense of the rest of the series.


**Note:** 


   The best practices in Godot rely on Object-Oriented design principles. We
   use tools like the [single responsibility
  ](https://en.wikipedia.org/wiki/Single_responsibility_principle) principle and
   [encapsulation](https://en.wikipedia.org/wiki/Encapsulation_(computer_programming)).

Related: [Best Practices hub](../../../Topic%20Hubs/Best%20Practices.md) · [Library index](../../../INDEX.md) · [Applying object-oriented principles in Godot](what_are_godot_classes.md)
