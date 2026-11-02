---
title: "Viewport Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/emitter/display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Viewport Display

Section anchor. ^rst-5788e2aea623418d

**UI reference**
:Panel:     **Particle System → Viewport Display**
The Display Panel controls how particles are displayed in the 3D Viewport.
This does not necessarily determine how they will appear when rendered.

**Display As**
**None**
The particles are not shown in the 3D Viewport and are not rendered.
The emitter may be rendered though.
**Rendered**
Particles are displayed the way they are rendered.
**Point**
Particles are displayed as square points.
Their size is independent of the distance from the camera.
**Circle**
Particles are displayed as circles that face the view.
Their size is independent of the distance from the camera.
**Cross**
Particles are displayed as 6-point crosses that align to the rotation of the particles.
Their size is independent of the distance from the camera.
**Axis**
Particles are displayed as 3-point axes.
This is useful if you want to see the orientation and rotation of particles in the viewport.
Increase the *Display Size* until you can clearly distinguish the axis.

**Note**
Particles visualized like Point, Circle, Cross and Axis do not have any special options,
but can be very useful when you have multiple particle systems at play,
if you do not want to confuse particles of one system from another
(e.g. in simulations using *Boids* physics).

**Color**
The Color Menu allows you to display particle's color according to certain particle properties.

**None**
Particles are black.
**Material**
Particles are colored according to the material they are given.
**Velocity**
Color particles according to their speed.
The color is a ramp from blue to green to red, Blue being the slowest,
and Red being velocities approaching the value of *Max* or above.
Increasing *Max* allows for a wider range of particle velocities.
**Acceleration**
Color particles according to their acceleration.
**Amount**
Specifies the percentage of all particles to show in the viewport (all particles are still rendered).
**Show Emitter**
Make instancer visible in viewport.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/emitter/display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/emitter/display.html)
