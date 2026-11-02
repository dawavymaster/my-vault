---
title: "Godot 4.7 - Retargeting 3D Skeletons"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "assets-pipeline"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/assets_pipeline/retargeting_3d_skeletons.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/assets_pipeline/retargeting_3d_skeletons.rst) · [Unmodified local source](../../../Source%20Files/tutorials/assets_pipeline/retargeting_3d_skeletons.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Retargeting 3D Skeletons



## To share animations among multiple Skeletons


Godot has Position/Rotation/Scale 3D tracks (which this document calls "Transform" tracks)
with Nodepaths to bones for Skeleton bone animation. This means you can't
share animations between multiple Skeletons just by using the same bone
names.

Godot allows each bone to have a parent-child relationship and can have rotation
and scale as well as position, which means that bones that share a name can still
have different Transform values.

The Skeleton stores the Transform values necessary for the default pose as Bone Rest.
If Bone Pose is equal to Bone Rest, it means that the Skeleton is in the default pose.


**Note:** Godot 3 and Godot 4 have different Bone Pose behaviors.

          In Godot 3, Bone Pose is relative to Bone Rest, but in Godot 4,
          it includes Bone Rest. See this
          [article](https://godotengine.org/article/animation-data-redesign-40)
          for more information.

Skeletal models have different Bone Rests depending on the environment from
which they were exported. For example, the bones of a glTF model output from Blender
have "Edit Bone Orientation" as the Bone Rest rotation. However, there are skeletal
models without any Bone Rest rotations, such as the glTF model output from Maya.

To share animations in Godot, it is necessary to match Bone Rests as well as Bone Names
to remove unwanted tracks in some cases. You can do that using the scene importer.


## Options for Retargeting



### Bone Map


When you select the Skeleton3D node in the advanced scene import menu, a menu will appear
on the right-hand side containing the "Retarget" section. The Retarget section has a single
property `bone_map`.


[Source image: retargeting1.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/assets_pipeline/img/retargeting1.webp)


With the Skeleton node selected, first set up a new [class_bonemap](../../classes/class_bonemap.md) and [class_skeletonprofile](../../classes/class_skeletonprofile.md).
Godot has a preset called [class_skeletonprofilehumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html) for humanoid models.
This tutorial proceeds with the assumption that you are using [class_skeletonprofilehumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html).


**Note:** If you need a profile that is different from [class_skeletonprofilehumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html), you can export

          a [class_skeletonprofile](../../classes/class_skeletonprofile.md) from the editor by selecting a Skeleton3D and using the **Skeleton3D** menu in the 3D viewport's toolbar.

When you use [class_skeletonprofilehumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html), auto-mapping will be performed when the


[Source image: retargeting2.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/assets_pipeline/img/retargeting2.webp)


Any missing, duplicate or incorrect parent-child relationship mappings will be indicated
by a magenta / red button (depending on the editor setting). It does not block the import process,
but it warns that animations may not be shared correctly.


**Note:** The auto-mapping uses pattern matching for the bone names. So we recommend

          to use common English names for bones.

After you set up the `bone_map`, several options are available in the sections below.


[Source image: retargeting3.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/assets_pipeline/img/retargeting3.webp)



### Remove Tracks


If you import resources as an [class_animationlibrary](../../classes/class_animationlibrary.md) that will be shared, we recommend to enable these options.
However, if you import resources as scenes, these should be disabled in some cases.
For example, if you import a character with animated accessories,
these options may cause the accessories to not animate.


#### Except Bone Transform


Removes any tracks except the bone Transform track from the animations.


#### Unimportant Positions


Removes Position tracks other than `root_bone` and `scale_base_bone`
defined in [class_skeletonprofile](../../classes/class_skeletonprofile.md) from the animations. In [class_skeletonprofilehumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html),
this means that to remove Position tracks other than "Root" and "Hips".
Since Godot 4, animations include Bone Rest in the Transform value. If you disable this option,
the animation may change the body shape unpredictably.


#### Unmapped Bones


Removes unmapped bone Transform tracks from the animations.


### Bone Renamer



#### Rename Bones


Rename the mapped bones.


#### Unique Node


Makes Skeleton a unique node with the name specified in the `skeleton_name`.
This allows the animation track paths to be unified independent of the scene hierarchy.


### Rest Fixer


Reference poses defined in [class_skeletonprofilehumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html) have the following rules:

* The humanoid is T-pose
* The humanoid is facing +Z in the Right-Handed Y-UP Coordinate System
* The humanoid should not have a Transform as Node
* Directs the +Y axis from the parent joint to the child joint
* +X rotation bends the joint like a muscle contracting

These rules are convenient definitions for blend animation and Inverse Kinematics (IK).
If your model does not match this definition, you need to fix it with these options.


#### Apply Node Transform


If the asset is not exported correctly for sharing, the imported Skeleton may have
a Transform as a Node. For example, a glTF exported from Blender with no "Apply Transform"
executed is one such case. It looks like the model matches the definition,
but the internal Transforms are different from the definition.
This option fixes such models by applying Transforms on import.


**Note:** If the imported scene contains objects other than Skeletons, this option may have a negative effect.



#### Normalize Position Tracks


Position track is used mostly for model movement, but sharing the moving animation
between models with different heights may cause the appearance of slipping
due to the difference in stride length. This option normalizes the Position track values
based on the `scale_base_bone` height. The `scale_base_bone` height is stored
in the Skeleton as the `motion_scale`, and the normalized Position track values is
multiplied by that value on playback. If this option is disabled, the Position tracks
is not normalized and the Skeleton's `motion_scale` is always imported as `1.0`.

With [class_skeletonprofilehumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html), `scale_base_bone` is "Hips", therefore the Hips' height is used as the `motion_scale`.


#### Overwrite Axis


Unifies the models' Bone Rests by overwriting it to match the reference poses defined in the [class_skeletonprofile](../../classes/class_skeletonprofile.md).


**Note:** This is the most important option for sharing animations in Godot 4,

          but be aware that this option can produce horrible results **if the original Bone Rest set externally is important**.
          If you want to share animations with keeping the original Bone Rest,
          consider to use the [Realtime Retarget Module](https://github.com/TokageItLab/realtime_retarget).


#### Fix Silhouette


Attempts to make the model's silhouette match that of the reference poses defined in the [class_skeletonprofile](../../classes/class_skeletonprofile.md),
such as T-Pose. This cannot fix silhouettes which are too different, and it may not work for fixing bone roll.

With [class_skeletonprofilehumanoid](https://docs.godotengine.org/en/4.7/classes/class_skeletonprofilehumanoid.html), this option does not need to be enabled for T-pose models,
but should be enabled for A-pose models. However in that case, the fixed foot results
may be bad depending on the heel height of the model, so it may be necessary to add
the [class_skeletonprofile](../../classes/class_skeletonprofile.md) bone names you do not want fixed in the `filter` array, as in the below example.


[Source image: retargeting4.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/assets_pipeline/img/retargeting4.webp)


Also, for models with bent knees or feet, it may be necessary to adjust the `scale_base_bone` height.
For that, you can use `base_height_adjustment` option.

Related: [Assets Pipeline hub](../../../Topic%20Hubs/Assets%20Pipeline.md) · [Library index](../../../INDEX.md) · [BoneMap](../../classes/class_bonemap.md) · [SkeletonProfile](../../classes/class_skeletonprofile.md) · [AnimationLibrary](../../classes/class_animationlibrary.md)
