---
title: "Godot 4.7 - Frequently asked questions"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "asset-store"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "community/asset_store/faq.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/faq.rst) · [Unmodified local source](../../../Source%20Files/community/asset_store/faq.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Frequently asked questions



## General store questions



### I found a bug in the store website, where do I report it?


Please report it in the [asset store tracker repository](https://github.com/godotengine/godot-asset-store-tracker).


### Is there anywhere I can suggest new features or improvements to the store itself?


Yes! Please open an issue in the [asset store tracker repository](https://github.com/godotengine/godot-asset-store-tracker).


### How do I report an asset for theft/copyright infringement/malicious code?


At the bottom of the assets page, below the panel on the right, there is a
"Flag This Asset" button. You **must** be logged in to use it.


### I can't find an addon I download before when this was the Asset Library, was everything old removed?


While the Asset Store is the successor to the Asset Library, assets from there were
not moved over automatically. If you don't see it, the author didn't re-upload it.
For now, the [Asset Library website](https://godotengine.org/asset-library/asset)
is still online, and you can download it there.


## Asset submission questions



### Can I charge money for my assets?


Not currently, however that is planned and on the [roadmap](https://store.godotengine.org/roadmap/).


### I consider my addon in the early alpha or beta stage of development, can I upload it?


Yes. You are allowed to upload your addon even if you feel it hasn't reached 1.0
functionality. However we do ask that whatever releases you put on the store are
functional. For example, say you've only implemented 4 of your 10 features but those
4 do work (doesn't have to be bug free), that is functional. In comparison, an addon
that adds numerous buttons to the editor that don't do anything if you click on them
is non-functional.


### Can I link to a Patreon, Ko-Fi, or other 3rd party site to support development?


Yes. During the submission process you can set up a donate button to link to a
donation site. If you have multiple then you can link the others in the description.


### Can I submit an addon that only works in Godot 3?


Yes.


### I have an addon with a Godot 3 and Godot 4 version, do I submit it twice?


That is what we recommend. Alternatively, you can submit it as a second version for
a single asset, however be aware that may cause confusion among users.


### Is there a size limit?


Yes, a single version of an asset has a maximum size of 1GB.


### Can I upload AI generated assets or code?


Yes, however you must disclose what is AI generated, and how AI was used during the
creation process when submitting the asset.

"AI" refers to any LLM/generative AI model like ChatGPT, Claude, Grok, etc., or any
other models that fulfill the same role.

If you're altering something AI generated, or using something AI generated inside of
something created manually, that still counts and you must disclose it. For example,
if you AI generate an image, and then tweak it manually afterwards. Or if you AI
generate an image and put it inside a human created image, for example an AI
painting in a drawing of a room.

Related: [Asset Store hub](../../../Topic%20Hubs/Asset%20Store.md) · [Library index](../../../INDEX.md)
