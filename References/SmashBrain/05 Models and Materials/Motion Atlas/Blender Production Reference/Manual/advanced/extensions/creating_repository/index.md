---
title: "Creating an Extensions Repository"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/extensions/creating_repository/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/creating_repository/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/creating_repository/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `extensions-create_repo-index`. ^rst-3dec74a1f96c3ec1

# Creating an Extensions Repository

Section anchor. ^rst-7d9236566f1f9674

Third party sites that wish to support extensions in Blender can do so in several ways, in order of complexity:

- [Static](static_repository.md):
Host a static JSON file listing all the packages of your repository.
- [Dynamic](dynamic_repository.md):
Serve the JSON file on-demand based on the Blender version and platform.
- [Platform ](https://projects.blender.org/infrastructure/extensions-website):
Fork the entire Extensions Website to create your own.

## Tags and Translations

Section anchor. ^rst-7730dcab37736b2e

If you are planning to use a different set of [tags](../tags.md#^rst-6f15d457b3f0a970) than the ones used by
Blender Extensions Platform, remember to submit a pull request to
[tags.py ](https://projects.blender.org/blender/blender/src/scripts/modules/_bpy_internal/extensions/tags.py).

This way they can be shown translated within Blender.

## Sub-Pages

Section anchor. ^rst-43ea7ed8fee66a78

**Contents**
> Contents option: :maxdepth: 1
- [Static Repository](static_repository.md)
- [Dynamic Repository](dynamic_repository.md)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/creating_repository/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/extensions/creating_repository/index.html)
