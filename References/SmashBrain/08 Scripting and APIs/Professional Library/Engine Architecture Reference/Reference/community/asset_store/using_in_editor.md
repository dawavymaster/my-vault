---
title: "Godot 4.7 - Using the Asset Store in the Engine"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "asset-store"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "community/asset_store/using_in_editor.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/using_in_editor.rst) · [Unmodified local source](../../../Source%20Files/community/asset_store/using_in_editor.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Using the Asset Store in the Engine



## Accessing it


The Asset Store can be accessed from within Godot from the project manager.


[Source image: asset_store_editor_projects.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_editor_projects.webp)


As well as within the editor.


[Source image: asset_store_editor_workspace.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_editor_workspace.webp)


The Project Manager's `Asset Store` tab will only display assets that are
standalone projects. This is denoted on the Asset Store with the *Template* tag.

The editor's `Asset Store` tab will only display assets that are *not* standalone
projects. In other words, it will display assets from all categories except *Templates*.

If this is the first time you've ever needed the engine to access the internet,
you'll need to click the `Go Online` button.


[Source image: go_online.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/go_online.webp)



## Downloading and installing assets


Click on an asset, and Godot will fetch info about it from the Asset Store. Once
it's finished, you will see a window similar to what the Asset Store website looks
like, with some differences:


[Source image: asset_store_editor.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_editor.webp)


Similarly to the web version of the Asset Store, here you can search for assets by
category or name, and sort them by things such as name or edit date. Unlike when
using the web frontend, the search results are updated in real-time (you do not have
to press `Search` after every change to your search query for the changes to
take effect).

When you click on an asset, you will see more information about it.


[Source image: asset_store_editor_asset.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_editor_asset.webp)


If you click on the `Download` button, Godot will fetch an archive of the asset,
and will track download progress of it at the bottom of the editor window. If
the download fails, you can retry it using the `Retry` button.

When it finishes downloading, the Configure Asset window will open automatically.


[Source image: asset_store_editor_configure.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_editor_configure.webp)


Here you can see a list of all the files that will be installed. If you click on the
arrow on the top left, it will open a window where you can tick off any of the files
that you do not wish to install. Any files that can't be installed will be shown in
red, and hovering over them will show you a message stating why it cannot be
installed.


[Source image: asset_store_editor_installer_error.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_editor_installer_error.webp)


Once you are done, you can press the `Install` button, which will unzip all the
files in the archive, and import any assets contained in it, such as images or
3D models. Once this is done, you should see a message stating that the package
installation is complete.


[Source image: asset_store_editor_installer_success.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/community/asset_store/img/asset_store_editor_installer_success.webp)


You may also use the `Import` button to import asset archives obtained
elsewhere (such as downloading them directly from the Asset Store web frontend),
which will take you through the same package installation procedure as with the
assets downloaded directly via Godot that we just covered.

Related: [Asset Store hub](../../../Topic%20Hubs/Asset%20Store.md) · [Library index](../../../INDEX.md)
