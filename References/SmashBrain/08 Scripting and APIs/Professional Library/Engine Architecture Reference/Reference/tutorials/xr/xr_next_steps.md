---
title: "Godot 4.7 - Where to go from here"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "xr"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/xr/xr_next_steps.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/xr/xr_next_steps.rst) · [Unmodified local source](../../../Source%20Files/tutorials/xr/xr_next_steps.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Where to go from here


Now that we have the basics covered there are several options to look at for your XR game dev journey:

* You can take a look at the `Advanced topics` section.
* You can look at a number of [XR demos here](https://github.com/godotengine/godot-demo-projects/tree/master/xr).
* You can find 3rd party tutorials on our [Tutorials and resources](../../community/tutorials.md) page.


## Godot OpenXR vendor plugin


The vendor plugin isn't just for [deploying to Android](deploying_to_android.md).
In the vendor plugin, we implement many OpenXR vendor extensions that unlock unique features on certain devices,
or features that are new enough that a standardized implementation is not available yet.

Together with the OpenXR working group we maintain a
[client support matrix](https://github.khronos.org/OpenXR-Inventory/extension_support.html#client_matrix) that lists
all the OpenXR extensions Godot supports and whether they require the vendor plugin.


## XR Toolkits


There are various XR toolkits available that implement more complex XR logic ready for you to use.
We have a `small introduction to Godot XR Tools <doc_introducing_xr_tools>` that you can look at,
a toolkit developed by core contributors of Godot.

There are more toolkits available for Godot:

* [Godot XR handtracking toolkit](https://github.com/RevolNoom/godot_xr_handtracking) (GDScript)
* [Godot XR Kit](https://github.com/patrykkalinowski/godot-xr-kit) (GDScript)
* [Godot XR Tools](https://github.com/godotvr/godot-xr-tools) (GDScript)
* [NXR](https://github.com/stumpynub/NXR) (C#)

Related: [Xr hub](../../../Topic%20Hubs/Xr.md) · [Library index](../../../INDEX.md) · [Tutorials and resources](../../community/tutorials.md) · [Deploying to Android](deploying_to_android.md)
