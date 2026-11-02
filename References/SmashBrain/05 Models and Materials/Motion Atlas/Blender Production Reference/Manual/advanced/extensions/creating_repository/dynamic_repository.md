---
title: "Creating a Dynamic Extensions Repository"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/extensions/creating_repository/dynamic_repository.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/creating_repository/dynamic_repository.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/creating_repository/dynamic_repository.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `extensions-create_repo-dynamic`. ^rst-c2e88f4ff98934f3

# Creating a Dynamic Extensions Repository

Section anchor. ^rst-09196ef89f3b87a7

A dynamic repository allows you to serve a smaller JSON file with only the latest version
of the extensions which are compatible with the query parameters.
This is only relevant for repositories which contain multiple version of multiple extensions.

For small or personal repositories it is simpler and recommended to use
[static repositories](static_repository.md) instead.

## Listing

Section anchor. ^rst-a446a930483dd50c

To setup a dynamic extensions repository, follow the steps for [static repositories](static_repository.md),
since the format and the listing are the same.

## Query Parameters

Section anchor. ^rst-8580c2f0852980a3

When Blender fetches the extensions listing it passes the following arguments to make sure only
compatible extensions are listed:

- `platform`
- `blender_version`

These arguments are passed as parameters to the server via a query URL:

- :URL: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/creating_repository/dynamic_repository.rst)
- :query URL: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/creating_repository/dynamic_repository.rst)

Reference anchor: `access-token`. ^rst-3f16bed7089f4653

## Access Token

Section anchor. ^rst-0d49e5a37a8c8712

Some repositories may require authentication. The user can specify an `access token` for a repository,
which is passed along with the API request from Blender.

This is passed to the servers via an Authorization header:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/creating_repository/dynamic_repository.rst#L45).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/creating_repository/dynamic_repository.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/extensions/creating_repository/dynamic_repository.html)
