---
title: "Scene Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/scene/properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/scene/properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/scene/properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Scene Properties

Section anchor. ^rst-bb54fd2c4638429f

## Scene

Section anchor. ^rst-9aa45120782b16ff

**UI reference**
:Panel:     **Properties → Scene → Scene**
Reference anchor: `bpy.types.Scene.camera`. ^rst-a94d225794a0e35d

**Camera**
Used to select which camera is used as the active camera.
You can also set the active camera in the 3D Viewport with **Ctrl-Numpad0**.

Reference anchor: `bpy.types.Scene.background_set`. ^rst-7673f2f7d079f28a

**Background Scene**
Allows you to use a scene as a background,
this is typically useful when you want to focus on animating the foreground for example,
without background elements getting in the way.

This scene can have its own animation, physics simulations, etc,
but you will have to select it from the *Scene* data-block menu, if you want to edit any of its contents.

Background Scenes can themselves have a Background Scene (they're recursively included).
So you can always make additions to existing scenes by using them as a background
to a newly created scene where your additions are made.

**Tip**
This can also be used in combination with [Linking to a Scene](../object/editing/link_transfer/link_data.md#^rst-7b8b94c39f7ee3aa),
where one blend-file contains the environment, which can be reused in many places.

Reference anchor: `bpy.types.Scene.active_clip`. ^rst-c354d849f72075d8

**Active Clip**
Selects a [Movie Clip](../../movie_clip/movie_clips.md#^rst-96b0ca66117d9ab1) that can be used by
[Motion Tracking Constraints](../../animation/constraints/motion_tracking/index.md) or a camera's [bpy.types.CameraBackgroundImage](../../render/cameras.md#^rst-7a8b559ce6adad3c).

Reference anchor: `bpy.types.UnitSettings`. ^rst-03bd01ab13ee4458

## Units

Section anchor. ^rst-f3b0e984ca22e98d

**UI reference**
:Panel:     **Properties → Scene → Units**
Reference anchor: `bpy.types.UnitSettings.system`. ^rst-3ab5241fe57a1da1

**Unit System**
The unit system to use for user interface controls.

**:None:**
Use units that have with no relation to the real world,
practically this is the same as *Metric* just without unit names.
- :Metric: Use the metric unit system in this scene.
- :Imperial: Use the imperial unit system in this scene.

Reference anchor: `bpy.types.UnitSettings.scale_length`. ^rst-8dc8b9414aa34536

**Unit Scale**
Scale factor to use when converting between internal units and values displayed in the user interface.
This can be changed when modeling at microscopic or astronomical scales.

**Note**
This only influences the values displayed in the user interface
and not how things behave internally. For example, physics simulations
don't take the unit scale into account.

Reference anchor: `bpy.types.UnitSettings.use_separate`. ^rst-204b761edd0980c9

**Separate Units**
When using *Metric* or *Imperial*, display properties as multiple values.
For example, `2.285m` will become `2m 28.5cm`.

Reference anchor: `bpy.types.UnitSettings.system_rotation`. ^rst-7b8013be022fc483

**Rotation**
Unit to use for displaying/editing rotation values.

- :Degrees: Use degrees for angles in the user interface.
- :Radians: Use radians for angles in the user interface.

Reference anchor: `bpy.types.UnitSettings.length_unit`. ^rst-69232e210a230626

**Length**
Unit that will be used to display length values.

**:Adaptive:**
The unit used for a specific value depends on the magnitude of the value.
For example, some values might be displayed as `23cm` while others are
displayed as `10km`.
**:Meters/Centimeters/Feet:**
A fixed unit that will be used for all lengths in the user interface.

Reference anchor: `bpy.types.UnitSettings.mass_unit`. ^rst-5b53942aa708c2ff

**Mass**
See *Length*.

Reference anchor: `bpy.types.UnitSettings.time_unit`. ^rst-65da55c118cc081d

**Time**
See *Length*.

Reference anchor: `bpy.types.UnitSettings.temperature_unit`. ^rst-a40e601010f42a8b

**Temperature**
See *Length*.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/scene/properties.rst#L118).

**Table: Imperial Length Units — structured rows**
Table option: :header-rows: 1
Table option: :stub-columns: 1
**Row 1**
**Column 1:**
Full Name
**Column 2:**
Short Name(s)
**Column 3:**
Scale of a Meter
**Row 2**
**Column 1:**
thou
**Column 2:**
`mil`
**Column 3:**
0.0000254
**Row 3**
**Column 1:**
inch
**Column 2:**
`"`, `in`
**Column 3:**
0.0254
**Row 4**
**Column 1:**
foot, feet
**Column 2:**
`'`, `ft`
**Column 3:**
0.3048
**Row 5**
**Column 1:**
yard
**Column 2:**
`yd`
**Column 3:**
0.9144
**Row 6**
**Column 1:**
chain
**Column 2:**
`ch`
**Column 3:**
20.1168
**Row 7**
**Column 1:**
furlong
**Column 2:**
`fur`
**Column 3:**
201.168
**Row 8**
**Column 1:**
mile
**Column 2:**
`mi`, `m`
**Column 3:**
1609.344

**Table: Metric Length Units — structured rows**
Table option: :header-rows: 1
Table option: :stub-columns: 1
**Row 1**
**Column 1:**
Full Name
**Column 2:**
Short Name(s)
**Column 3:**
Scale of a Meter
**Row 2**
**Column 1:**
micrometer
**Column 2:**
`um`
**Column 3:**
0.000001
**Row 3**
**Column 1:**
millimeter
**Column 2:**
`mm`
**Column 3:**
0.001
**Row 4**
**Column 1:**
centimeter
**Column 2:**
`cm`
**Column 3:**
0.01
**Row 5**
**Column 1:**
decimeter
**Column 2:**
`dm`
**Column 3:**
0.1
**Row 6**
**Column 1:**
meter
**Column 2:**
`m`
**Column 3:**
1.0
**Row 7**
**Column 1:**
dekameter
**Column 2:**
`dam`
**Column 3:**
10.0
**Row 8**
**Column 1:**
hectometer
**Column 2:**
`hm`
**Column 3:**
100.0
**Row 9**
**Column 1:**
kilometer
**Column 2:**
`km`
**Column 3:**
1000.0

## Gravity

Section anchor. ^rst-c989f63bcec868fa

**UI reference**
:Panel:     **Properties → Scene → Gravity**
Options to control global gravity used for physics effects.

See the [Physics chapter](../../physics/forces/gravity.md) for more information.

## Simulation

Section anchor. ^rst-7996168db07ea6f3

Reference anchor: `bpy.types.Scene.use_custom_simulation_range`. ^rst-5e11a54e6ed707ee

**Simulation Range**
Use a simulation range that is different from the scene range for
[Simulation Nodes](../../modeling/geometry_nodes/simulation/simulation_zone.md)
that do not override the frame range themselves.

**Start, End**
The frame at which the simulation starts/ends.

## Keying Sets

Section anchor. ^rst-9e7304738ff75497

**UI reference**
:Panel:     **Properties → Scene → Keying Sets**
See [Keying Sets](../../animation/keyframes/keying_sets.md).

Reference anchor: `data-scenes-audio`. ^rst-e903b13d9b6176d2

## Audio

Section anchor. ^rst-fdf8ad783d92db8e

**UI reference**
:Panel:     **Properties → Scene → Audio**
Options to control global audio settings.
To control how sounds is played back from within Blender, see the audio settings
in the [Preferences](../../editors/preferences/system.md#^rst-b4d389f1f8e158ad).

Reference anchor: `bpy.types.Scene.audio_volume`. ^rst-d097060c5471dcc4

**Volume**
Volume for the scene.

Reference anchor: `bpy.types.Scene.audio_distance_model`. ^rst-25bc9642f7d60ca9

**Distance Model**
Changes how the sound attenuation is calculated based on the distance.
Most physically correct is the *Inverse* model,
but it's also possible to choose a linear and an exponential falloff.
The clamped modes limit the volume to be lower than 100% (1.0),
that means if the distance is smaller than the reference distance, the volume is always 100%.
For an exact description of each option
see the [OpenAL documentation ](https://www.openal.org/documentation/).

Reference anchor: `bpy.types.Scene.audio_doppler_speed`. ^rst-1350ab2b9e5d83d1

**Doppler Speed**
Speed of the sound for the Doppler effect calculations.
The typical value is 343.3 m/s in air, in water for example this value is around 1560 m/s.

Reference anchor: `bpy.types.Scene.audio_doppler_factor`. ^rst-8ebeecb569802ed4

**Doppler Factor**
Controls how strong the Doppler effect is.
You can exaggerate or attenuate the change of pitch, but physically correct is a factor of 1.0.

Reference anchor: `bpy.ops.sound.bake_animation`. ^rst-78e92615dda377a7

**Update Animation Cache**
Updates the audio animation cache. This is useful if you start noticing artifact in the audio.

## Rigid Body World

Section anchor. ^rst-be30bf86d4f3a2c9

**UI reference**
:Panel:     **Properties → Scene → Rigid Body World**
The *Rigid Body World* is a group of rigid body objects,
which holds settings that apply to all rigid bodies in this simulation.

See [Rigid Body World](../../physics/rigid_body/world.md) for more information.

Reference anchor: `scene-properties-animation`. ^rst-9d29e3b03c981027

## Animation

Section anchor. ^rst-02cf0892a0c43bae

**UI reference**
:Panel:     **Properties → Scene → Animation**
Controls animation data for scene-level properties, including active [Actions](../../animation/actions.md)
and their assigned [Slot](../../animation/actions.md#^rst-8be9d41ca67b8fb0).

See [animation-actions-slots-manual-assign](../../animation/actions.md#^rst-ee6cfb3601c9bdd7) for more information.

**Scene**
Specifies the action and slot where animation data for scene properties is stored/retrieved.

## Custom Properties

Section anchor. ^rst-70df165db1735b14

Create and manage your own properties to store data in the scene's data block.
See the [Custom Properties](../../files/custom_properties.md#^rst-180c031bb6ccd1fb) page for more information.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/scene/properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/scene/properties.html)
