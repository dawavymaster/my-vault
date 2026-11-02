---
title: "Actions"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/actions.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/actions.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/actions.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.types.Action`. ^rst-e6a27c71615afc5c

Reference anchor: `bpy.ops.action`. ^rst-83048a7c7664b076

# Actions

Section anchor. ^rst-9c60adc59db6fad0

*Actions* are Blender's container for animation data. For example, when you
animate the location of an object, that animation is stored in an action rather
than directly on the object itself. The object then uses the action to get
animated, much the same way that a mesh uses a material to get shaded. All
animatable [data-blocks](../glossary/index.md#^rst-8311f57dcb8a1f2c)
([objects](../scene_layout/object/introduction.md),
[meshes](../modeling/meshes/introduction.md),
[materials](../render/materials/introduction.md), etc.) are animated this way:
they don't store their own animation data, but instead use an action that stores
the animation data for them.

Actions are also data-blocks themselves, and therefore can be easily appended or
linked into other blend files. This lets actions be used not just for storage,
but also for organizing and reusing animation data. For example, if you're
building a library of animations (run cycles, jumps, idling, etc.), each
animation can go into its own action, which can then be conveniently linked or
exported as a distinct animation.

Reference anchor: `animation-actions-slots`. ^rst-8be9d41ca67b8fb0

## Action Slots

Section anchor. ^rst-2b0343e4a0d256aa

The animation data inside an action is further organized into *Slots*. The slot
describes *what the animation is for*. For example, you're animating a sphere that
orbits a cube, standing in for a moon orbiting a (cubic) planet. These can be
animated with one Action using two Slots, one named "Planet" and the other "Moon".

**In short: The Action name describes the animation, the Slot names describe the subjects of that animation.**

Each action has a set of slots, and different animation data for each of those slots.
An animated data-block then specifies both an action and a slot within that
action, determining which animation data the data-block is animated by.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_actions_slots_ui.png).
Action selector and its accompanying slot selector in the properties of an
object, for seeing and selecting which action and slot animate the object.

The purpose of slots is to allow an action to store distinct animation data for
multiple data-blocks. For example, you may have an animation of a bouncing ball
that changes its color on each bounce, and that involves two data-blocks: the
object and its material. Slots allow you to put both the object's animation and
the material's animation in the same action by having a different slot for each.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_actions_slots_diagram_object_and_material.svg).
Visualization of a ball and its material connected to different slots in an
action.

In this example there is one slot for an object and one slot for a material, but
you can have as many slots as you like for as many objects, materials, lights,
etc. as you like. If you're baking down a simulation of 100 bouncing balls, you
could store that animation in a single action with 100 slots.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_actions_slots_diagram_many_objects.svg).
Visualization of many balls all connected to different slots in an action.

Not all actions need to take advantage of slots: you are free to use 100
separate actions for all those bouncing balls if you prefer. Nevertheless, the
animation data in an action is always organized into slots, and therefore you
need at least one slot in an action in order to animate something.

Note that slots are not "for" any specific data-block: any data-block can use
any slot. For example, you can have two different characters use the same slot
in the same action, and they'll both simply get animated by the same animation
data. Slots are just a way to organize distinct animation data within an action,
and don't have any intrinsic attachment to anything in the scene.

**Note**
Internally, the animation data in an action is further organized into layers
and strips. This is not currently exposed in the UI and does not impact how
you use actions right now. It is purely in preparation for future animation
features that are not yet in Blender, and you can safely ignore it for now.

However, layers and strips *are* exposed in the Python API, so you will need
to be aware of this when writing scripts and addons that work with actions.
See the Python API documentation for more details.

### Slot Names and Associated Types

Section anchor. ^rst-ba6bd91eddd476e8

Each slot in an action has a name, and you are free to name them whatever you
like. By default, new slots are named after the last slot assigned to the
data-block they were created for, or after the data-block itself if it's never
been assigned a slot before.

In addition to having a name, each slot also has an associated data-block type
that it is intended for (for example, "material", "object", etc.). This is set
automatically when a slot is first assigned to animate a data-block.

One of the places you can see a slot's associated type is in the action editor's
channel list, where it's displayed as an icon next to the slot's name.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_actions_slots_in_channel_list.png).
Slots displayed in the [Action Editor's](../editors/dope_sheet/modes/action.md)
channel list, with their associated type as an icon to the right of their name.

Within an action, a slot must have a unique combination of name + associated
type. For example, you can have two slots named "Cube" in an action as long as
one of them is for objects and the other is for materials, but not if they are
both for objects. When they are both for objects, their associated type is the
same, and thus they must have different names. In that case Blender will use the
familiar approach and name them "Cube" and "Cube.001".

**Note**
Although it's not useful, and Blender makes this difficult to do, it is
nevertheless possible to cause slots to get assigned to a data-block of the
wrong type. For example, assigning a slot intended for materials to an
object. Nothing bad happens if you manage to do this, but the F-Curves of
that slot are unlikely to match any properties on the mismatched data-block,
and therefore won't animate anything.

## F-Curves & Channels

Section anchor. ^rst-ff8f229e7298b675

[F-Curves](../editors/graph_editor/fcurves/introduction.md) are the fundamental
unit of animation in Blender, and are the main kind of animation data that
actions contain. Each F-Curve contains keyframes that define how a property
(such as the X location of an object) should change over time.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_actions_keyframes.png).
> Figure option: [Graph Editor](../editors/graph_editor/introduction.md), displaying three
F-Curves for three different properties.

Blender's animation editors (such as the dopesheet, graph editor, etc.) have a
**channel list** on their left side that displays animated properties. For
actions, these channels correspond to the F-Curves that animate those
properties.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_actions_channels_and_groups.png).
The [Dopesheet Editor's](../editors/dope_sheet/introduction.md) channel
list, with the animated channels of various bones grouped under their bone
names.

Channels also support a limited form of organization called "channel groups".
For example, by default Blender creates a channel group for the channels of each
bone. There are a few features in Blender that rely on the groups, but mostly
they are just for your convenience.

Reference anchor: `working_with_actions`. ^rst-7ec60a20d395ba82

## Working With Actions

Section anchor. ^rst-840a3add2b134128

When you first animate an object (or other data-block) in Blender, Blender tries
to automatically find an appropriate action for it, or if it can't find an
appropriate action then it will create one. After an action has been assigned,
it also creates and assigns a new slot for the data-block.

Blender uses heuristics to try to find an appropriate action, based on the
idea that animation of closely related data-blocks should typically go in the
same action. For example, an object and its data are considered closely related,
so if a camera object is already animated and you insert keys for its
[focal length](../glossary/index.md#^rst-2f8324549e3194d8) (which lives on the camera data, *not* the
camera object), the action that's assigned to the object will be reused for the
camera data as well. These relationships go both ways, so the action will also
be reused when keying the camera object if the camera data is already animated.

Some examples of other data-blocks that are considered closely related for this
purpose are: materials and their embedded node trees, worlds and their embedded
node trees, and meshes and their shape key data.

**Note**
There is an exception to this "closely related" heuristic, which is when a
data-block has more than one user. For example, if a single mesh data-block
is used by multiple mesh objects, then the relationship is ignored and the
mesh data and its users will get separate actions despite otherwise being
considered closely related.

Reference anchor: `animation-actions-slots-manual-assign`. ^rst-ee6cfb3601c9bdd7

### Manually Assigning Actions and Slots

Section anchor. ^rst-5fcbe690a7ab8ba7

In addition to letting Blender automatically choose an action and slot for a
data-block, you can also manually assign them. This can be used to assign
existing animation to a data-block by selecting both the action and slot. It can
also be used to specify an action for a data-block's keys to go into, by
assigning the action but leaving the slot blank, in which case a new slot will
be created when the first key is set.

For each data-block in the properties editor there is an Animation panel with
action and slot selectors. You can use these to assign actions and slots to a
data-block.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_actions_properties_action_slot_selector.png).
The action and slot selector for Camera data in the
[Properties Editor](../editors/properties_editor.md).

For the active object you can also assign its action and slot in the action
Editor's header.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_actions_action_editor_action_slot_selector.png).
The action and slot selector for the active object (in this case a camera object) in the
[Action Editor](../editors/dope_sheet/modes/action.md).

**See also**
- [Scene Animation Panel](../scene_layout/scene/properties.md#^rst-9d29e3b03c981027)
- [Speaker Animation Panel](../render/output/audio/speaker.md#^rst-7e3769a182b43774)
- [Movie Clip Animation Panel](../editors/clip/sidebar.md#^rst-9bcfbb6f41dd8eb7)
- [Mask Animation Panel](../movie_clip/masking/sidebar.md#^rst-ed535b21eb903263)
- [Node Group Animation Panel](../interface/controls/nodes/groups.md#^rst-9eb5e89081e46056)

**Note**
When selecting a slot for a data-block, you won't necessarily see all the
slots of an action listed in the dropdown. This is because Blender limits
that dropdown to the slots with an associated type that matches the
data-block.

When you select an action to animate a data-block, for convenience Blender
attempts to automatically select an appropriate slot for you based on name and
associated type. If no appropriate slot is found then the slot selector will
remain empty, in which case you can manually select an existing slot, create a
new one, or just start keying and let Blender automatically create a new slot
for you. If Blender assigns a slot you didn't want, you can select another slot
manually or simply clear the slot selection.

### Switching the Action on Multiple Data-Blocks

Section anchor. ^rst-9be7c6356c080055

When working with an action that animates multiple data-blocks, you may need
to swap out that action to a different one. And do that on all those data-blocks
simultaneously, so that animation that belongs together, is swapped together.
For this there are two options.

**Replace Action**
Looks at the action of the active object and swaps it on any object
that is directly animated by it. This excludes usage in NLA strips
and action constraints. It can be found in the [Action Editor](../editors/dope_sheet/modes/action.md#^rst-8d287ad4599b0de0).

**Remap Users**
Right click the action in the outliner and choose [Remap Users](../editors/outliner/editing.md#^rst-a253af9d4dd0cb6d).
This will replace the usage on *all* users, including NLA strips and action constraints. Use with caution.

### NLA

Section anchor. ^rst-f3bbe6607f5d5ab2

Actions can also be assigned to NLA strips within a data-block's NLA system.
Please see the documentation for the [NLA Editor](../editors/nla/introduction.md)
for how to animate data-blocks via the NLA system.

Reference anchor: `actions-properties`. ^rst-960d299c20320239

## Action Properties

Section anchor. ^rst-502d1d44d43a2dbc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_actions_range.png).
> Figure option: :align: center
Actions with and without a Manual Frame Range in Dope Sheet.

It is possible to manually specify the intended useful frame range of an action via a panel
available in the [Dope Sheet](../editors/dope_sheet/introduction.md) or the [NLA Editor](../editors/nla/sidebar.md)
when a channel or NLA track is selected.

Reference anchor: `bpy.types.Action.use_frame_range`. ^rst-2a8cd3a6a1b5e856

**Manual Frame Range**
Manually specify the intended playback frame range for the action
(this range is used by some tools, but does not affect animation evaluation).
The manual frame range feature can be toggled with the checkbox.

When the range is set, it is used instead of the actual range occupied by key frames
when adding a new track based on the action to NLA. It can also be used by exporters
to determine the range of frames to export.

The range is displayed in the background of the editor as diagonal hash fill, to
distinguish it from the solid fill of the current playback range.

The frame values are most commonly expected to be integers, but can be fractional.

Reference anchor: `bpy.types.Action.use_cyclic`. ^rst-ef0e5ed6331471df

**Cyclic Animation**
Specifies that the action is intended to be cyclic over the specified range. The first and last
frames of the range should represent the same pose of the cycle one loop apart, i.e. the range
should include the duplicated initial key of the loop.

**Note**
This option signifies intent and does **not** make the action cycle on its own. However,
if [Cycle-Aware Keying](animation_editors.md#^rst-f31b1f39d3d4f7df) is enabled,
it will automatically enable cyclic extrapolation and set up the loop period for curves
newly added to the action.

### Slot

Section anchor. ^rst-f208c83f3d682bd7

The properties of the action slot that is used by the currently selected item in the channel list.

**Name**
The name of the slot.

**Type**
The data-block type that the slot is intended to animate.

### Custom Properties

Section anchor. ^rst-8470917e9a9c17da

Create and manage your own properties to store data in the action's data block.
See the [Custom Properties](../files/custom_properties.md#^rst-180c031bb6ccd1fb) page for more information.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/actions.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/actions.html)
