---
title: "Working Limits"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/limits.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/limits.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/limits.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Working Limits

Section anchor. ^rst-3c4f994f59b5568a

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/limits.rst#L6).

## Space

Section anchor. ^rst-3d48bbad1496c2f6

While object positions, vertex locations are not clamped, larger values become increasingly imprecise.
To get an idea of the precision you can work with using different scales.
Here's a table of scales and their associated accuracy:

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/limits.rst#L21).

:10: 1/1,048,576\ <sup>th</sup>
:100: 1/131,072\ <sup>th</sup>
:1,000: 1/16,384\ <sup>th</sup>
:10,000: 1/1,024\ <sup>th</sup>
:100,000: 1/128\ <sup>th</sup>
:1,000,000: 1/16\ <sup>th</sup>

**Hint**
For a rough rule of thumb, values within -5,000/+5,000 are typically reliable (range of 10,000).
Internally *single precision* floating-point calculations are used.

## Time

Section anchor. ^rst-5603395861a76a4d

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/limits.rst#L52).

The maximum number of frames for each scene is currently 1,048,574, and allows for continuous shots for durations of:

:24 fps: 12 hours, 8 minutes.
:25 fps: 11 hours, 39 minutes.
:30 fps: 9 hours, 42 minutes.
:60 fps: 4 hours, 51 minutes.

**Note**
In practice, a finished work is typically composed of output from many scenes.
So this limit does not prevent you from creating longer works.

## Text Fields

Section anchor. ^rst-80cb0dd4c865cc9d

Fixed strings are used internally, and while it is not useful to list all limits, here are some common limits.
*Used for data-block names, modifiers, vertex groups, UV layers...*

- :directory: 767
- :file-name: 255
- :file-path: 1023
- :identifier: 63

**Note**
Multi-byte encoding means some Unicode characters use more than a single ASCII character.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/limits.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/limits.html)
