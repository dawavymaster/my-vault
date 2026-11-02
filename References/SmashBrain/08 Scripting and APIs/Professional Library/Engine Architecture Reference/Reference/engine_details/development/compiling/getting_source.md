---
title: "Godot 4.7 - Getting the source"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "development"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/development/compiling/getting_source.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/development/compiling/getting_source.rst) · [Unmodified local source](../../../../Source%20Files/engine_details/development/compiling/getting_source.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Getting the source




## Downloading the Godot source code


Before [getting into the SCons build system](introduction_to_the_buildsystem.md)
and compiling Godot, you need to actually download the Godot source code.

The source code is available on [GitHub](https://github.com/godotengine/godot)
and while you can manually download it via the website, in general you want to
do it via the `git` version control system.

If you are compiling in order to make contributions or pull requests, you should
follow the instructions from the [Pull request workflow](https://contributing.godotengine.org/en/latest/organization/pull_requests/creating_pull_requests.html) page.

If you don't know much about `git` yet, there are a great number of
[tutorials](https://git-scm.com/book) available on various websites.

In general, you need to install `git` and/or one of the various GUI clients.

Afterwards, to get the latest development version of the Godot source code
(the unstable `master` branch), you can use `git clone`.

If you are using the `git` command line client, this is done by entering
the following in a terminal:


```text
git clone https://github.com/godotengine/godot.git
# You can add the --depth 1 argument to omit the commit history (shallow clone).
# A shallow clone is faster, but not all Git operations (like blame) will work.
```

For any stable release, visit the [release page](https://github.com/godotengine/godot/releases)
and click on the link for the release you want.
You can then download and extract the source from the download link on the page.

With `git`, you can also clone a stable release by specifying its branch or tag
after the `--branch` (or just `-b`) argument:


```text
# Clone the continuously maintained stable branch (`4.7` as of writing).
git clone https://github.com/godotengine/godot.git -b 4.7

# Clone the `4.7-stable` tag. This is a fixed revision that will never change.
git clone https://github.com/godotengine/godot.git -b 4.7-stable

# After cloning, optionally go to a specific commit.
# This can be used to access the source code at a specific point in time,
# e.g. for development snapshots, betas and release candidates.
cd godot
git checkout f4af8201bac157b9d47e336203d3e8a8ef729de2
```

The [maintenance branches](https://github.com/godotengine/godot/branches/all)
are used to release further patches on each minor version.

You can get the source code for each release and pre-release in `.tar.xz` format from
[godotengine/godot-builds on GitHub](https://github.com/godotengine/godot-builds/releases).
This lacks version control information but has a slightly smaller download size.

After downloading the Godot source code,
you can [continue to compiling Godot](introduction_to_the_buildsystem.md).

Related: [Development hub](../../../../Topic%20Hubs/Development.md) · [Library index](../../../../INDEX.md) · [Introduction to the buildsystem](introduction_to_the_buildsystem.md)
