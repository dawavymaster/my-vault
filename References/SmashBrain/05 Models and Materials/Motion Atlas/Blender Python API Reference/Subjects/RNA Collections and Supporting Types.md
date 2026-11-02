---
title: "Blender API \u2014 RNA Collections and Supporting Types"
tags: [index, blender-api]
---

# RNA Collections and Supporting Types

[Archive index](../INDEX.md) · [All subject routes](INDEX.md)

Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.

| Type | Extracted class description | Own properties | Own functions |
|---|---|---|---|
| [AddStrip](../Types/AddStrip.md) | Add Strip | 3 | 0 |
| [Addon](../Types/Addon.md) | Python add-ons to be loaded automatically | 2 | 0 |
| [AddonPreferences](../Types/AddonPreferences.md) | No class description exposed; documented members are available. | 1 | 0 |
| [Addons](../Types/Addons.md) | Collection of add-ons | 0 | 2 |
| [AdjustmentStrip](../Types/AdjustmentStrip.md) | Sequence strip to perform filter adjustments to layers below | 3 | 0 |
| [AlphaOverStrip](../Types/AlphaOverStrip.md) | Alpha Over Strip | 3 | 0 |
| [AlphaUnderStrip](../Types/AlphaUnderStrip.md) | Alpha Under Strip | 3 | 0 |
| [BlendImportContext](../Types/BlendImportContext.md) | Contextual data for a blendfile library/linked-data related operation. Currently only exposed as read-only data for the pre/post blendimport handlers | 3 | 0 |
| [BlendImportContextItem](../Types/BlendImportContextItem.md) | An item (representing a data-block) in a BlendImportContext data. Currently only exposed as read-only data for the pre/post linking handlers | 9 | 0 |
| [BlendImportContextLibrary](../Types/BlendImportContextLibrary.md) | Library (blendfile) reference in a BlendImportContext data. Currently only exposed as read-only data for the pre/post blendimport handlers | 1 | 0 |
| [BlendTexture](../Types/BlendTexture.md) | Procedural color blending texture | 2 | 0 |
| [BlenderRNA](../Types/BlenderRNA.md) | Blender RNA structure definitions | 1 | 0 |
| [BoolAttribute](../Types/BoolAttribute.md) | Geometry attribute that stores booleans | 1 | 0 |
| [BoolAttributeValue](../Types/BoolAttributeValue.md) | Bool value in geometry attribute | 1 | 0 |
| [BoolProperty](../Types/BoolProperty.md) | RNA boolean property definition | 5 | 0 |
| [ByteColorAttribute](../Types/ByteColorAttribute.md) | Geometry attribute that stores RGBA colors as positive integer values using 8-bits per channel | 1 | 0 |
| [ByteColorAttributeValue](../Types/ByteColorAttributeValue.md) | Color value in geometry attribute | 2 | 0 |
| [ByteIntAttribute](../Types/ByteIntAttribute.md) | Geometry attribute that stores 8-bit integers | 1 | 0 |
| [ByteIntAttributeValue](../Types/ByteIntAttributeValue.md) | 8-bit value in geometry attribute | 1 | 0 |
| [CacheObjectPath](../Types/CacheObjectPath.md) | Path of an object inside of an Alembic archive | 1 | 0 |
| [ChannelDriverVariables](../Types/ChannelDriverVariables.md) | Collection of channel driver Variables | 0 | 2 |
| [CloudsTexture](../Types/CloudsTexture.md) | Procedural noise texture | 6 | 0 |
| [ConstraintTarget](../Types/ConstraintTarget.md) | Target object for multi-target constraints | 2 | 0 |
| [ConstraintTargetBone](../Types/ConstraintTargetBone.md) | Target bone for multi-target constraints | 3 | 0 |
| [Context](../Types/Context.md) | Current windowmanager and data context | 20 | 1 |
| [CrossStrip](../Types/CrossStrip.md) | Cross Sequence | 3 | 0 |
| [DisplaySafeAreas](../Types/DisplaySafeAreas.md) | Safe areas used in 3D view and the sequencer | 4 | 0 |
| [DistortedNoiseTexture](../Types/DistortedNoiseTexture.md) | Procedural distorted noise texture | 5 | 0 |
| [DopeSheet](../Types/DopeSheet.md) | Settings for filtering the channels shown in animation editors | 40 | 0 |
| [EQCurveMappingData](../Types/EQCurveMappingData.md) | EQCurveMappingData | 1 | 0 |
| [EditBone](../Types/EditBone.md) | Edit mode bone in an armature data-block | 52 | 1 |
| [EffectStrip](../Types/EffectStrip.md) | Sequence strip applying an effect on the images created by other strips | 14 | 0 |
| [EnumProperty](../Types/EnumProperty.md) | RNA enumeration property definition, to choose from a number of predefined options | 5 | 0 |
| [EnumPropertyItem](../Types/EnumPropertyItem.md) | Definition of a choice in an RNA enum property | 5 | 0 |
| [FFmpegSettings](../Types/FFmpegSettings.md) | FFmpeg related settings for the scene | 20 | 0 |
| [FModifierCycles](../Types/FModifierCycles.md) | Repeat the values of the modified F-Curve | 4 | 0 |
| [FModifierEnvelope](../Types/FModifierEnvelope.md) | Scale the values of the modified F-Curve | 4 | 0 |
| [FModifierEnvelopeControlPoint](../Types/FModifierEnvelopeControlPoint.md) | Control point for envelope F-Modifier | 3 | 0 |
| [FModifierEnvelopeControlPoints](../Types/FModifierEnvelopeControlPoints.md) | Control points defining the shape of the envelope | 0 | 2 |
| [FModifierFunctionGenerator](../Types/FModifierFunctionGenerator.md) | Generate values using a built-in function | 6 | 0 |
| [FModifierGenerator](../Types/FModifierGenerator.md) | Deterministically generate values for the modified F-Curve | 4 | 0 |
| [FModifierLimits](../Types/FModifierLimits.md) | Limit the time/value ranges of the modified F-Curve | 8 | 0 |
| [FModifierNoise](../Types/FModifierNoise.md) | Give randomness to the modified F-Curve | 9 | 0 |
| [FModifierStepped](../Types/FModifierStepped.md) | Hold each interpolated value from the F-Curve for several frames without changing the timing | 4 | 0 |
| [Float2Attribute](../Types/Float2Attribute.md) | Geometry attribute that stores floating-point 2D vectors | 1 | 0 |
| [Float2AttributeValue](../Types/Float2AttributeValue.md) | 2D Vector value in geometry attribute | 1 | 0 |
| [Float4x4Attribute](../Types/Float4x4Attribute.md) | Geometry attribute that stores a 4 by 4 float matrix | 1 | 0 |
| [Float4x4AttributeValue](../Types/Float4x4AttributeValue.md) | Matrix value in geometry attribute | 1 | 0 |
| [FloatAttribute](../Types/FloatAttribute.md) | Geometry attribute that stores floating-point values | 1 | 0 |
| [FloatAttributeValue](../Types/FloatAttributeValue.md) | Floating-point value in geometry attribute | 1 | 0 |
| [FloatColorAttribute](../Types/FloatColorAttribute.md) | Geometry attribute that stores RGBA colors as floating-point values using 32-bits per channel | 1 | 0 |
| [FloatColorAttributeValue](../Types/FloatColorAttributeValue.md) | Color value in geometry attribute | 2 | 0 |
| [FloatProperty](../Types/FloatProperty.md) | RNA floating-point number (single precision) property definition | 11 | 0 |
| [FloatVectorAttribute](../Types/FloatVectorAttribute.md) | Geometry attribute that stores floating-point 3D vectors | 1 | 0 |
| [FloatVectorAttributeValue](../Types/FloatVectorAttributeValue.md) | Vector value in geometry attribute | 1 | 0 |
| [FloatVectorValueReadOnly](../Types/FloatVectorValueReadOnly.md) | No class description exposed; documented members are available. | 1 | 0 |
| [ForeachGeometryElementGenerationItem](../Types/ForeachGeometryElementGenerationItem.md) | No class description exposed; documented members are available. | 4 | 0 |
| [ForeachGeometryElementInputItem](../Types/ForeachGeometryElementInputItem.md) | No class description exposed; documented members are available. | 3 | 0 |
| [ForeachGeometryElementMainItem](../Types/ForeachGeometryElementMainItem.md) | No class description exposed; documented members are available. | 3 | 0 |
| [ForeachGeometryElementZoneViewerPathElem](../Types/ForeachGeometryElementZoneViewerPathElem.md) | No class description exposed; documented members are available. | 1 | 0 |
| [Function](../Types/Function.md) | RNA function definition | 7 | 0 |
| [FunctionNodeAlignEulerToVector](../Types/FunctionNodeAlignEulerToVector.md) | No class description exposed; documented members are available. | 2 | 2 |
| [FunctionNodeAlignRotationToVector](../Types/FunctionNodeAlignRotationToVector.md) | No class description exposed; documented members are available. | 2 | 2 |
| [FunctionNodeAxesToRotation](../Types/FunctionNodeAxesToRotation.md) | Create a rotation from a primary and (ideally orthogonal) secondary axis | 2 | 2 |
| [FunctionNodeAxisAngleToRotation](../Types/FunctionNodeAxisAngleToRotation.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeBooleanMath](../Types/FunctionNodeBooleanMath.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeCombineColor](../Types/FunctionNodeCombineColor.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeCombineMatrix](../Types/FunctionNodeCombineMatrix.md) | Construct a 4x4 matrix from its individual values | 0 | 2 |
| [FunctionNodeCombineTransform](../Types/FunctionNodeCombineTransform.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeCompare](../Types/FunctionNodeCompare.md) | No class description exposed; documented members are available. | 3 | 2 |
| [FunctionNodeEulerToRotation](../Types/FunctionNodeEulerToRotation.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeFindInString](../Types/FunctionNodeFindInString.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeFloatToInt](../Types/FunctionNodeFloatToInt.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeHashValue](../Types/FunctionNodeHashValue.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeInputBool](../Types/FunctionNodeInputBool.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeInputColor](../Types/FunctionNodeInputColor.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeInputInt](../Types/FunctionNodeInputInt.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeInputRotation](../Types/FunctionNodeInputRotation.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeInputSpecialCharacters](../Types/FunctionNodeInputSpecialCharacters.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeInputString](../Types/FunctionNodeInputString.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeInputVector](../Types/FunctionNodeInputVector.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeIntegerMath](../Types/FunctionNodeIntegerMath.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeInvertMatrix](../Types/FunctionNodeInvertMatrix.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeInvertRotation](../Types/FunctionNodeInvertRotation.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeMatrixDeterminant](../Types/FunctionNodeMatrixDeterminant.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeMatrixMultiply](../Types/FunctionNodeMatrixMultiply.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeProjectPoint](../Types/FunctionNodeProjectPoint.md) | Project a point using a matrix, using location, rotation, scale, and perspective divide | 0 | 2 |
| [FunctionNodeQuaternionToRotation](../Types/FunctionNodeQuaternionToRotation.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeRandomValue](../Types/FunctionNodeRandomValue.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeReplaceString](../Types/FunctionNodeReplaceString.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeRotateEuler](../Types/FunctionNodeRotateEuler.md) | No class description exposed; documented members are available. | 2 | 2 |
| [FunctionNodeRotateRotation](../Types/FunctionNodeRotateRotation.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeRotateVector](../Types/FunctionNodeRotateVector.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeRotationToAxisAngle](../Types/FunctionNodeRotationToAxisAngle.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeRotationToEuler](../Types/FunctionNodeRotationToEuler.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeRotationToQuaternion](../Types/FunctionNodeRotationToQuaternion.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeSeparateColor](../Types/FunctionNodeSeparateColor.md) | No class description exposed; documented members are available. | 1 | 2 |
| [FunctionNodeSeparateMatrix](../Types/FunctionNodeSeparateMatrix.md) | Split a 4x4 matrix into its individual values | 0 | 2 |
| [FunctionNodeSeparateTransform](../Types/FunctionNodeSeparateTransform.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeSliceString](../Types/FunctionNodeSliceString.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeStringLength](../Types/FunctionNodeStringLength.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeTransformDirection](../Types/FunctionNodeTransformDirection.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeTransformPoint](../Types/FunctionNodeTransformPoint.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeTransposeMatrix](../Types/FunctionNodeTransposeMatrix.md) | No class description exposed; documented members are available. | 0 | 2 |
| [FunctionNodeValueToString](../Types/FunctionNodeValueToString.md) | No class description exposed; documented members are available. | 1 | 2 |
| [GammaCrossStrip](../Types/GammaCrossStrip.md) | Gamma Cross Strip | 3 | 0 |
| [GaussianBlurStrip](../Types/GaussianBlurStrip.md) | Sequence strip creating a gaussian blur | 4 | 0 |
| [GlowStrip](../Types/GlowStrip.md) | Sequence strip creating a glow effect | 8 | 0 |
| [GpPaint](../Types/GpPaint.md) | No class description exposed; documented members are available. | 1 | 0 |
| [GroupNodeViewerPathElem](../Types/GroupNodeViewerPathElem.md) | No class description exposed; documented members are available. | 1 | 0 |
| [Histogram](../Types/Histogram.md) | Statistical view of the levels of color in an image | 2 | 0 |
| [IndexSwitchItem](../Types/IndexSwitchItem.md) | No class description exposed; documented members are available. | 1 | 0 |
| [Int2Attribute](../Types/Int2Attribute.md) | Geometry attribute that stores 2D integer vectors | 1 | 0 |
| [Int2AttributeValue](../Types/Int2AttributeValue.md) | 2D value in geometry attribute | 1 | 0 |
| [IntAttribute](../Types/IntAttribute.md) | Geometry attribute that stores integer values | 1 | 0 |
| [IntAttributeValue](../Types/IntAttributeValue.md) | Integer value in geometry attribute | 1 | 0 |
| [IntProperty](../Types/IntProperty.md) | RNA integer number property definition | 10 | 0 |
| [Key](../Types/Key.md) | Shape keys data-block containing different shapes of geometric data-blocks | 6 | 0 |
| [LayerObjects](../Types/LayerObjects.md) | Collections of objects | 2 | 0 |
| [LayoutPanelState](../Types/LayoutPanelState.md) | No class description exposed; documented members are available. | 1 | 0 |
| [Linesets](../Types/Linesets.md) | Line sets for associating lines and style parameters | 2 | 2 |
| [LoopColors](../Types/LoopColors.md) | Collection of vertex colors | 2 | 2 |
| [Macro](../Types/Macro.md) | Storage of a macro operator being executed, or registered after execution | 10 | 3 |
| [MagicTexture](../Types/MagicTexture.md) | Procedural noise texture | 2 | 0 |
| [MarbleTexture](../Types/MarbleTexture.md) | Procedural noise texture | 8 | 0 |
| [ModifierViewerPathElem](../Types/ModifierViewerPathElem.md) | No class description exposed; documented members are available. | 1 | 0 |
| [MulticamStrip](../Types/MulticamStrip.md) | Sequence strip to perform multicam editing | 4 | 0 |
| [MultiplyStrip](../Types/MultiplyStrip.md) | Multiply Strip | 3 | 0 |
| [MusgraveTexture](../Types/MusgraveTexture.md) | Procedural musgrave texture | 10 | 0 |
| [OverDropStrip](../Types/OverDropStrip.md) | Over Drop Strip | 3 | 0 |
| [PackedFile](../Types/PackedFile.md) | External file packed into the .blend file | 2 | 0 |
| [PathCompare](../Types/PathCompare.md) | Match paths against this value | 2 | 0 |
| [PathCompareCollection](../Types/PathCompareCollection.md) | Collection of paths | 0 | 2 |
| [PrimitiveBoolean](../Types/PrimitiveBoolean.md) | RNA wrapped boolean | 1 | 0 |
| [PrimitiveFloat](../Types/PrimitiveFloat.md) | RNA wrapped float | 1 | 0 |
| [PrimitiveInt](../Types/PrimitiveInt.md) | RNA wrapped int | 1 | 0 |
| [PrimitiveString](../Types/PrimitiveString.md) | RNA wrapped string | 1 | 0 |
| [Property](../Types/Property.md) | RNA property definition | 26 | 0 |
| [PropertyGroup](../Types/PropertyGroup.md) | Group of ID properties | 1 | 0 |
| [PropertyGroupItem](../Types/PropertyGroupItem.md) | Property that stores arbitrary, user defined properties | 14 | 0 |
| [QuaternionAttribute](../Types/QuaternionAttribute.md) | Geometry attribute that stores rotation | 1 | 0 |
| [QuaternionAttributeValue](../Types/QuaternionAttributeValue.md) | Rotation value in geometry attribute | 1 | 0 |
| [RaytraceEEVEE](../Types/RaytraceEEVEE.md) | Quality options for the raytracing pipeline | 8 | 0 |
| [ReadOnlyInteger](../Types/ReadOnlyInteger.md) | No class description exposed; documented members are available. | 1 | 0 |
| [RepeatItem](../Types/RepeatItem.md) | No class description exposed; documented members are available. | 3 | 0 |
| [RepeatZoneViewerPathElem](../Types/RepeatZoneViewerPathElem.md) | No class description exposed; documented members are available. | 1 | 0 |
| [RetimingKey](../Types/RetimingKey.md) | Key mapped to particular frame that can be moved to change playback speed | 1 | 1 |
| [RetimingKeys](../Types/RetimingKeys.md) | Collection of RetimingKey | 0 | 2 |
| [Scopes](../Types/Scopes.md) | Scopes for statistical view of an image | 7 | 0 |
| [ScriptDirectory](../Types/ScriptDirectory.md) | No class description exposed; documented members are available. | 2 | 0 |
| [ScriptDirectoryCollection](../Types/ScriptDirectoryCollection.md) | No class description exposed; documented members are available. | 0 | 2 |
| [Sculpt](../Types/Sculpt.md) | No class description exposed; documented members are available. | 33 | 0 |
| [SelectedUvElement](../Types/SelectedUvElement.md) | No class description exposed; documented members are available. | 2 | 0 |
| [ShaderFx](../Types/ShaderFx.md) | Effect affecting the Grease Pencil object | 6 | 0 |
| [ShaderFxBlur](../Types/ShaderFxBlur.md) | Gaussian Blur effect | 4 | 0 |
| [ShaderFxColorize](../Types/ShaderFxColorize.md) | Colorize effect | 4 | 0 |
| [ShaderFxFlip](../Types/ShaderFxFlip.md) | Flip effect | 2 | 0 |
| [ShaderFxGlow](../Types/ShaderFxGlow.md) | Glow effect | 10 | 0 |
| [ShaderFxPixel](../Types/ShaderFxPixel.md) | Pixelate effect | 2 | 0 |
| [ShaderFxRim](../Types/ShaderFxRim.md) | Rim effect | 6 | 0 |
| [ShaderFxShadow](../Types/ShaderFxShadow.md) | Shadow effect | 13 | 0 |
| [ShaderFxSwirl](../Types/ShaderFxSwirl.md) | Swirl effect | 4 | 0 |
| [ShaderFxWave](../Types/ShaderFxWave.md) | Wave Deformation effect | 4 | 0 |
| [ShapeKey](../Types/ShapeKey.md) | Shape key in a shape keys data-block | 12 | 3 |
| [ShapeKeyBezierPoint](../Types/ShapeKeyBezierPoint.md) | Point in a shape key for Bézier curves | 5 | 0 |
| [ShapeKeyCurvePoint](../Types/ShapeKeyCurvePoint.md) | Point in a shape key for curves | 3 | 0 |
| [ShapeKeyPoint](../Types/ShapeKeyPoint.md) | Point in a shape key | 1 | 0 |
| [Short2Attribute](../Types/Short2Attribute.md) | Geometry attribute that stores 2D integer vectors | 1 | 0 |
| [Short2AttributeValue](../Types/Short2AttributeValue.md) | 2D value in geometry attribute | 1 | 0 |
| [SpeedControlStrip](../Types/SpeedControlStrip.md) | Sequence strip to control the speed of other strips | 7 | 0 |
| [SpotLight](../Types/SpotLight.md) | Directional cone Light | 13 | 0 |
| [SpreadsheetColumn](../Types/SpreadsheetColumn.md) | Persistent data associated with a spreadsheet column | 2 | 0 |
| [SpreadsheetColumnID](../Types/SpreadsheetColumnID.md) | Data used to identify a spreadsheet column | 1 | 0 |
| [SpreadsheetRowFilter](../Types/SpreadsheetRowFilter.md) | No class description exposed; documented members are available. | 14 | 0 |
| [Stereo3dDisplay](../Types/Stereo3dDisplay.md) | Settings for stereo 3D display | 5 | 0 |
| [Stereo3dFormat](../Types/Stereo3dFormat.md) | Settings for stereo output | 6 | 0 |
| [StringAttribute](../Types/StringAttribute.md) | Geometry attribute that stores strings | 1 | 0 |
| [StringAttributeValue](../Types/StringAttributeValue.md) | String value in geometry attribute | 1 | 0 |
| [StringProperty](../Types/StringProperty.md) | RNA text string property definition | 2 | 0 |
| [Struct](../Types/Struct.md) | RNA structure definition | 10 | 0 |
| [StucciTexture](../Types/StucciTexture.md) | Procedural noise texture | 5 | 0 |
| [StudioLight](../Types/StudioLight.md) | Studio light | 8 | 0 |
| [StudioLights](../Types/StudioLights.md) | Collection of studio lights | 0 | 4 |
| [SubtractStrip](../Types/SubtractStrip.md) | Subtract Strip | 3 | 0 |
| [SunLight](../Types/SunLight.md) | Constant direction parallel ray Light | 12 | 0 |
| [Theme](../Types/Theme.md) | User interface styling and color settings | 25 | 0 |
| [ThemeAssetShelf](../Types/ThemeAssetShelf.md) | Theme settings for asset shelves | 2 | 0 |
| [ThemeBoneColorSet](../Types/ThemeBoneColorSet.md) | Theme settings for bone color sets | 4 | 0 |
| [ThemeClipEditor](../Types/ThemeClipEditor.md) | Theme settings for the Movie Clip Editor | 32 | 0 |
| [ThemeCollectionColor](../Types/ThemeCollectionColor.md) | Theme settings for collection colors | 1 | 0 |
| [ThemeConsole](../Types/ThemeConsole.md) | Theme settings for the Console | 7 | 0 |
| [ThemeDopeSheet](../Types/ThemeDopeSheet.md) | Theme settings for the Dope Sheet | 36 | 0 |
| [ThemeFileBrowser](../Types/ThemeFileBrowser.md) | Theme settings for the File Browser | 3 | 0 |
| [ThemeFontStyle](../Types/ThemeFontStyle.md) | Theme settings for Font | 7 | 0 |
| [ThemeGradientColors](../Types/ThemeGradientColors.md) | Theme settings for background colors and gradient | 3 | 0 |
| [ThemeGraphEditor](../Types/ThemeGraphEditor.md) | Theme settings for the graph editor | 34 | 0 |
| [ThemeImageEditor](../Types/ThemeImageEditor.md) | Theme settings for the Image Editor | 45 | 0 |
| [ThemeInfo](../Types/ThemeInfo.md) | Theme settings for Info | 15 | 0 |
| [ThemeNLAEditor](../Types/ThemeNLAEditor.md) | Theme settings for the NLA Editor | 26 | 0 |
| [ThemeNodeEditor](../Types/ThemeNodeEditor.md) | Theme settings for the Node Editor | 34 | 0 |
| [ThemeOutliner](../Types/ThemeOutliner.md) | Theme settings for the Outliner | 8 | 0 |
| [ThemePanelColors](../Types/ThemePanelColors.md) | Theme settings for panel colors | 3 | 0 |
| [ThemePreferences](../Types/ThemePreferences.md) | Theme settings for the Blender Preferences | 1 | 0 |
| [ThemeProperties](../Types/ThemeProperties.md) | Theme settings for the Properties | 3 | 0 |
| [ThemeSequenceEditor](../Types/ThemeSequenceEditor.md) | Theme settings for the Sequence Editor | 39 | 0 |
| [ThemeSpaceGeneric](../Types/ThemeSpaceGeneric.md) | No class description exposed; documented members are available. | 18 | 0 |
| [ThemeSpaceGradient](../Types/ThemeSpaceGradient.md) | No class description exposed; documented members are available. | 18 | 0 |
| [ThemeSpaceListGeneric](../Types/ThemeSpaceListGeneric.md) | No class description exposed; documented members are available. | 4 | 0 |
| [ThemeSpreadsheet](../Types/ThemeSpreadsheet.md) | Theme settings for the Spreadsheet | 3 | 0 |
| [ThemeStatusBar](../Types/ThemeStatusBar.md) | Theme settings for the Status Bar | 1 | 0 |
| [ThemeStripColor](../Types/ThemeStripColor.md) | Theme settings for strip colors | 1 | 0 |
| [ThemeStyle](../Types/ThemeStyle.md) | Theme settings for style sets | 3 | 0 |
| [ThemeTextEditor](../Types/ThemeTextEditor.md) | Theme settings for the Text Editor | 13 | 0 |
| [ThemeTopBar](../Types/ThemeTopBar.md) | Theme settings for the Top Bar | 1 | 0 |
| [ThemeUserInterface](../Types/ThemeUserInterface.md) | Theme settings for user interface elements | 52 | 0 |
| [ThemeView3D](../Types/ThemeView3D.md) | Theme settings for the 3D viewport | 79 | 0 |
| [ThemeWidgetColors](../Types/ThemeWidgetColors.md) | Theme settings for widget color sets | 10 | 0 |
| [ThemeWidgetStateColors](../Types/ThemeWidgetStateColors.md) | Theme settings for widget state colors | 11 | 0 |
| [Timer](../Types/Timer.md) | Window event timer | 3 | 0 |
| [TransformStrip](../Types/TransformStrip.md) | Sequence strip applying affine transformations to other strips | 10 | 0 |
| [USDHook](../Types/USDHook.md) | Defines callback functions to extend USD IO | 3 | 0 |
| [UVLoopLayers](../Types/UVLoopLayers.md) | Collection of UV map layers | 2 | 2 |
| [UVProjector](../Types/UVProjector.md) | UV projector used by the UV project modifier | 1 | 0 |
| [UnifiedPaintSettings](../Types/UnifiedPaintSettings.md) | Overrides for some of the active brush's settings | 13 | 0 |
| [UserAssetLibrary](../Types/UserAssetLibrary.md) | Settings to define a reusable library for Asset Browsers to use | 4 | 0 |
| [UserExtensionRepo](../Types/UserExtensionRepo.md) | Settings to define an extension repository | 13 | 0 |
| [UserExtensionRepoCollection](../Types/UserExtensionRepoCollection.md) | Collection of user extension repositories | 0 | 2 |
| [UserSolidLight](../Types/UserSolidLight.md) | Light used for Studio lighting in solid shading mode | 5 | 0 |
| [UvSculpt](../Types/UvSculpt.md) | No class description exposed; documented members are available. | 4 | 0 |
| [VectorFont](../Types/VectorFont.md) | Vector font for Text objects | 2 | 2 |
| [View2D](../Types/View2D.md) | Scroll and zoom for a 2D region | 0 | 2 |
| [ViewerNodeViewerPathElem](../Types/ViewerNodeViewerPathElem.md) | No class description exposed; documented members are available. | 1 | 0 |
| [ViewerPath](../Types/ViewerPath.md) | Path to data that is viewed | 1 | 0 |
| [ViewerPathElem](../Types/ViewerPathElem.md) | Element of a viewer path | 2 | 0 |
| [Volume](../Types/Volume.md) | Volume data-block for 3D volume grids | 18 | 0 |
| [VolumeDisplay](../Types/VolumeDisplay.md) | Volume object display settings for 3D viewport | 7 | 0 |
| [VolumeGrid](../Types/VolumeGrid.md) | 3D volume grid | 5 | 2 |
| [VolumeGrids](../Types/VolumeGrids.md) | 3D volume grids | 5 | 3 |
| [VolumeRender](../Types/VolumeRender.md) | Volume object render settings | 4 | 0 |
| [VoronoiTexture](../Types/VoronoiTexture.md) | Procedural voronoi texture | 10 | 0 |
| [WalkNavigation](../Types/WalkNavigation.md) | Walk navigation settings | 8 | 0 |
| [WipeStrip](../Types/WipeStrip.md) | Sequence strip creating a wipe transition | 7 | 0 |
| [WoodTexture](../Types/WoodTexture.md) | Procedural noise texture | 7 | 0 |
| [XrActionMap](../Types/XrActionMap.md) | No class description exposed; documented members are available. | 3 | 0 |
| [XrActionMapBinding](../Types/XrActionMapBinding.md) | Binding in an XR action map item | 8 | 0 |
| [XrActionMapBindings](../Types/XrActionMapBindings.md) | Collection of XR action map bindings | 0 | 4 |
| [XrActionMapItem](../Types/XrActionMapItem.md) | No class description exposed; documented members are available. | 18 | 0 |
| [XrActionMapItems](../Types/XrActionMapItems.md) | Collection of XR action map items | 0 | 4 |
| [XrActionMaps](../Types/XrActionMaps.md) | Collection of XR action maps | 0 | 4 |
| [XrComponentPath](../Types/XrComponentPath.md) | No class description exposed; documented members are available. | 1 | 0 |
| [XrComponentPaths](../Types/XrComponentPaths.md) | Collection of OpenXR component paths | 0 | 3 |
| [XrEventData](../Types/XrEventData.md) | XR Data for Window Manager Event | 13 | 0 |
| [XrSessionSettings](../Types/XrSessionSettings.md) | No class description exposed; documented members are available. | 51 | 0 |
| [XrSessionState](../Types/XrSessionState.md) | Runtime state information about the VR session | 8 | 14 |
| [XrUserPath](../Types/XrUserPath.md) | No class description exposed; documented members are available. | 1 | 0 |
| [XrUserPaths](../Types/XrUserPaths.md) | Collection of OpenXR user paths | 0 | 3 |
