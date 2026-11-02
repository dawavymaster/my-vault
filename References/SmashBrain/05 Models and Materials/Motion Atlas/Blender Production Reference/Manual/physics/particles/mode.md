---
title: "Particle Edit Mode"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/mode.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/mode.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/mode.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.ParticleEdit`. ^rst-d9cc1552efbbf2d4

# Particle Edit Mode

Section anchor. ^rst-4e25bee52dc9fc02

Using *Particle Edit Mode* you can edit the keyed points (keyframes)
and paths of [Hair](hair/index.md),
[Particle](index.md), [Cloth](../cloth/index.md), and
[Soft Body](../soft_body/index.md) simulations. (You can also edit and style hair before baking.)

Since working in Particle Edit Mode is pretty easy and very similar
to working with vertices in the 3D Viewport, we will show how to set up
a particle system and then give a reference of the various functions.

**Important**
Particle Edit Mode, specifically for hair is deprecated;
please use the new [bpy.ops.object.curves_empty_hair_add](../../modeling/curves_new/primitives.md#^rst-bc43d20fa8816ea2)
object with its associated [Sculpt Mode](../../sculpt_paint/curves_sculpting/introduction.md) instead.

**Important**
Editing a cached cloth simulation is not currently working, see:
[blender/blender#77114 ](https://projects.blender.org/blender/blender/issues/77114) for details.

## Usage

Section anchor. ^rst-9e12e931195e486b

**Tip: Only Frames Baked to Memory are Editable!**
If you cannot edit the particles, check that you are not baking to
a [Disk Cache](emitter/cache.md).

### Setup for Hair Particles

Section anchor. ^rst-096581d688e3eb42

1. Create a *Hair* particle system.
1. Give it an initial velocity in the *Normal* direction.
1. Create a simulation.
1. Check the *Hair Dynamics* box.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_mode_example.png).
Editing hair strands in Particle Edit Mode.

### Setup for Particle, Cloth, and Soft Body Simulations

Section anchor. ^rst-b30e401033ebf8ad

1. Use *Emitter* particles, or a cloth/soft body simulation.
1. Create a simulation by setting up objects and/or emitters,
    set your time range (use a small range if you are just starting out and experimenting),
    set up the simulation how you want it, play the animation to preview it.

### Bake the Simulation

Section anchor. ^rst-a6e359e521f53b79

Once you are happy with the general simulation, [bake](emitter/cache.md)
the simulation from Object Mode. The simulation must be baked to enable editing.

### Edit the Simulation

Section anchor. ^rst-3fc25833c0d471ca

Switch to *Particle Edit* from the *Mode* select menu in the header of the 3D Viewport
to edit the particle's paths/Keyframes. You may need to press **T** from within the 3D Viewport
to see the *Particle Edit* toolbox. Move to the frame you want to edit and use the various
tools to edit your simulation.

Reference anchor: `particle-edit-selecting`. ^rst-8921b1145dcc03cb

## Selecting

Section anchor. ^rst-7df52766ea15bab3

**Tip**
Switch to the *Point select mode* (see below) in the header of the 3D Viewport to be able to
see and select the keypoints.

- Select single: **LMB**.
- Add to/remove from selection: **Shift-LMB**.
- All: **A**.
- None: **Alt-A**.
- Invert: **Ctrl-I**.
- Box select: **B**.
- Circle Select: **C**.
- Lasso Select: **Ctrl-Alt-LMB**.
- Select Linked: Move the mouse over a path and press **L** to add all its points to the selection.
- Unselect Linked: Move the mouse over a path and press **Shift-L** to remove all its points
from the selection.
- Root/Tips: **Select → Roots / Tips**.

Reference anchor: `bpy.ops.particle.select_random`. ^rst-d787a36492489d1a

### Select Random

Section anchor. ^rst-0a9371376469757d

Randomly selects particles.

**Percent**
Percent of particles to randomly select.
**Random Seed**
Seed value to use for the selection.
**Action**
Select random can be either used to select or deselect particles.
**Type**
Selects either hair or points. Here these terms can be confusing because
hair/point does not refer to the particle type but the path/points of the hair/particle.

Reference anchor: `bpy.types.ParticleEdit.select_mode`. ^rst-f9b344e122827440

### Select Modes

Section anchor. ^rst-99ef01c17e266843

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_mode_select-modes.png).
Select Modes.

- :Path: No keypoints are visible, you can select/deselect only all particles.
- :Point: You see all of the keypoints.
- :Tip: You can see and edit (including the brushes) only the tip of the particles, i.e. the last keypoint.

Reference anchor: `bpy.types.ParticleBrush`. ^rst-b6c9a7e4c78828cc

## Tools

Section anchor. ^rst-526afc5517aeff3f

**UI reference**
:Mode:      Particle Edit Mode
:Tool:      **Toolbar**
### Comb

Section anchor. ^rst-afe6d71c72209104

Moves the keypoints (similar to the Proportional Editing tool).

**Deflect Emitter**
Hair particles only -- Do not move keypoints through the emitting mesh.

**Distance**
The distance to keep from the Emitter.

### Smooth

Section anchor. ^rst-147e2f417d1d04f6

Parallels visually adjacent segments.

### Add

Section anchor. ^rst-b44d1144b627fd74

Adds new particles.

**Count**
The number of new particles per step.
**Interpolate**
Interpolate the shape of new hairs from existing ones.
**Steps**
Amount of brush steps.
**Keys**
How many keys to make new particles with.

### Length

Section anchor. ^rst-e5e3b8700660072b

Scales the segments, so it makes the hair longer with *Grow* or shorter with *Shrink*.

**Grow/Shrink**
Sets the brush to add the effect or reverse it.

### Puff

Section anchor. ^rst-8bb800093fbe133c

Rotates the hair around its first keypoint (root).
So it makes the hair stand up with *Add* or lay down with *Sub*.

**Puff Volume**
Apply puff to unselected end points, (Helps to maintain the hair volume when puffing the root.)

### Cut

Section anchor. ^rst-ec33f8e95289f30c

Scales the segments until the last keypoint reaches the brush.

### Weight

Section anchor. ^rst-c6543c7282367329

This is especially useful for soft body animations, because the weight defines the soft body *Goal*.
A keypoint with a weight of 1 will not move at all,
a keypoint with a weight of 0 subjects fully to soft body animation.
This value is scaled by the Strength *Min* to *Max* range of soft body goals...

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/mode.rst#L206).

### Common Options

Section anchor. ^rst-116e219e807bc1a1

Below the brush types, their settings appear:

**Radius **F****
Set the radius of the brush.
**Strength **Shift-F****
Set the strength of the brush effect (not for Add brush).

## Options

Section anchor. ^rst-9daa162b94b25554

**UI reference**
:Mode:      Particle Edit Mode
:Panel:     **Tool Settings → Options**
**Auto-Velocity **Emitter****
Recalculate velocities of particles according to their edited paths.
Otherwise, the original velocities values remains unchanged
regardless of the actual distance that the particles moves.

**Mirror X**
Enable mirror editing across the local X axis.

**Preserve**
**Strand Length**
Keep the length of the segments between the keypoints when combing or smoothing the hair.
This is done by moving all the other keypoints.
**Root Positions**
Keep first key unmodified, so you cannot transplant hair.

### Cut Particles to Shape

Section anchor. ^rst-a0fd05a305d7ba7b

**Shape Object**
A mesh object which boundary is used by the *Shape Cut* tool.

**Cut**
This grooming tool trims hairs to a shape defined by the *Shape Object*.
This is a quicker way of avoiding protruding hair sections from lengthening than using the Cutting tool.
It works especially well for characters with extensive fur,
where working in a single plane with the Cutting tool becomes tedious.

**Table: Shape Cut example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_mode_shapecut-before.png).
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_particles_mode_shapecut-after.png).
After.

### Viewport Display

Section anchor. ^rst-8c62a2f0ac7b7ab3

**Path Steps**
The number of steps used to draw the path; improves the smoothness of the particle path.
**Children **Hair****
Displays the children of the particles too.
This allows to fine-tune the particles and see their effects on the result,
but it may slow down your system if you have many children.
**Particles **Emitter****
Displays the actual particles on top of the paths.
**Fade Time**
Fade out paths and keys further away from current time.

**Frames**
How many frames to fade.

## Editing

Section anchor. ^rst-1837fdc99cb5985b

### Moving Keypoints or Particles

Section anchor. ^rst-43514988f6b193de

- To move selected keypoints press **G**, or use one of the various other methods to move vertices.
- To move a particle root you have to turn off Keep *Root* in the Toolbar.
- You can do many of the things like with vertices, including scaling,
rotating and removing (complete particles or single keys).
- You may not duplicate or extrude keys or particles,
but you can subdivide particles which adds new keypoints
**Particle → Subdivide**.
- Alternatively you can re-key a particle
**Particle → Rekey**.

How smoothly the hair and particle paths are displayed depends on the *Path Steps*
setting in the Toolbar. Low settings produce blocky interpolation between points,
while high settings produce a smooth curve.

### Mirror

Section anchor. ^rst-9f83b64e8b083103

**UI reference**
:Mode:      Particle Edit Mode
:Menu:      **Particle → Mirror**
If you want to create an X axis symmetrical haircut you have to do following steps:

1. Select all particles with **A**.
1. Mirror the particles with **Particle → Mirror**.
1. Turn on *X Mirror* in **Sidebar Region → Tool → Options**.

It may happen that after mirroring two particles occupy nearly the same place.
Since this would be a waste of memory and render time,
you can use *Merge by Distance* from the *Particle* menu.

### Unify Length

Section anchor. ^rst-a444930a5015f770

**UI reference**
:Mode:      Particle Edit Mode
:Menu:      **Particle → Unify Length**
This tool is used to make all selected hair uniform length by finding the average length.

### Show/Hide

Section anchor. ^rst-27666968283c622d

**UI reference**
:Mode:      Particle Edit Mode
:Menu:      **Particle → Show/Hide**
Hiding and unhiding of particles works similar as with vertices in the 3D Viewport.
Select one or more keypoints of the particle you want to hide and press **H**.
The particle in fact does not vanish, only the key points.

Hidden particles (i.e. particles whose keypoints are hidden)
do not react on the various brushes. But:

If you use *Mirror Editing* even particles with hidden keypoints may be moved,
if their mirrored counterpart is moved.

To unhide all hidden particles press **Alt-H**.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/mode.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/mode.html)
