---
title: "Godot 4.7 - NavigationPathQueryResult2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "navigation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_navigationpathqueryresult2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_navigationpathqueryresult2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_navigationpathqueryresult2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# NavigationPathQueryResult2D


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents the result of a 2D pathfinding query.



## Description


This class stores the result of a 2D navigation path query from the [NavigationServer2D](class_navigationserver2d.md).



## Tutorials


- [Using NavigationPathQueryObjects](../tutorials/navigation/navigation_using_navigationpathqueryobjects.md)



## Properties




```text
+-----------------------------------------------------+----------------------------------------------------------------------------------+--------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`path<class_NavigationPathQueryResult2D_property_path>`                     | ``PackedVector2Array()`` |
+-----------------------------------------------------+----------------------------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`path_length<class_NavigationPathQueryResult2D_property_path_length>`       | ``0.0``                  |
+-----------------------------------------------------+----------------------------------------------------------------------------------+--------------------------+
| :ref:`PackedInt64Array<class_PackedInt64Array>`     | :ref:`path_owner_ids<class_NavigationPathQueryResult2D_property_path_owner_ids>` | ``PackedInt64Array()``   |
+-----------------------------------------------------+----------------------------------------------------------------------------------+--------------------------+
| :ref:`Array<class_Array>`\[:ref:`RID<class_RID>`\]  | :ref:`path_rids<class_NavigationPathQueryResult2D_property_path_rids>`           | ``[]``                   |
+-----------------------------------------------------+----------------------------------------------------------------------------------+--------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`     | :ref:`path_types<class_NavigationPathQueryResult2D_property_path_types>`         | ``PackedInt32Array()``   |
+-----------------------------------------------------+----------------------------------------------------------------------------------+--------------------------+
```




## Methods




```text
+--------+--------------------------------------------------------------------+
| |void| | :ref:`reset<class_NavigationPathQueryResult2D_method_reset>`\ (\ ) |
+--------+--------------------------------------------------------------------+
```



----



## Enumerations




enum **PathSegmentType**: `🔗`




This segment of the path goes through a region.




This segment of the path goes through a link.


----



## Property Descriptions






- |void| **set_path**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_path**\ (\ )

The resulting path array from the navigation query. All path array positions are in global coordinates. Without customized query parameters this is the same path as returned by [NavigationServer2D.map_get_path()](class_navigationserver2d.md).

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.


----





- |void| **set_path_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_path_length**\ (\ )

Returns the length of the path.


----





- |void| **set_path_owner_ids**\ (\ value\: [PackedInt64Array](class_packedint64array.md)\ )
- [PackedInt64Array](class_packedint64array.md) **get_path_owner_ids**\ (\ )

The `ObjectID`\ s of the [Object](class_object.md)\ s which manage the regions and links each point of the path goes through.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedInt64Array](class_packedint64array.md) for more details.


----





- |void| **set_path_rids**\ (\ value\: [Array](class_array.md)\[[RID](class_rid.md)\]\ )
- [Array](class_array.md)\[[RID](class_rid.md)\] **get_path_rids**\ (\ )

The [RID](class_rid.md)\ s of the regions and links that each point of the path goes through.


----





- |void| **set_path_types**\ (\ value\: [PackedInt32Array](class_packedint32array.md)\ )
- [PackedInt32Array](class_packedint32array.md) **get_path_types**\ (\ )

The type of navigation primitive (region or link) that each point of the path goes through.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedInt32Array](class_packedint32array.md) for more details.


----



## Method Descriptions




|void| **reset**\ (\ ) `🔗`

Reset the result object to its initial state. This is useful to reuse the object across multiple queries.

Related: [Navigation hub](../../Topic%20Hubs/Navigation.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [NavigationServer2D](class_navigationserver2d.md) · [PackedVector2Array](class_packedvector2array.md) · [float](class_float.md) · [PackedInt64Array](class_packedint64array.md) · [Array](class_array.md) · [RID](class_rid.md) · [PackedInt32Array](class_packedint32array.md) · [Using NavigationPathQueryObjects](../tutorials/navigation/navigation_using_navigationpathqueryobjects.md)
