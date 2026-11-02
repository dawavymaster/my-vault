---
title: "Godot 4.7 - Using the Asset Store Website"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "asset-store"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "community/asset_store/using_asset_store_website.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/using_asset_store_website.rst) · [Unmodified local source](../../../Source%20Files/community/asset_store/using_asset_store_website.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using the Asset Store Website



### Overview


As mentioned before, you can access the web frontend of the Asset Store on
[Godot's official website](https://store.godotengine.org).
This is what it looks like when you first visit it:


[Source image: asset_store_website.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_website.webp)



### Searching


The search bar at the top of the page can be used to find assets. You can either
type in the name of something specific you're looking for, or a tag such as `2D`.


[Source image: asset_store_search.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_search.webp)


Note that the search results are not updated in real-time, so you will have to
re-submit the search query each time you change the query settings.

You can also click on any tag a project has to pull up a search of other assets with
that tag.


### Breakdown of an asset


Now let's take a look at what an asset's page looks like and what it contains.


[Source image: asset_store_asset.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_asset.webp)


You'll immediately notice media showing off the asset in the center of the screen.
Below that are 3 tabs, the description, changelog, and reviews.

The panel on the left is where you'll find the asset author, tags, license, source
code link if applicable, download button, and the option to add it to your library
if you're logged in.

If you are logged in, there will be a "Flag this Asset" button below this panel. Use
this to report the asset if there's an issue that may warrant removal, such as
copyright infringement, theft, or impersonation. This is **not** for bug reports
for the asset itself.


### Registering and logging in


In order to upload assets to the Asset Store, leave reviews on assets, and report
assets, you need to login. You do **not** need to be logged in to browse and
download the assets.

The login/registration page can be accessed from any page, just click the button on
the top right of the website, next to the "upload asset" button.


[Source image: login_button.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/login_button.webp)


There are several options for logging in using other accounts you may already have,
such as GitHub and GitLab, or you can create a new account specifically for the
Asset Store.


[Source image: login_options.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/login_options.webp)

Related: [Asset Store hub](../../../Topic%20Hubs/Asset%20Store.md) · [Library index](../../../INDEX.md)
