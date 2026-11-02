---
title: "Interior"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/soft_body/forces/interior.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/forces/interior.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/forces/interior.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Interior

Section anchor. ^rst-0fa0963328549c2e

By default, the edges of a soft-body mesh act like springs. This means that,
like a mechanical spring, they can stretch under tension and squeeze under pressure.
Their initial length is also their "ideal" or "rest" length, which they try to return to.

Having edges act like springs is what holds the mesh together. If you were to disable this
behavior (as well as the [Goal](../settings/goal.md)), each vertex would be free
to go anywhere independently of the others, which would stretch the mesh until it's
no longer recognizable.

Having springs along edges alone typically isn't enough, however:
vertices in quads are still free to move towards their diagonal opposite,
potentially collapsing the quad into a line.

You could solve this by creating diagonal edges everywhere, but fortunately,
you don't have to: simply enable the *Stiffness* option to have Blender create
diagonal springs internally. This way, you don't have to change your mesh.

**Table — structured rows**
**Row 1**
**Column 1:**
Reference anchor: `fig-softbody-force-interior-connection`. ^rst-796b5578a5d6c065

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_theory-1.svg).
> Figure option: :width: 180px
> Figure option: :figwidth: 180px
Base springs along edges.

**Column 2:**
Reference anchor: `fig-softbody-force-interior-stiff`. ^rst-c6173621cfebeede

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_theory-2.svg).
> Figure option: :width: 180px
> Figure option: :figwidth: 180px
Additional springs when Stiffness is enabled.

Another method of preventing mesh collapse is applying *Bending Stiffness*,
which adds rotational resistance: making edges try to keep their relative angles.

Both of these methods are described in more detail below. You can configure them,
as well as other settings, in the [Soft Body Edges panel](../settings/edges.md).

## Stiffness

Section anchor. ^rst-07fc74a658c70ead

To show the effect of the Stiffness setting, we will drop two cubes onto a plane
(see [Collisions](../collision.md)). The blue cube uses quads,
while the red one uses triangles. Both cubes have their Goal setting disabled.

If *Stiffness* is disabled, the quad-only cube will collapse completely,
while the tri cube only temporarily deforms from the impact:

Reference anchor: `fig-softbody-force-interior-without`. ^rst-79aa8517682b7fd2

**Table: Without Stiffness. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-sb-001.png).
> Figure option: :width: 200px
Frame 1.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-sb-036.png).
> Figure option: :width: 200px
Frame 36.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-sb-401.png).
> Figure option: :width: 200px
Frame 401.

If *Stiffness* is enabled, the quad cube maintains its shape as well thanks to the
extra springs:

Reference anchor: `fig-softbody-force-interior-with`. ^rst-20234e1cd84667cd

**Table: With Stiffness. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-sb-001.png).
> Figure option: :width: 200px
Frame 1.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-sb-sq-036.png).
> Figure option: :width: 200px
Frame 36.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-sb-sq-401.png).
> Figure option: :width: 200px
Frame 401.

## Bending Stiffness

Section anchor. ^rst-93811b1bdd56c21d

The second method to stop an object from collapsing is to give it *Bending Stiffness.*
Just like the other settings, this can be combined with *Stiffness* to add bending
resistance to the diagonal springs as well.

We first do the same cube experiment as before, using only *Bending Stiffness*:

Reference anchor: `fig-softbody-force-interior-bending`. ^rst-c59918ce27627aad

**Table: Bending Stiffness. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-sb-001.png).
> Figure option: :width: 200px
Frame 1.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-sb-bs-036.png).
> Figure option: :width: 200px
Frame 36.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-sb-bs-401.png).
> Figure option: :width: 200px
Frame 401.

Both cubes keep their shape. Now, we try the same thing with subdivided planes,
again a quad-based one and a triangulated one:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-bending-001.png).
> Figure option: :width: 200px
Two planes falling.

**Column 2:**
Reference anchor: `fig-softbody-force-interior-no-bending`. ^rst-5a61e9d98a7b9f30

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-bending-101.png).
> Figure option: :width: 200px
No bending stiffness.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_soft-body_forces_interior_quadvstri-bending-high-101.png).
> Figure option: :width: 200px
High bending stiffness (10).

Without any *Bending Stiffness*, the faces can rotate freely as though their edges were hinges.
Enabling *Stiffness* to add diagonal springs would not change this (just as triangulating doesn't).

With a high *Bending Stiffness*, however, the edges resist this rotation, and the planes
act more like planks than towels.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/forces/interior.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/soft_body/forces/interior.html)
