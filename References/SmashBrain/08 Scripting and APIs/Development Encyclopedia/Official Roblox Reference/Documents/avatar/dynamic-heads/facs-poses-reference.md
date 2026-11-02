---
title: FACS poses reference — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/dynamic-heads/facs-poses-reference.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/dynamic-heads/facs-poses-reference.md
license: CC-BY-4.0 prose; MIT code samples
---

# FACS poses reference

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/dynamic-heads/facs-poses-reference.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The [Facial Action Coding System](https://en.wikipedia.org/wiki/Facial_Action_Coding_System) (FACS) is a comprehensive, anatomically-based system for describing all visually discernible facial movement. This system breaks down all facial expressions into individual types of muscle movement, such as `LeftEyeClosed` or `MouthLeft`. You can [configure](../../art/characters/facial-animation/create-basic-heads.md#pose-the-joints) and store these muscle movements, or **poses**, within the head model through a third-party modeling software, such as [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview). When you import the head model into Studio, you can then access and [animate](../../art/characters/facial-animation/animate-heads.md) these poses to create lively facial expressions.

The following is a list of 50 base poses that you can use in Roblox to portray a wide range of face emotions. Except for the first neutral pose, the order of poses you save to your character model doesn't matter since this information is set during the [mapping](../../art/characters/facial-animation/create-basic-heads.md#map-each-pose) process as a custom property.



If you intend to publish your avatar to the Marketplace, your avatar head must include the required [17 facial base poses](specifications.md#facs-poses). Marketplace validation rejects assets that do not include these 17 required base poses.



You can combine multiple FACS base poses together in one animation frame to create complex facial expressions. However, some combinations of poses might collide unless you also add a [corrective](../../art/characters/facial-animation/create-basic-heads.md#combination-poses) to their full default values.

## LeftEyeClosed



 If publishing to the Marketplace, your avatar asset must include this pose.



[LeftEyeClosed](../../reference/engine/classes/FaceControls.md) closes the character's left eyelid.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftEyeClosedA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftEyeClosedB.mp4)

</GridContainer>

## RightEyeClosed



 If publishing to the Marketplace, your avatar asset must include this pose.



[RightEyeClosed](../../reference/engine/classes/FaceControls.md) closes the character's right eyelid.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightEyeClosedA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightEyeClosedB.mp4)

</GridContainer>

## EyesLookDown



 If publishing to the Marketplace, your avatar asset must include this pose.



[EyesLookDown](../../reference/engine/classes/FaceControls.md) makes the eyes gaze down.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/EyesLookDownA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/EyesLookDownB.mp4)

</GridContainer>

## JawDrop



 If publishing to the Marketplace, your avatar asset must include this pose.



[JawDrop](../../reference/engine/classes/FaceControls.md) lowers the jaw downward, opening the mouth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/JawDropA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/JawDropB.mp4)

</GridContainer>

## Pucker



 If publishing to the Marketplace, your avatar asset must include this pose.



[Pucker](../../reference/engine/classes/FaceControls.md) makes a kiss-like shape with the mouth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/PuckerA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/PuckerB.mp4)

</GridContainer>

## LeftLipCornerPuller



 If publishing to the Marketplace, your avatar asset must include this pose.



[LeftLipCornerPuller](../../reference/engine/classes/FaceControls.md) raises the corners of the mouth upwards in a smile.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftLipCornerPullerA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftLipCornerPullerB.mp4)

</GridContainer>

## RightLipCornerPuller



 If publishing to the Marketplace, your avatar asset must include this pose.



[RightLipCornerPuller](../../reference/engine/classes/FaceControls.md) raises the corners of the mouth upwards in a smile.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightLipCornerPullerA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightLipCornerPullerB.mp4)

</GridContainer>

## ChinRaiser



 If publishing to the Marketplace, your avatar asset must include this pose.



[ChinRaiser](../../reference/engine/classes/FaceControls.md) raises the chin up; moves the lower lip upwards.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/ChinRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/ChinRaiserB.mp4)

</GridContainer>

When you use [ChinRaiser](../../reference/engine/classes/FaceControls.md) and the character's mouth is closed, the character's lower lip collides with their upper lip. When you need to keep the mouth closed while raising the chin, use [`ChinRaiserUpperLip`](#chinraiserupperlip) and [ChinRaiser](../../reference/engine/classes/FaceControls.md) together to raise both the lower and upper lip, and avoid a collision. Note that if you use this method, you must set both [ChinRaiser](../../reference/engine/classes/FaceControls.md) and [`ChinRaiserUpperLip`](#chinraiserupperlip) to the same value so the lips move the same distance upwards.

## ChinRaiserUpperLip



 If publishing to the Marketplace, your avatar asset must include this pose.



[ChinRaiserUpperLip](../../reference/engine/classes/FaceControls.md) raises the upper lip up when ChinRaiser is engaged and it is touching the upper lip.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/ChinRaiserUpperLipA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/ChinRaiserUpperLipB.mp4)

</GridContainer>

## LeftCheekRaiser



 If publishing to the Marketplace, your avatar asset must include this pose.



[LeftCheekRaiser](../../reference/engine/classes/FaceControls.md) squints the character's left eye.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftCheekRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftCheekRaiserB.mp4)

</GridContainer>

## RightCheekRaiser



 If publishing to the Marketplace, your avatar asset must include this pose.



[RightCheekRaiser](../../reference/engine/classes/FaceControls.md) squints the character's right eye.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightCheekRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightCheekRaiserB.mp4)

</GridContainer>

## LeftInnerBrowRaiser



 If publishing to the Marketplace, your avatar asset must include this pose.



[LeftInnerBrowRaiser](../../reference/engine/classes/FaceControls.md) raises the interior half of the character's left brow upwards.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftInnerBrowRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftInnerBrowRaiserB.mp4)

</GridContainer>

## RightInnerBrowRaiser



 If publishing to the Marketplace, your avatar asset must include this pose.



[RightInnerBrowRaiser](../../reference/engine/classes/FaceControls.md) raises the interior half of the character's right brow upwards.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightInnerBrowRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightInnerBrowRaiserB.mp4)

</GridContainer>

## LeftLipCornerDown



 If publishing to the Marketplace, your avatar asset must include this pose.



[LeftLipCornerDown](../../reference/engine/classes/FaceControls.md) lowers the corners of the mouth downwards in a frown.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftLipCornerDownA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftLipCornerDownB.mp4)

</GridContainer>

## RightLipCornerDown



 If publishing to the Marketplace, your avatar asset must include this pose.



[RightLipCornerDown](../../reference/engine/classes/FaceControls.md) lowers the corners of the mouth downwards in a frown.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightLipCornerDownA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightLipCornerDownB.mp4)

</GridContainer>

## LeftLowerLipDepressor



 If publishing to the Marketplace, your avatar asset must include this pose.



[LeftLowerLipDepressor](../../reference/engine/classes/FaceControls.md) lowers the lower lip downwards away from the upper lip, revealing the lower teeth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftLowerLipDepressorA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftLowerLipDepressorB.mp4)

</GridContainer>

## RightLowerLipDepressor



 If publishing to the Marketplace, your avatar asset must include this pose.



[RightLowerLipDepressor](../../reference/engine/classes/FaceControls.md) lowers the lower lip down away from the upper lip revealing the lower teeth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightLowerLipDepressorA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightLowerLipDepressorB.mp4)

</GridContainer>

## EyesLookLeft

[EyesLookLeft](../../reference/engine/classes/FaceControls.md) makes the eyes gaze left.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/EyesLookLeftA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/EyesLookLeftB.mp4)

</GridContainer>

## EyesLookRight

[EyesLookRight](../../reference/engine/classes/FaceControls.md) makes the eyes gaze right.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/EyesLookRightA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/EyesLookRightB.mp4)

</GridContainer>

## EyesLookUp

[EyesLookUp](../../reference/engine/classes/FaceControls.md) makes the eyes gaze up.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/EyesLookUpA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/EyesLookUpB.mp4)

</GridContainer>

## LeftLipStretcher

[LeftLipStretcher](../../reference/engine/classes/FaceControls.md) stretches the corners of the mouth apart.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftLipStretcherA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftLipStretcherB.mp4)

</GridContainer>

## LeftUpperLipRaiser

[LeftUpperLipRaiser](../../reference/engine/classes/FaceControls.md) raises the character's left upper lip away from the lower lip revealing the upper teeth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftUpperLipRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftUpperLipRaiserB.mp4)

</GridContainer>

## LipsTogether

[LipsTogether](../../reference/engine/classes/FaceControls.md) brings the character's lips together. However, if the character's mouth is closed, their lips are already together and they collide.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LipsTogetherA-1.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LipsTogetherB-1.mp4)

</GridContainer>

This pose's main use case is in connection with the [`JawDrop`](#jawdrop) property. If you set [`JawDrop`](#jawdrop) and [LipsTogether](../../reference/engine/classes/FaceControls.md) to 100% of their default values, the character's lips stay together as the jaw drops.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LipsTogetherA-2.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LipsTogetherB-2.mp4)

</GridContainer>

In addition, if you set [`JawDrop`](#jawdrop) to 100% of its default value, and ease [LipsTogether](../../reference/engine/classes/FaceControls.md) in and out of 100% of its default value, the character's lips open and close.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LipsTogetherA-3.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LipsTogetherB-3.mp4)

</GridContainer>

## RightLipStretcher

[RightLipStretcher](../../reference/engine/classes/FaceControls.md) stretches the corners of the mouth apart.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightLipStretcherA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightLipStretcherB.mp4)

</GridContainer>

## RightUpperLipRaiser

[RightUpperLipRaiser](../../reference/engine/classes/FaceControls.md) raises the right upper lip away from the lower lip, revealing the upper teeth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightUpperLipRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightUpperLipRaiserB.mp4)

</GridContainer>

## FlatPucker

[FlatPucker](../../reference/engine/classes/FaceControls.md) brings the corners of the mouth inward and presses the lips back against the teeth. This pose is also known as lip tightener.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/FlatPuckerA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/FlatPuckerB.mp4)

</GridContainer>

## Funneler

[Funneler](../../reference/engine/classes/FaceControls.md) makes an 'O' shape with the mouth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/FunnelerA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/FunnelerB.mp4)

</GridContainer>

## LowerLipSuck

[LowerLipSuck](../../reference/engine/classes/FaceControls.md) rolls the lower lip up over the teeth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LowerLipSuckA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LowerLipSuckB.mp4)

</GridContainer>

## LipPresser

[LipPresser](../../reference/engine/classes/FaceControls.md) presses the lips together.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LipPresserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LipPresserB.mp4)

</GridContainer>

## MouthLeft

[MouthLeft](../../reference/engine/classes/FaceControls.md) moves the mouth to the character's left. This property doesn't move the character's jaw, teeth, or tongue, only their mouth. If you want to move those additional facial features, use [`JawLeft`](#jawleft) instead.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/MouthLeftA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/MouthLeftB.mp4)

</GridContainer>

## MouthRight

[MouthRight](../../reference/engine/classes/FaceControls.md) moves the mouth to the character's right. This property doesn't move the character's jaw, teeth, or tongue to the right, only their mouth. If you want to move those additional facial features, use [`JawRight`](#jawright) instead.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/MouthRightA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/MouthRightB.mp4)

</GridContainer>

## UpperLipSuck

[UpperLipSuck](../../reference/engine/classes/FaceControls.md) rolls the upper lip around the teeth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/UpperLipSuckA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/UpperLipSuckB.mp4)

</GridContainer>

## LeftCheekPuff

[LeftCheekPuff](../../reference/engine/classes/FaceControls.md) puffs up the character's left cheek.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftCheekPuffA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftCheekPuffB.mp4)

</GridContainer>

## LeftDimpler

[LeftDimpler](../../reference/engine/classes/FaceControls.md) moves the corners of the left side of the mouth back toward the teeth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftDimplerA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftDimplerB.mp4)

</GridContainer>

## RightCheekPuff

[RightCheekPuff](../../reference/engine/classes/FaceControls.md) puffs up the character's right cheek.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightCheekPuffA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightCheekPuffB.mp4)

</GridContainer>

## RightDimpler

[RightDimpler](../../reference/engine/classes/FaceControls.md) moves the corners of the right side of the mouth back toward the teeth.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightDimplerA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightDimplerB.mp4)

</GridContainer>

## JawLeft

[JawLeft](../../reference/engine/classes/FaceControls.md) moves the character's jaw, teeth, tongue, and lower lip to their left. If you just want to move the character's mouth to their left, use [`MouthLeft`](#mouthleft) instead.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/JawLeftA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/JawLeftB.mp4)

</GridContainer>

## JawRight

[JawRight](../../reference/engine/classes/FaceControls.md) moves the character's jaw, teeth, tongue, and lower lip to their right. If you just want to move the character's mouth to their right, use [`MouthRight`](#mouthright) instead.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/JawRightA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/JawRightB.mp4)

</GridContainer>

## Corrugator

[Corrugator](../../reference/engine/classes/FaceControls.md) brings the left and right brows inward together.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/CorrugatorA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/CorrugatorB.mp4)

</GridContainer>

## LeftBrowLowerer

[LeftBrowLowerer](../../reference/engine/classes/FaceControls.md) lowers the character's left brow down.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftBrowLowererA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftBrowLowererB.mp4)

</GridContainer>

## LeftOuterBrowRaiser

[LeftOuterBrowRaiser](../../reference/engine/classes/FaceControls.md) raises the outer part of the character's left brow upwards.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftOuterBrowRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftOuterBrowRaiserB.mp4)

</GridContainer>

## LeftNoseWrinkler

[LeftNoseWrinkler](../../reference/engine/classes/FaceControls.md) raises the character's left nostril, pulls the brow down slightly, and wrinkles the left side of the nose.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftNoseWrinklerA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftNoseWrinklerB.mp4)

</GridContainer>

## RightBrowLowerer

[RightBrowLowerer](../../reference/engine/classes/FaceControls.md) lowers the character's right brow down.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightBrowLowererA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightBrowLowererB.mp4)

</GridContainer>

## RightOuterBrowRaiser

[RightOuterBrowRaiser](../../reference/engine/classes/FaceControls.md) raises the outer part of the character's right brow upwards.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightOuterBrowRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightOuterBrowRaiserB.mp4)

</GridContainer>

## RightNoseWrinkler

[RightNoseWrinkler](../../reference/engine/classes/FaceControls.md) raises the character's right nostril, pulls the brow down slightly, and wrinkles the right side of the nose.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightNoseWrinklerA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightNoseWrinklerB.mp4)

</GridContainer>

## LeftEyeUpperLidRaiser

[LeftEyeUpperLidRaiser](../../reference/engine/classes/FaceControls.md) raises the character's left eyelid upwards to reveal more of the eye white above the iris.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftEyeUpperLidRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/LeftEyeUpperLidRaiserB.mp4)

</GridContainer>

## RightEyeUpperLidRaiser

[RightEyeUpperLidRaiser](../../reference/engine/classes/FaceControls.md) raises the character's right eyelid upwards to reveal more of the eye white above the iris.

<GridContainer numColumns="2">
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightEyeUpperLidRaiserA.mp4)

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/RightEyeUpperLidRaiserB.mp4)

</GridContainer>

## TongueDown

[TongueDown](../../reference/engine/classes/FaceControls.md) bends the tongue down. This pose is only visible if you combine it with [`TongueOut`](#tongueout), otherwise the tongue only bends down within the character's mouth.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/TongueDown.mp4)


## TongueOut

[TongueOut](../../reference/engine/classes/FaceControls.md) sticks the tip of the tongue out of the mouth.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/TongueOut.mp4)


## TongueUp

[TongueUp](../../reference/engine/classes/FaceControls.md) bends the tongue up. This pose is only visible if you combine it with [`TongueOut`](#tongueout), otherwise the tongue only bends up within the character's mouth.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/facs-pose-reference/TongueUp.mp4)

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
