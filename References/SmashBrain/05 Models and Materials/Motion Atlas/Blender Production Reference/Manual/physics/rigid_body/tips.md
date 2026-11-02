---
title: "Tips"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/rigid_body/tips.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/tips.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/tips.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Tips

Section anchor. ^rst-abd7498f8edca545

As with all physics-enabled objects, pay close attention to the *Animated* checkbox
in the *Rigid Body* panel of the *Physics* tab in the Properties.
A common mistake is to use keyframe animation on a *Passive* physics
object without checking the *Animated* box. The object will move,
but the physics engine will behave as if the *Passive* is still in its starting place, leading to disappointment.

## Animation

Section anchor. ^rst-74fde6565b7c1bcc

The most common trick is to
[Keyframe](../../glossary/index.md#^rst-e85a2e657b8bec14) animate the location or rotation of an *Active* physics object as well as
the *Animated* checkbox.
When the curve on the *Animated* property switches to disabled, the physics engine takes over
using the object's last known location, rotation and velocities.

Animating the strengths of various other parameters
(a [Motor's](constraints/types/motor.md) Target Velocity,
a [Hinge's](constraints/types/hinge.md) limits, etc.)
can be used to accomplish a wide variety of interesting results.

Enabling a constraint during the physics simulation often has dramatic results
as the physics engine tries to bring into alignment two objects which are often dramatically out of alignment.
It is very common for the affected objects to build up enough kinetic energy to bounce themselves out of camera.

Rigid body dynamics can be baked to normal keyframes with *Bake To Keyframes*
in the **Object → Rigid Body** menu.

## Simulation Stability

Section anchor. ^rst-1c810c1b25cb2abf

The simplest way of improving simulation stability is to increase the steps per second.
However, care has to be taken since making too many steps can cause problems and
make the simulation even less stable
(if you need more than 1000 steps, you should look at other ways to improve stability).

Increasing the number of solver iterations helps making constraints stronger and
also improves object stacking stability.

It is best to avoid small objects, as they are currently unstable.
Ideally, objects should be at least 20 cm in diameter.
If it is still necessary, setting the collision margin to 0,
while generally not recommended, can help making small object behave more naturally.

When objects are small and/or move very fast, they can pass through each other.
Besides what is mentioned above it's also good to avoid using mesh shapes in this case.
Mesh shapes consist of individual triangles and therefore do not
really have any thickness, so objects can pass through more easily.
You can give them some thickness by increasing the collision margin.

## Combining Rigid Bodies with Other Simulations

Section anchor. ^rst-52f9d31d9c0a490c

Since the rigid body simulation is part of the animation system,
it can influence other simulations just like the animation system can.

In order for this to work, the rigid body object needs to have a Collision Modifier.
Simply click on *Collision* in the *Physics* tab.

## Scaling Rigid Bodies

Section anchor. ^rst-e05eb749d9032d35

Rigid body objects can be scaled, also during the simulation.
This work well in most cases, but can sometimes cause problems.

If dynamic scaling is not needed, rigid body objects should have the scale applied by
using the *Apply Scale* tool **Ctrl-A**.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/tips.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/rigid_body/tips.html)
