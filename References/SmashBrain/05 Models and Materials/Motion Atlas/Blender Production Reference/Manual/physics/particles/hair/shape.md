---
title: "Shape"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/hair/shape.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/shape.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/shape.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Shape

Section anchor. ^rst-abf1505ec3ceef9b

**UI reference**
:Panel:     **Particle System → Hair Shape**
These settings control the shape of hair curves for rendering.

**Strand Shape**
A shape parameter that controls the transition in thickness between the root and tip.
Negative values make the primitive rounded more towards the top,
the value of zero makes the primitive linear,
and positive values make the primitive rounded more towards the bottom.

**Diameter Root**
Multiplier of the hair width at the root.
**Tip**
Multiplier of the hair width at the tip.
**Radius Scale**
Multiplier for the *Root* and *Tip* values. This can be used to change the thickness of the hair.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/shape.rst#L25).

**Close Tip**
Sets the thickness at the tip to zero, even when using a nonzero tip multiplier.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/shape.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/hair/shape.html)
