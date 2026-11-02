---
title: "Remote Asset Libraries"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/asset_libraries/remote_asset_libraries.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/remote_asset_libraries.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/remote_asset_libraries.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Remote Asset Libraries

Section anchor. ^rst-f0781db1198761c8

A *Remote Asset Library* is an [Asset Library](introduction.md#^rst-da544a4e72758b28) with a few extra files,
stored on a server so that it can be accessed remotely.

In this case, "Remote" means "reached through a network connection".
It can be served from your own computer, it doesn't have to be far away.

A few examples:

- The online part of Blender's [Essentials](../../editors/preferences/asset_libraries.md#^rst-9c5822bd5d74345f) asset library.
- A set of Geometry Nodes assets published by an independent creator for their supporters.
- The inventory of a furniture store, for kit-bashing or trying out in a 3D scan of your living room.

## Downloading Assets

Section anchor. ^rst-08fe336588a2e86b

Assets can be downloaded from wherever they are shown, for example:

- Asset Browser: right-click and choose "Download Asset".
- Asset Shelf: click the download button shown when you hover the mouse over the asset.
- 'Add' menu for Compositor Nodes: right-click the menu item for the asset, and choose 'Download Asset'.

Assets are downloaded to the [local cache directory](../../advanced/blender_directory_layout.md#^rst-b175bf411514da62). They are typically not meant for editing,
as they are typically stripped down of all niceties to make the download as small as possible.
To browse the asset cache, for example to remove asset files you once downloaded but no longer want,
right-click on an asset in the Asset Browser and choose 'Open File Location'.

## Limitations

Section anchor. ^rst-bce152dae148f842

The following limitations apply to remote asset libraries:

- Each `.blend` file should be **independent**. Any external dependency,
such as `.png` files for textures, must be [packed](../blend/packed_data.md#^rst-7273a3e12e2cff40) into the blend file.
It is fine if the `.blend` file contains multiple assets.
The important thing is that *when the* `.blend` *file is downloaded,
the assets in it should be usable without needing to download any other file*.
- Blender does not have the concept of **asset versions**. This means that after downloading an asset,
Blender can only detect whether the remote library has the same or a different file.
It could be an updated version, or they may have rolled back to an older version.
It's also possible that the `.blend` file was somehow modified after downloading it.
The only thing Blender knows is whether they are the same or not.

## Ingredients of a Remote Asset Library

Section anchor. ^rst-ea1473ee3d294235

A Remote Asset Library consists of the following ingredients:

1. **The assets.** These are `.blend` files with one or more [assets](introduction.md#^rst-86609f8b6f9cbc5c) in each file.
    Each `.blend` file needs to be independent of any other file,
    so no linking between files, and pack textures and other external files.
    Basically: to get an asset, it should be enough to only download the `.blend` file.
1. **The Listing.** These are `.json` files that Blender can create,
    describing which assets are available in the library. This listing also contains the catalogs.
1. **Preview Images.** These are the optional preview images shown to users in the asset browser and asset shelves.
    Should be at least 256x256 pixels and must use a WebP (preferred) or PNG format.
    While generating the listing, Blender will export the preview images to WebP files.

## Creating a Remote Asset Library

Section anchor. ^rst-4c9f743255484754

A *remote* library can be any directory containing `.blend` files with assets,
like a regular [asset library](introduction.md#^rst-da544a4e72758b28).
It just needs a set of files called the **asset listing**, which Blender can generate.

From the asset library directory, run this command in a [terminal](../../advanced/command_line/launch/index.md#^rst-acabb9b59f51ebb3):

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/remote_asset_libraries.rst#L75).

These can also be combined into one command:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/remote_asset_libraries.rst#L82).

This command should be run any time an asset or asset catalog changes.
This includes edits (even re-saving the file), removing assets, or creating new assets.

After the listing generator has run, edit the `_asset-library-meta.json` file (any plain text editor will do),
to update the asset library's name & contact information:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/remote_asset_libraries.rst#L92).

Re-running the listing generator will retain this information, so you should only need to edit this once.

## Serving a Remote Asset Library

Section anchor. ^rst-8aec6b91f7527fb0

For testing, run any of these commands from the asset library directory:

- **Blender:**
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/remote_asset_libraries.rst)
- **Python:**
`python3 -m http.server`
- **PicoHTTP:**
Download [picohttp](https://gitlab.com/dr.sybren/picohttp/-/releases) and run `picohttp`.

For actually serving the files, any static web server ([nginx](https://nginx.org/), [Apache](https://httpd.apache.org/)) will do.

## Creating Assets for Specific Versions of Blender

Section anchor. ^rst-0fb49653bc5b1595

Assets in online libraries can target Blender versions, as long as they are stored in different
files. For example, an asset originally made for Blender 5.2 can sit next to one for Blender 5.3.
This works by saving the new version in another blend file, with `@b5_3` added to its name:

- `my_asset.blend`: the original asset for Blender 5.2.
- `my_asset@b5_3.blend`: its replacement for Blender 5.3.

When the library listing is generated (see above), it will mark the assets from `my_asset.blend`
to be used until (but not including) Blender 5.3, and the assets in `my_asset@b5_3.blend` for 5.3
onwards.

This can be extended indefinitely: a third file `my_asset@b47_0.blend` will become available in
Blender 47.0, and the assets in `my_asset@b5_3.blend` will then be used before that version.

## Requirements to the Web Server

Section anchor. ^rst-c9af4e85f90eef48

Whatever web server is used, it MUST provide the following:

- Indicate the size of each file in the `Content-Length` response header.
- Ignore query string parameters when serving static files.
So [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/remote_asset_libraries.rst) should just serve the file `some_file.blend`
(without [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/remote_asset_libraries.rst) in the filename).

It is highly recommended, but not required,
to support [conditional requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests) via either the `Last-Modified` / `If-Modified-Since` headers,
and/or the `ETag`/`If-None-Match` headers.

This will greatly reduce the bandwidth used by Blender's periodic syncing of the asset listing.
When that listing did not change, the server will just return `304 Not Modified`
instead of re-transferring the files.

Reference anchor: `asset-library-access-token`. ^rst-ead90f3b97328b43

## Access Token

Section anchor. ^rst-31d9c1794c60b5a0

Similarly to [Extensions repositories](../../advanced/extensions/creating_repository/dynamic_repository.md#^rst-3f16bed7089f4653), some remote asset libraries may require authentication.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/remote_asset_library-token.png).
> Figure option: :scale: 50%
The user can specify an `access token` for an asset library as part of its advanced settings.

## Distributing as an Extension

Section anchor. ^rst-daa2e856906fb47b

An asset library hosted online can also be distributed as an [extension](../../advanced/extensions/asset_libraries.md#^rst-77929f9c3ed5321a).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/remote_asset_libraries.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/asset_libraries/remote_asset_libraries.html)
