---
title: "bpy.types.CompositorNode"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.CompositorNode.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.CompositorNode

[Archive index](../INDEX.md) · [Subject route](../Subjects/Compositor%20and%20Texture%20Nodes.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [CompositorNode](https://docs.blender.org/api/4.4/bpy.types.CompositorNode.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `CompositorNode`
- Python name exposed in `bpy.types`: `CompositorNode`
- RNA display name: Compositor Node

_This type has no class-level description in the extracted RNA metadata; member documentation below is preserved._

## Structural relationships

RNA base: [NodeInternal](https://docs.blender.org/api/4.4/bpy.types.NodeInternal.html) (not archived as a standalone type).

Archived immediate RNA subclasses: [CompositorNodeAlphaOver](CompositorNodeAlphaOver.md), [CompositorNodeAntiAliasing](CompositorNodeAntiAliasing.md), [CompositorNodeBilateralblur](CompositorNodeBilateralblur.md), [CompositorNodeBlur](CompositorNodeBlur.md), [CompositorNodeBokehBlur](CompositorNodeBokehBlur.md), [CompositorNodeBokehImage](CompositorNodeBokehImage.md), [CompositorNodeBoxMask](CompositorNodeBoxMask.md), [CompositorNodeBrightContrast](CompositorNodeBrightContrast.md), [CompositorNodeChannelMatte](CompositorNodeChannelMatte.md), [CompositorNodeChromaMatte](CompositorNodeChromaMatte.md), [CompositorNodeColorBalance](CompositorNodeColorBalance.md), [CompositorNodeColorCorrection](CompositorNodeColorCorrection.md), [CompositorNodeColorMatte](CompositorNodeColorMatte.md), [CompositorNodeColorSpill](CompositorNodeColorSpill.md), [CompositorNodeCombHSVA](CompositorNodeCombHSVA.md), [CompositorNodeCombRGBA](CompositorNodeCombRGBA.md), [CompositorNodeCombYCCA](CompositorNodeCombYCCA.md), [CompositorNodeCombYUVA](CompositorNodeCombYUVA.md), [CompositorNodeCombineColor](CompositorNodeCombineColor.md), [CompositorNodeCombineXYZ](CompositorNodeCombineXYZ.md), [CompositorNodeComposite](CompositorNodeComposite.md), [CompositorNodeConvertColorSpace](CompositorNodeConvertColorSpace.md), [CompositorNodeCornerPin](CompositorNodeCornerPin.md), [CompositorNodeCrop](CompositorNodeCrop.md), [CompositorNodeCryptomatte](CompositorNodeCryptomatte.md), [CompositorNodeCryptomatteV2](CompositorNodeCryptomatteV2.md), [CompositorNodeCurveRGB](CompositorNodeCurveRGB.md), [CompositorNodeCurveVec](CompositorNodeCurveVec.md), [CompositorNodeCustomGroup](CompositorNodeCustomGroup.md), [CompositorNodeDBlur](CompositorNodeDBlur.md), [CompositorNodeDefocus](CompositorNodeDefocus.md), [CompositorNodeDenoise](CompositorNodeDenoise.md), [CompositorNodeDespeckle](CompositorNodeDespeckle.md), [CompositorNodeDiffMatte](CompositorNodeDiffMatte.md), [CompositorNodeDilateErode](CompositorNodeDilateErode.md), [CompositorNodeDisplace](CompositorNodeDisplace.md), [CompositorNodeDistanceMatte](CompositorNodeDistanceMatte.md), [CompositorNodeDoubleEdgeMask](CompositorNodeDoubleEdgeMask.md), [CompositorNodeEllipseMask](CompositorNodeEllipseMask.md), [CompositorNodeExposure](CompositorNodeExposure.md), [CompositorNodeFilter](CompositorNodeFilter.md), [CompositorNodeFlip](CompositorNodeFlip.md), [CompositorNodeGamma](CompositorNodeGamma.md), [CompositorNodeGlare](CompositorNodeGlare.md), [CompositorNodeGroup](CompositorNodeGroup.md), [CompositorNodeHueCorrect](CompositorNodeHueCorrect.md), [CompositorNodeHueSat](CompositorNodeHueSat.md), [CompositorNodeIDMask](CompositorNodeIDMask.md), [CompositorNodeImage](CompositorNodeImage.md), [CompositorNodeInpaint](CompositorNodeInpaint.md), [CompositorNodeInvert](CompositorNodeInvert.md), [CompositorNodeKeying](CompositorNodeKeying.md), [CompositorNodeKeyingScreen](CompositorNodeKeyingScreen.md), [CompositorNodeKuwahara](CompositorNodeKuwahara.md), [CompositorNodeLensdist](CompositorNodeLensdist.md), [CompositorNodeLevels](CompositorNodeLevels.md), [CompositorNodeLumaMatte](CompositorNodeLumaMatte.md), [CompositorNodeMapRange](CompositorNodeMapRange.md), [CompositorNodeMapUV](CompositorNodeMapUV.md), [CompositorNodeMapValue](CompositorNodeMapValue.md), [CompositorNodeMask](CompositorNodeMask.md), [CompositorNodeMath](CompositorNodeMath.md), [CompositorNodeMixRGB](CompositorNodeMixRGB.md), [CompositorNodeMovieClip](CompositorNodeMovieClip.md), [CompositorNodeMovieDistortion](CompositorNodeMovieDistortion.md), [CompositorNodeNormal](CompositorNodeNormal.md), [CompositorNodeNormalize](CompositorNodeNormalize.md), [CompositorNodeOutputFile](CompositorNodeOutputFile.md), [CompositorNodePixelate](CompositorNodePixelate.md), [CompositorNodePlaneTrackDeform](CompositorNodePlaneTrackDeform.md), [CompositorNodePosterize](CompositorNodePosterize.md), [CompositorNodePremulKey](CompositorNodePremulKey.md), [CompositorNodeRGB](CompositorNodeRGB.md), [CompositorNodeRGBToBW](CompositorNodeRGBToBW.md), [CompositorNodeRLayers](CompositorNodeRLayers.md), [CompositorNodeRotate](CompositorNodeRotate.md), [CompositorNodeScale](CompositorNodeScale.md), [CompositorNodeSceneTime](CompositorNodeSceneTime.md), [CompositorNodeSepHSVA](CompositorNodeSepHSVA.md), [CompositorNodeSepRGBA](CompositorNodeSepRGBA.md), [CompositorNodeSepYCCA](CompositorNodeSepYCCA.md), [CompositorNodeSepYUVA](CompositorNodeSepYUVA.md), [CompositorNodeSeparateColor](CompositorNodeSeparateColor.md), [CompositorNodeSeparateXYZ](CompositorNodeSeparateXYZ.md), [CompositorNodeSetAlpha](CompositorNodeSetAlpha.md), [CompositorNodeSplit](CompositorNodeSplit.md), [CompositorNodeStabilize](CompositorNodeStabilize.md), [CompositorNodeSunBeams](CompositorNodeSunBeams.md), [CompositorNodeSwitch](CompositorNodeSwitch.md), [CompositorNodeSwitchView](CompositorNodeSwitchView.md), [CompositorNodeTexture](CompositorNodeTexture.md), [CompositorNodeTime](CompositorNodeTime.md), [CompositorNodeTonemap](CompositorNodeTonemap.md), [CompositorNodeTrackPos](CompositorNodeTrackPos.md), [CompositorNodeTransform](CompositorNodeTransform.md), [CompositorNodeTranslate](CompositorNodeTranslate.md), [CompositorNodeValToRGB](CompositorNodeValToRGB.md), [CompositorNodeValue](CompositorNodeValue.md), [CompositorNodeVecBlur](CompositorNodeVecBlur.md), [CompositorNodeViewer](CompositorNodeViewer.md), [CompositorNodeZcombine](CompositorNodeZcombine.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_nodetree.cc:10986](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_nodetree.cc#L10986) · [preserved source](../Sources/source/blender/makesrna/intern/rna_nodetree.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.
No additional properties are defined at this RNA level. See inherited members below.

## Functions defined at this RNA level


### function tag_need_exec

Tag the node for compositor update

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

## Inherited member routes


Inherited properties:

- [Node](Node.md): `bl_description`, `bl_height_default`, `bl_height_max`, `bl_height_min`, `bl_icon`, `bl_idname`, `bl_label`, `bl_static_type`, `bl_width_default`, `bl_width_max`, `bl_width_min`, `color`, `color_tag`, `dimensions`, `height`, `hide`, `inputs`, `internal_links`, `label`, `location`, `location_absolute`, `mute`, `name`, `outputs`, `parent`, `select`, `show_options`, `show_preview`, `show_texture`, `type`, `use_custom_color`, `warning_propagation`, `width`.

Inherited functions:

- [Node](Node.md): `copy`, `debug_zone_body_lazy_function_graph`, `debug_zone_lazy_function_graph`, `draw_buttons`, `draw_buttons_ext`, `draw_label`, `free`, `init`, `insert_link`, `is_registered_node_type`, `poll`, `poll_instance`, `socket_value_update`, `update`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of CompositorNode](../../../Capability%20Library/Blender%20Members/Types/CompositorNode/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
