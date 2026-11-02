---
title: "Godot 4.7 - VisualShaderNode"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernode.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernode.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernode.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNode


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [VisualShaderNodeBillboard](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodebillboard.html), [VisualShaderNodeClamp](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeclamp.html), [VisualShaderNodeColorFunc](class_visualshadernodecolorfunc.md), [VisualShaderNodeColorOp](class_visualshadernodecolorop.md), [VisualShaderNodeCompare](class_visualshadernodecompare.md), [VisualShaderNodeConstant](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeconstant.html), [VisualShaderNodeCubemap](class_visualshadernodecubemap.md), [VisualShaderNodeCustom](class_visualshadernodecustom.md), [VisualShaderNodeDerivativeFunc](class_visualshadernodederivativefunc.md), [VisualShaderNodeDeterminant](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodedeterminant.html), [VisualShaderNodeDistanceFade](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodedistancefade.html), [VisualShaderNodeDotProduct](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodedotproduct.html), [VisualShaderNodeFloatFunc](class_visualshadernodefloatfunc.md), [VisualShaderNodeFloatOp](class_visualshadernodefloatop.md), [VisualShaderNodeFresnel](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodefresnel.html), [VisualShaderNodeIf](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeif.html), [VisualShaderNodeInput](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeinput.html), [VisualShaderNodeIntFunc](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeintfunc.html), [VisualShaderNodeIntOp](class_visualshadernodeintop.md), [VisualShaderNodeIs](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeis.html), [VisualShaderNodeLinearSceneDepth](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodelinearscenedepth.html), [VisualShaderNodeMix](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodemix.html), [VisualShaderNodeMultiplyAdd](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodemultiplyadd.html), [VisualShaderNodeOuterProduct](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeouterproduct.html), [VisualShaderNodeOutput](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeoutput.html), [VisualShaderNodeParameter](class_visualshadernodeparameter.md), [VisualShaderNodeParameterRef](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeparameterref.html), [VisualShaderNodeParticleAccelerator](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeparticleaccelerator.html), [VisualShaderNodeParticleConeVelocity](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeparticleconevelocity.html), [VisualShaderNodeParticleEmit](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeparticleemit.html), [VisualShaderNodeParticleEmitter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeparticleemitter.html), [VisualShaderNodeParticleMultiplyByAxisAngle](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeparticlemultiplybyaxisangle.html), [VisualShaderNodeParticleRandomness](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeparticlerandomness.html), [VisualShaderNodeProximityFade](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeproximityfade.html), [VisualShaderNodeRandomRange](https://docs.godotengine.org/en/4.7/classes/class_visualshadernoderandomrange.html), [VisualShaderNodeRemap](class_visualshadernoderemap.md), [VisualShaderNodeReroute](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodereroute.html), [VisualShaderNodeResizableBase](https://docs.godotengine.org/en/4.7/classes/class_visualshadernoderesizablebase.html), [VisualShaderNodeRotationByAxis](https://docs.godotengine.org/en/4.7/classes/class_visualshadernoderotationbyaxis.html), [VisualShaderNodeSample3D](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodesample3d.html), [VisualShaderNodeScreenNormalWorldSpace](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodescreennormalworldspace.html), [VisualShaderNodeScreenUVToSDF](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodescreenuvtosdf.html), [VisualShaderNodeSDFRaymarch](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodesdfraymarch.html), [VisualShaderNodeSDFToScreenUV](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodesdftoscreenuv.html), [VisualShaderNodeSmoothStep](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodesmoothstep.html), [VisualShaderNodeStep](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodestep.html), [VisualShaderNodeSwitch](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeswitch.html), [VisualShaderNodeTexture](class_visualshadernodetexture.md), [VisualShaderNodeTextureSDF](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetexturesdf.html), [VisualShaderNodeTextureSDFNormal](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetexturesdfnormal.html), [VisualShaderNodeTransformCompose](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetransformcompose.html), [VisualShaderNodeTransformDecompose](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetransformdecompose.html), [VisualShaderNodeTransformFunc](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetransformfunc.html), [VisualShaderNodeTransformOp](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetransformop.html), [VisualShaderNodeTransformVecMult](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetransformvecmult.html), [VisualShaderNodeUIntFunc](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeuintfunc.html), [VisualShaderNodeUIntOp](class_visualshadernodeuintop.md), [VisualShaderNodeUVFunc](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeuvfunc.html), [VisualShaderNodeUVPolarCoord](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeuvpolarcoord.html), [VisualShaderNodeVarying](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodevarying.html), [VisualShaderNodeVectorBase](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodevectorbase.html), [VisualShaderNodeWorldPositionFromDepth](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeworldpositionfromdepth.html)

Base class for [VisualShader](class_visualshader.md) nodes. Not related to scene nodes.



## Description


Visual shader graphs consist of various nodes. Each node in the graph is a separate object and they are represented as a rectangular boxes with title and a set of properties. Each node also has connection ports that allow to connect it to another nodes and control the flow of the shader.



## Tutorials


- [Using VisualShaders](../tutorials/shaders/visual_shaders.md)



## Properties




```text
+-----------------------+---------------------------------------------------------------------------------------------+--------+
| :ref:`int<class_int>` | :ref:`linked_parent_graph_frame<class_VisualShaderNode_property_linked_parent_graph_frame>` | ``-1`` |
+-----------------------+---------------------------------------------------------------------------------------------+--------+
| :ref:`int<class_int>` | :ref:`output_port_for_preview<class_VisualShaderNode_property_output_port_for_preview>`     | ``-1`` |
+-----------------------+---------------------------------------------------------------------------------------------+--------+
```




## Methods




```text
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`clear_default_input_values<class_VisualShaderNode_method_clear_default_input_values>`\ (\ )                                                                                                                             |
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_default_input_port<class_VisualShaderNode_method_get_default_input_port>`\ (\ type\: :ref:`PortType<enum_VisualShaderNode_PortType>`\ ) |const|                                                                     |
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`     | :ref:`get_default_input_values<class_VisualShaderNode_method_get_default_input_values>`\ (\ ) |const|                                                                                                                         |
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`get_input_port_default_value<class_VisualShaderNode_method_get_input_port_default_value>`\ (\ port\: :ref:`int<class_int>`\ ) |const|                                                                                   |
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`remove_input_port_default_value<class_VisualShaderNode_method_remove_input_port_default_value>`\ (\ port\: :ref:`int<class_int>`\ )                                                                                     |
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_default_input_values<class_VisualShaderNode_method_set_default_input_values>`\ (\ values\: :ref:`Array<class_Array>`\ )                                                                                             |
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_input_port_default_value<class_VisualShaderNode_method_set_input_port_default_value>`\ (\ port\: :ref:`int<class_int>`, value\: :ref:`Variant<class_Variant>`, prev_value\: :ref:`Variant<class_Variant>` = null\ ) |
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **PortType**: `🔗`




Floating-point scalar. Translated to `float` type in shader code.




Integer scalar. Translated to `int` type in shader code.




Unsigned integer scalar. Translated to `uint` type in shader code.




2D vector of floating-point values. Translated to `vec2` type in shader code.




3D vector of floating-point values. Translated to `vec3` type in shader code.




4D vector of floating-point values. Translated to `vec4` type in shader code.




Boolean type. Translated to `bool` type in shader code.




Transform type. Translated to `mat4` type in shader code.




Sampler type. Translated to reference of sampler uniform in shader code. Can only be used for input ports in non-uniform nodes.




Represents the size of the `PortType` enum.


----



## Property Descriptions






- |void| **set_frame**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_frame**\ (\ )

Represents the index of the frame this node is linked to. If set to `-1` the node is not linked to any frame.


----





- |void| **set_output_port_for_preview**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_output_port_for_preview**\ (\ )

Sets the output port index which will be showed for preview. If set to `-1` no port will be open for preview.


----



## Method Descriptions




|void| **clear_default_input_values**\ (\ ) `🔗`

Clears the default input ports value.


----




Returns the input port which should be connected by default when this node is created as a result of dragging a connection from an existing node to the empty space on the graph.


----




Returns an [Array](class_array.md) containing default values for all of the input ports of the node in the form `[index0, value0, index1, value1, ...]`.


----




Returns the default value of the input `port`.


----



|void| **remove_input_port_default_value**\ (\ port\: [int](class_int.md)\ ) `🔗`

Removes the default value of the input `port`.


----



|void| **set_default_input_values**\ (\ values\: [Array](class_array.md)\ ) `🔗`

Sets the default input ports values using an [Array](class_array.md) of the form `[index0, value0, index1, value1, ...]`. For example: `[0, Vector3(0, 0, 0), 1, Vector3(0, 0, 0)]`.


----



|void| **set_input_port_default_value**\ (\ port\: [int](class_int.md), value\: [Variant](class_variant.md), prev_value\: [Variant](class_variant.md) = null\ ) `🔗`

Sets the default `value` for the selected input `port`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [VisualShaderNodeColorFunc](class_visualshadernodecolorfunc.md) · [VisualShaderNodeColorOp](class_visualshadernodecolorop.md) · [VisualShaderNodeCompare](class_visualshadernodecompare.md) · [VisualShaderNodeCubemap](class_visualshadernodecubemap.md) · [VisualShaderNodeCustom](class_visualshadernodecustom.md) · [VisualShaderNodeDerivativeFunc](class_visualshadernodederivativefunc.md) · [VisualShaderNodeFloatFunc](class_visualshadernodefloatfunc.md) · [VisualShaderNodeFloatOp](class_visualshadernodefloatop.md) · [VisualShaderNodeIntOp](class_visualshadernodeintop.md) · [VisualShaderNodeParameter](class_visualshadernodeparameter.md) · [VisualShaderNodeRemap](class_visualshadernoderemap.md) · [VisualShaderNodeTexture](class_visualshadernodetexture.md) · [VisualShaderNodeUIntOp](class_visualshadernodeuintop.md) · [VisualShader](class_visualshader.md) · [int](class_int.md) · [Array](class_array.md) · [Variant](class_variant.md) · [Using VisualShaders](../tutorials/shaders/visual_shaders.md)
