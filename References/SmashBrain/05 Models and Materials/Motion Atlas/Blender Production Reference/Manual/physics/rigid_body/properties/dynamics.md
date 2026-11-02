---
title: "Dynamics"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/rigid_body/properties/dynamics.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/properties/dynamics.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/properties/dynamics.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Dynamics

Section anchor. ^rst-2614d52f431c507d

**UI reference**
:Panel:     **Physics → Rigid Body → Dynamics**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_rigid-body_properties_dynamics_panel.png).
Rigid Body Dynamics panel.

Used to control the physics of the rigid body simulation.
This panel is available only for *Active* type of rigid bodies.

**Damping Translation**
Amount of linear velocity that is lost over time.

**Rotation**
Amount of angular velocity that is lost over time.

## Deactivation

Section anchor. ^rst-73b52944ebfcfb00

Enable deactivation of resting rigid bodies. Allows the object to be deactivated during the simulation
(improves the performance and stability, but can cause glitches).

**Start Deactivated**
The rigid body starts deactivated. It will be activated when in proximity of
moving active rigid body objects. The proximity check uses the object's
bounding box to determine if a moving object is close enough to activate it.

**Linear Velocity**
Specifies the linear deactivation velocity below which the rigid body
is deactivated and the simulation stops simulating the object.

**Angular Velocity**
Specifies the angular deactivation velocity below which the rigid body
is deactivated and the simulation stops simulating the object.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/properties/dynamics.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/rigid_body/properties/dynamics.html)
