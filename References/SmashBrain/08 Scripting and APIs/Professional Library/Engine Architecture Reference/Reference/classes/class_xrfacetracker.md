---
title: "Godot 4.7 - XRFaceTracker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrfacetracker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrfacetracker.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrfacetracker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRFaceTracker


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [XRTracker](https://docs.godotengine.org/en/4.7/classes/class_xrtracker.html) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A tracked face.



## Description


An instance of this object represents a tracked face and its corresponding blend shapes. The blend shapes come from the [Unified Expressions](https://docs.vrcft.io/docs/tutorial-avatars/tutorial-avatars-extras/unified-blendshapes) standard, and contain extended details and visuals for each blend shape. Additionally the [Tracking Standard Comparison](https://docs.vrcft.io/docs/tutorial-avatars/tutorial-avatars-extras/compatibility/overview) page documents the relationship between Unified Expressions and other standards.

As face trackers are turned on they are registered with the [XRServer](class_xrserver.md).



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+-----------------------------------------------------+----------------------------------------------------------------+--------------------------------------------------------------------+
| :ref:`PackedFloat32Array<class_PackedFloat32Array>` | :ref:`blend_shapes<class_XRFaceTracker_property_blend_shapes>` | ``PackedFloat32Array()``                                           |
+-----------------------------------------------------+----------------------------------------------------------------+--------------------------------------------------------------------+
| :ref:`TrackerType<enum_XRServer_TrackerType>`       | type                                                           | ``64`` (overrides :ref:`XRTracker<class_XRTracker_property_type>`) |
+-----------------------------------------------------+----------------------------------------------------------------+--------------------------------------------------------------------+
```




## Methods




```text
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_blend_shape<class_XRFaceTracker_method_get_blend_shape>`\ (\ blend_shape\: :ref:`BlendShapeEntry<enum_XRFaceTracker_BlendShapeEntry>`\ ) |const|                             |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_blend_shape<class_XRFaceTracker_method_set_blend_shape>`\ (\ blend_shape\: :ref:`BlendShapeEntry<enum_XRFaceTracker_BlendShapeEntry>`, weight\: :ref:`float<class_float>`\ ) |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **BlendShapeEntry**: `🔗`




Right eye looks outwards.




Right eye looks inwards.




Right eye looks upwards.




Right eye looks downwards.




Left eye looks outwards.




Left eye looks inwards.




Left eye looks upwards.




Left eye looks downwards.




Closes the right eyelid.




Closes the left eyelid.




Squeezes the right eye socket muscles.




Squeezes the left eye socket muscles.




Right eyelid widens beyond relaxed.




Left eyelid widens beyond relaxed.




Dilates the right eye pupil.




Dilates the left eye pupil.




Constricts the right eye pupil.




Constricts the left eye pupil.




Right eyebrow pinches in.




Left eyebrow pinches in.




Outer right eyebrow pulls down.




Outer left eyebrow pulls down.




Inner right eyebrow pulls up.




Inner left eyebrow pulls up.




Outer right eyebrow pulls up.




Outer left eyebrow pulls up.




Right side face sneers.




Left side face sneers.




Right side nose canal dilates.




Left side nose canal dilates.




Right side nose canal constricts.




Left side nose canal constricts.




Raises the right side cheek.




Raises the left side cheek.




Puffs the right side cheek.




Puffs the left side cheek.




Sucks in the right side cheek.




Sucks in the left side cheek.




Opens jawbone.




Closes the mouth.




Pushes jawbone right.




Pushes jawbone left.




Pushes jawbone forward.




Pushes jawbone backward.




Flexes jaw muscles.




Raises the jawbone.




Upper right lip part tucks in the mouth.




Upper left lip part tucks in the mouth.




Lower right lip part tucks in the mouth.




Lower left lip part tucks in the mouth.




Right lip corner folds into the mouth.




Left lip corner folds into the mouth.




Upper right lip part pushes into a funnel.




Upper left lip part pushes into a funnel.




Lower right lip part pushes into a funnel.




Lower left lip part pushes into a funnel.




Upper right lip part pushes outwards.




Upper left lip part pushes outwards.




Lower right lip part pushes outwards.




Lower left lip part pushes outwards.




Upper right part of the lip pulls up.




Upper left part of the lip pulls up.




Lower right part of the lip pulls up.




Lower left part of the lip pulls up.




Upper right lip part pushes in the cheek.




Upper left lip part pushes in the cheek.




Moves upper lip right.




Moves upper lip left.




Moves lower lip right.




Moves lower lip left.




Right lip corner pulls diagonally up and out.




Left lip corner pulls diagonally up and out.




Right corner lip slants up.




Left corner lip slants up.




Right corner lip pulls down.




Left corner lip pulls down.




Mouth corner lip pulls out and down.




Mouth corner lip pulls out and down.




Right lip corner is pushed backwards.




Left lip corner is pushed backwards.




Raises and slightly pushes out the upper mouth.




Raises and slightly pushes out the lower mouth.




Right side lips press and flatten together vertically.




Left side lips press and flatten together vertically.




Right side lips squeeze together horizontally.




Left side lips squeeze together horizontally.




Tongue visibly sticks out of the mouth.




Tongue points upwards.




Tongue points downwards.




Tongue points right.




Tongue points left.




Sides of the tongue funnel, creating a roll.




Tongue arches up then down inside the mouth.




Tongue arches down then up inside the mouth.




Tongue squishes together and thickens.




Tongue flattens and thins out.




Tongue tip rotates clockwise, with the rest following gradually.




Tongue tip rotates counter-clockwise, with the rest following gradually.




Inner mouth throat closes.




The Adam's apple visibly swallows.




Right side neck visibly flexes.




Left side neck visibly flexes.




Closes both eye lids.




Widens both eye lids.




Squints both eye lids.




Dilates both pupils.




Constricts both pupils.




Pulls the right eyebrow down and in.




Pulls the left eyebrow down and in.




Pulls both eyebrows down and in.




Right brow appears worried.




Left brow appears worried.




Both brows appear worried.




Entire face sneers.




Both nose canals dilate.




Both nose canals constrict.




Puffs both cheeks.




Sucks in both cheeks.




Raises both cheeks.




Tucks in the upper lips.




Tucks in the lower lips.




Tucks in both lips.




Funnels in the upper lips.




Funnels in the lower lips.




Funnels in both lips.




Upper lip part pushes outwards.




Lower lip part pushes outwards.




Lips push outwards.




Raises the upper lips.




Lowers the lower lips.




Mouth opens, revealing teeth.




Moves mouth right.




Moves mouth left.




Right side of the mouth smiles.




Left side of the mouth smiles.




Mouth expresses a smile.




Right side of the mouth expresses sadness.




Left side of the mouth expresses sadness.




Mouth expresses sadness.




Mouth stretches.




Lip corners dimple.




Mouth tightens.




Mouth presses together.




Represents the size of the `BlendShapeEntry` enum.


----



## Property Descriptions






- |void| **set_blend_shapes**\ (\ value\: [PackedFloat32Array](class_packedfloat32array.md)\ )
- [PackedFloat32Array](class_packedfloat32array.md) **get_blend_shapes**\ (\ )

The array of face blend shape weights with indices corresponding to the `BlendShapeEntry` enum.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedFloat32Array](class_packedfloat32array.md) for more details.


----



## Method Descriptions





Returns the requested face blend shape weight.


----



|void| **set_blend_shape**\ (\ blend_shape\: `BlendShapeEntry`, weight\: [float](class_float.md)\ ) `🔗`

Sets a face blend shape weight.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [XRServer](class_xrserver.md) · [PackedFloat32Array](class_packedfloat32array.md) · [float](class_float.md)
