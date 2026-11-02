---
title: "Fly/Walk Navigation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/navigate/walk_fly.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/walk_fly.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/walk_fly.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `3dview-fly-walk`. ^rst-dfb50a324a3d29c3

# Fly/Walk Navigation

Section anchor. ^rst-e2edf91ed6e13111

The standard navigation controls are sometimes limiting,
especially for large environments such as architectural models.
In these cases, it may be preferable to use first person controls instead,
where you can look around while "standing" in one place
rather than orbiting around a central viewpoint.

Blender offers two such alternative navigation methods: Flying and Walking.
You can initiate either method from the **View → Navigation**
menu. You can also initiate your preferred one (configured
in the [Preferences](../../preferences/navigation.md))
by pressing **Shift-AccentGrave**.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_walk-fly_view-navigation-panel.png).
View Navigation.

Common use cases for Fly/Walk include:

**Navigating**
This can be a quick way to navigate a large scene.
**Positioning a camera**
When activated from a camera view **Numpad0**,
the camera will move along with you.
**Recording camera movement**
You can record the path you take by entering a camera view, enabling
[bpy.types.ToolSettings.use_keyframe_insert_auto](../../../animation/animation_editors.md#^rst-031ea3799e35cbd1),
starting animation playback, and finally activating Fly/Walk navigation.
The path will be recorded as camera keyframes which can then be
used for rendering.

Animation playback can't be controlled while Fly/Walk navigation is active,
so when you're done recording, you first need to exit the navigation
with **LMB** before you can stop playback.

Reference anchor: `bpy.ops.view3d.walk`. ^rst-d6a54284c981d6eb

## Walk Navigation

Section anchor. ^rst-4722c2e5ff896fc9

**UI reference**
:Mode:      All modes
:Menu:      **View → Navigation → Walk Navigation**
This navigation method behaves like a typical first person game.
It works with a combination of keyboard keys and mouse movement.

### Usage

Section anchor. ^rst-7ae9e9dae9143a6a

Move the mouse in the direction you want to look and use the keys
listed below to walk around the scene.

When you are happy with the new view, press **LMB** to confirm.
In case you want to go back to where you started, press **Esc** or **RMB**.

All these keys are also listed in the Status Bar while navigating.
Settings like mouse sensitivity and default speed can be adjusted in the
[Preferences](../../preferences/navigation.md).

**Table — structured rows**
Table option: :widths: 10 90
**Row 1**
**Column 1:**
**W**/**Up**
**Column 2:**
Move forward.
**Row 2**
**Column 1:**
**S**/**Down**
**Column 2:**
Move backward.
**Row 3**
**Column 1:**
**A**/**Left**
**Column 2:**
Strafe left.
**Row 4**
**Column 1:**
**D**/**Right**
**Column 2:**
Strafe right.
**Row 5**
**Column 1:**
**E**
**Column 2:**
Move up (global) -- only available if *Gravity* is off.
**Row 6**
**Column 1:**
**Q**
**Column 2:**
Move down (global) -- only available if *Gravity* is off.
**Row 7**
**Column 1:**
**R**
**Column 2:**
Move up (local) -- only available if *Gravity* is off.
**Row 8**
**Column 1:**
**F**
**Column 2:**
Move down (local) -- only available if *Gravity* is off.
**Row 9**
**Column 1:**
**Spacebar**
**Column 2:**
Teleport to the location at the crosshair
(offset by the *Camera Height* value set in the Preferences).
**Row 10**
**Column 1:**
**WheelUp**/**NumpadPlus**
**Column 2:**
Increase the movement speed.
**Row 11**
**Column 1:**
**WheelDown**/**NumpadMinus**
**Column 2:**
Decrease the movement speed.
**Row 12**
**Column 1:**
**Shift**
**Column 2:**
Speed up the movement temporarily.
**Row 13**
**Column 1:**
**Alt**
**Column 2:**
Slow down the movement temporarily.
**Row 14**
**Column 1:**
**V**
**Column 2:**
Jump -- only available if *Gravity* is on.
**Row 15**
**Column 1:**
**Tab**
**Column 2:**
Toggle *Gravity*.
**Row 16**
**Column 1:**
**Z**
**Column 2:**
Correct the Z axis of the view (smoothly roll it to ensure it's upright,
not tilted to a side).
**Row 17**
**Column 1:**
**Period**
**Column 2:**
Increases the jump height.
**Row 18**
**Column 1:**
**Comma**
**Column 2:**
Decreases the jump height.

Reference anchor: `bpy.ops.view3d.fly`. ^rst-09a8ae8ded977412

## Fly Navigation

Section anchor. ^rst-db547da7d2afeca5

**UI reference**
:Mode:      All modes
:Menu:      **View → Navigation → Fly Navigation**
On activation, the cursor is centered inside a rectangle that defines a safe zone.
When the cursor is outside this zone, the view will rotate/pan.

### Usage

Section anchor. ^rst-65c8b0574b29e286

Move the mouse outside the safe zone in the direction you want to look.

Click **LMB** or press **Spacebar** to keep the current view and exit Fly navigation.
In case you want to go back to where you started, press **Esc** or **RMB**.

**Table — structured rows**
Table option: :widths: 10 90
**Row 1**
**Column 1:**
**W**/**Up**
**Column 2:**
Accelerate forward.
**Row 2**
**Column 1:**
**S**/**Down**
**Column 2:**
Accelerate backward.
**Row 3**
**Column 1:**
**A**/**Left**
**Column 2:**
Accelerate left.
**Row 4**
**Column 1:**
**D**/**Right**
**Column 2:**
Accelerate right.
**Row 5**
**Column 1:**
**E**
**Column 2:**
Accelerate upward.
**Row 6**
**Column 1:**
**Q**
**Column 2:**
Accelerate downward.
**Row 7**
**Column 1:**
**MMB**
**Column 2:**
Drag to pan the view. Flying will pause while you're doing this.
**Row 8**
**Column 1:**
**WheelUp**/**NumpadPlus**
**Column 2:**
Increase the acceleration in the direction of motion.
If there is no motion, start accelerating forward.
**Row 9**
**Column 1:**
**WheelDown**/**NumpadMinus**
**Column 2:**
Decrease the acceleration in the direction of motion.
If there is no motion, start accelerating backward.
**Row 10**
**Column 1:**
**Alt**
**Column 2:**
Slow down as long as the key is held, until the view eventually comes to a standstill.
**Row 11**
**Column 1:**
**Ctrl**
**Column 2:**
Disable rotation -- while held, the view rotation doesn't influence the flight direction.
This allows you to fly past an object, keeping it centered in the view
even as you fly away from it.
**Row 12**
**Column 1:**
**X**
**Column 2:**
Toggle X axis correction. If enabled, the view will smoothly pitch to look at the
horizon when the cursor is in the safe zone.
**Row 13**
**Column 1:**
**Z**
**Column 2:**
Toggle Z axis correction. If enabled, the view will smoothly roll to an upright
orientation.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/walk_fly.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/navigate/walk_fly.html)
