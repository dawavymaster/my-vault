---
title: "Maintenance"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: contribute/manual/guides/maintenance_guide.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/maintenance_guide.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/maintenance_guide.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

> Source syntax-highlighting declaration retained as metadata: sh
# Maintenance

Section anchor. ^rst-090b1cdfb4a0fbe6

## Adding/Removing/Moving Files

Section anchor. ^rst-a82f1b4fadfa9166

When RST-files are added or removed the corresponding locale files are added or removed automatically by the update
script. However, if files need to be moved please use this Python script:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/maintenance_guide.rst#L12).

RST-files can then be freely moved and the remap script will move the locale file after:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/maintenance_guide.rst#L16).

It is best to avoid moving/renaming files as this breaks URLs and without this script translators will lose all their
work in these files. Please ask an administrator if you think something should be renamed/moved.

**Note**
This script also works for image file names.

Reference anchor: `about-contribute-guides-release`. ^rst-e05a7c833cb43444

## Release Checklist

Section anchor. ^rst-c8ed2f2db31d0ef3

- Create a release branch (`blender-3.2-release/`)
- Update the splash image: `interface_splash_current.png` in the release branch.
- Increase the `conf.py: blender_version` variable in the trunk version.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/contribute/manual/guides/maintenance_guide.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/contribute/manual/guides/maintenance_guide.html)
