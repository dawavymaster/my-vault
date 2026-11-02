---
title: "Godot 4.7 - XRBodyTracker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrbodytracker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrbodytracker.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrbodytracker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRBodyTracker


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [XRPositionalTracker](class_xrpositionaltracker.md) **<** [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A tracked body in XR.



## Description


A body tracking system will create an instance of this object and add it to the [XRServer](class_xrserver.md). This tracking system will then obtain skeleton data, convert it to the Godot Humanoid skeleton and store this data on the **XRBodyTracker** object.

Use [XRBodyModifier3D](class_xrbodymodifier3d.md) to animate a body mesh using body tracking data.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+--------------------------------------------------------------+--------------------------------------------------------------------------+--------------------------------------------------------------------+
| |bitfield|\[:ref:`BodyFlags<enum_XRBodyTracker_BodyFlags>`\] | :ref:`body_flags<class_XRBodyTracker_property_body_flags>`               | ``0``                                                              |
+--------------------------------------------------------------+--------------------------------------------------------------------------+--------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                      | :ref:`has_tracking_data<class_XRBodyTracker_property_has_tracking_data>` | ``false``                                                          |
+--------------------------------------------------------------+--------------------------------------------------------------------------+--------------------------------------------------------------------+
| :ref:`TrackerType<enum_XRServer_TrackerType>`                | type                                                                     | ``32`` (overrides :ref:`XRTracker<class_XRTracker_property_type>`) |
+--------------------------------------------------------------+--------------------------------------------------------------------------+--------------------------------------------------------------------+
```




## Methods




```text
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`JointFlags<enum_XRBodyTracker_JointFlags>`\] | :ref:`get_joint_flags<class_XRBodyTracker_method_get_joint_flags>`\ (\ joint\: :ref:`Joint<enum_XRBodyTracker_Joint>`\ ) |const|                                                                 |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`                          | :ref:`get_joint_transform<class_XRBodyTracker_method_get_joint_transform>`\ (\ joint\: :ref:`Joint<enum_XRBodyTracker_Joint>`\ ) |const|                                                         |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`set_joint_flags<class_XRBodyTracker_method_set_joint_flags>`\ (\ joint\: :ref:`Joint<enum_XRBodyTracker_Joint>`, flags\: |bitfield|\[:ref:`JointFlags<enum_XRBodyTracker_JointFlags>`\]\ ) |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`set_joint_transform<class_XRBodyTracker_method_set_joint_transform>`\ (\ joint\: :ref:`Joint<enum_XRBodyTracker_Joint>`, transform\: :ref:`Transform3D<class_Transform3D>`\ )              |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




flags **BodyFlags**: `🔗`




Upper body tracking supported.




Lower body tracking supported.




Hand tracking supported.


----



enum **Joint**: `🔗`




Root joint.




Hips joint.




Spine joint.




Chest joint.




Upper chest joint.




Neck joint.




Head joint.




Head tip joint.




Left shoulder joint.




Left upper arm joint.




Left lower arm joint.




Right shoulder joint.




Right upper arm joint.




Right lower arm joint.




Left upper leg joint.




Left lower leg joint.




Left foot joint.




Left toes joint.




Right upper leg joint.




Right lower leg joint.




Right foot joint.




Right toes joint.




Left hand joint.




Left palm joint.




Left wrist joint.




Left thumb metacarpal joint.




Left thumb phalanx proximal joint.




Left thumb phalanx distal joint.




Left thumb tip joint.




Left index finger metacarpal joint.




Left index finger phalanx proximal joint.




Left index finger phalanx intermediate joint.




Left index finger phalanx distal joint.




Left index finger tip joint.




Left middle finger metacarpal joint.




Left middle finger phalanx proximal joint.




Left middle finger phalanx intermediate joint.




Left middle finger phalanx distal joint.




Left middle finger tip joint.




Left ring finger metacarpal joint.




Left ring finger phalanx proximal joint.




Left ring finger phalanx intermediate joint.




Left ring finger phalanx distal joint.




Left ring finger tip joint.




Left pinky finger metacarpal joint.




Left pinky finger phalanx proximal joint.




Left pinky finger phalanx intermediate joint.




Left pinky finger phalanx distal joint.




Left pinky finger tip joint.




Right hand joint.




Right palm joint.




Right wrist joint.




Right thumb metacarpal joint.




Right thumb phalanx proximal joint.




Right thumb phalanx distal joint.




Right thumb tip joint.




Right index finger metacarpal joint.




Right index finger phalanx proximal joint.




Right index finger phalanx intermediate joint.




Right index finger phalanx distal joint.




Right index finger tip joint.




Right middle finger metacarpal joint.




Right middle finger phalanx proximal joint.




Right middle finger phalanx intermediate joint.




Right middle finger phalanx distal joint.




Right middle finger tip joint.




Right ring finger metacarpal joint.




Right ring finger phalanx proximal joint.




Right ring finger phalanx intermediate joint.




Right ring finger phalanx distal joint.




Right ring finger tip joint.




Right pinky finger metacarpal joint.




Right pinky finger phalanx proximal joint.




Right pinky finger phalanx intermediate joint.




Right pinky finger phalanx distal joint.




Right pinky finger tip joint.




Lower chest joint.




Left scapula joint.




Left wrist twist joint.




Right scapula joint.




Right wrist twist joint.




Left foot twist joint.




Left heel joint.




Left middle foot joint.




Right foot twist joint.




Right heel joint.




Right middle foot joint.




Represents the size of the `Joint` enum.


----



flags **JointFlags**: `🔗`




The joint's orientation data is valid.




The joint's orientation is actively tracked. May not be set if tracking has been temporarily lost.




The joint's position data is valid.




The joint's position is actively tracked. May not be set if tracking has been temporarily lost.


----



## Property Descriptions




|bitfield|\[`BodyFlags`\] **body_flags** = `0` `🔗`


- |void| **set_body_flags**\ (\ value\: |bitfield|\[`BodyFlags`\]\ )
- |bitfield|\[`BodyFlags`\] **get_body_flags**\ (\ )

The type of body tracking data captured.


----





- |void| **set_has_tracking_data**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_has_tracking_data**\ (\ )

If `true`, the body tracking data is valid.


----



## Method Descriptions




|bitfield|\[`JointFlags`\] **get_joint_flags**\ (\ joint\: `Joint`\ ) |const| `🔗`

Returns flags about the validity of the tracking data for the given body joint.


----




Returns the transform for the given body joint.


----



|void| **set_joint_flags**\ (\ joint\: `Joint`, flags\: |bitfield|\[`JointFlags`\]\ ) `🔗`

Sets flags about the validity of the tracking data for the given body joint.


----



|void| **set_joint_transform**\ (\ joint\: `Joint`, transform\: [Transform3D](class_transform3d.md)\ ) `🔗`

Sets the transform for the given body joint.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [XRPositionalTracker](class_xrpositionaltracker.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [XRServer](class_xrserver.md) · [XRBodyModifier3D](class_xrbodymodifier3d.md) · [bool](class_bool.md) · [Transform3D](class_transform3d.md)
