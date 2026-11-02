---
title: FaceControls — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/FaceControls.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FaceControls.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FaceControls

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FaceControls.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The [FaceControls](FaceControls.md) object defines a set of properties for controlling
the facial expressions of a Dynamic Head.


The [FaceControls](FaceControls.md) object defines a set of properties for controlling
the facial expressions of a character head capable of animation.

The FaceControls properties are based on the Facial Action Coding System
(FACS), a comprehensive system for describing all visually discernible facial
movement based on anatomy. [FaceControls](FaceControls.md) properties can only be set
between 0 and 1. Different combinations of the [FaceControls](FaceControls.md) property
values create different facial expressions. Recording multiple facial
expressions over time creates facial animation.

## What is an Animatable Head?

An animatable head is a [MeshPart](MeshPart.md) that implements a facial rig and is
capable of playing facial animations and triggering facial expressions. A
[FaceControls](FaceControls.md) object that is a child of a head [MeshPart](MeshPart.md) can
change the facial expressions of the head.

A head consists of the following three components:

- Skinned MeshPart instance for the head geometry with an internal rig that
  deforms this skinned MeshPart
- FaceControls instance that drives the internal rig when properties such as
  FaceControls.JawDrop are changed.
- Cage [WrapTarget](WrapTarget.md) instance for tight fitting facial accessories

In a third-party modeling tool, such as Blender or Maya, an artist can create
a joint-driven facial rig, pose the joints to match each of the individual
FACS controls, and save as an FBX. When a head `.FBX` is imported in Studio, a
facs-to-joint mapping is created. This mapping deforms the mesh geometry when
FaceControls properties are changed. The mapping and the facial rig (including
[Bone](Bone.md) instances) are not exposed to developers and can only be accessed
through the FaceControls instance. The [MeshPart](MeshPart.md) for a Dynamic Head
looks and behaves the same as a regular [MeshPart](MeshPart.md) except when a
FaceControls instance is a child of the MeshPart. Editing the properties of
the FaceControls deforms the MeshPart's geometry. These properties are
available to animate in the Animation Editor.

See [Facial animation](../../../avatar/dynamic-heads/index.md) for more
information on usage and creation of an animatable head.

## Animatable Heads in the Marketplace

If you are publishing your head to the Marketplace, your head asset must
include a minimum subset of face controls. Roblox's publishing validation
rejects assets without the following required poses:

- EyesLookDown
- EyesLookLeft
- EyesLookRight
- EyesLookUp
- JawDrop
- LeftEyeClosed
- LeftLipCornerPuller
- LeftLipStretcher
- LeftLowerLipDepressor
- LeftUpperLipRaiser
- LipsTogether
- Pucker
- RightEyeClosed
- RightLipCornerPuller
- RightLipStretcher
- RightLowerLipDepressor
- RightUpperLipRaiser

See
[FACS poses reference](../../../avatar/dynamic-heads/facs-poses-reference.md)
for more information on usage and creation of an animatable head.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Animation

## Properties

### FaceControls.ChinRaiser

Raises the chin up; moves the lower lip upwards.


Raises the chin up; moves the lower lip upwards


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.ChinRaiserUpperLip

Moves the upper lip when ChinRaiser is engaged and touching the upper lip.


Moves the upper lip when ChinRaiser is engaged and touching the upper lip


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.Corrugator

Brings the left and right brows inward together.


Brings the left and right brows inward together


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Brows

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.EyesLookDown

Moves gaze down. This is a required pose for avatars.


Moves gaze down. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.EyesLookLeft

Moves gaze left. This is a required pose for avatars.


Moves gaze left. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.EyesLookRight

Moves gaze right. This is a required pose for avatars.


Moves gaze right. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.EyesLookUp

Moves gaze up. This is a required pose for avatars.


Moves gaze up. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.FlatPucker

Also known as lip tightener; brings the corners of the mouth inward and
pressing the lips back against the teeth.


Also known as lip tightener; brings the corners of the mouth inward and
pressing the lips back against the teeth


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.Funneler

Makes a 'O' shape with the mouth.


Makes a 'O' shape with the mouth


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.JawDrop

Lowers the jaw downward opening the mouth. This is a required pose for
avatars.


Lowers the jaw downward opening the mouth. This is a required pose for
avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Jaw

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.JawLeft

Moves mouth and jaw to the left (character left).


Moves the mouth and jaw to the character's left. Like all
[FaceControls](FaceControls.md) properties, this value is clamped between 0 and 1 and
defaults to 0, meaning no displacement. [FaceControls.JawRight](FaceControls.md)
applies the opposite displacement, moving the mouth and jaw to the
character's right.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Jaw

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.JawRight

Moves mouth and jaw to the right (character right).


Moves mouth and jaw to the right (character right)


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Jaw

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftBrowLowerer

Lowers the left brow down.


Lowers the left brow down


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Brows

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftCheekPuff

Puffs up the left cheek.


Puffs up the left cheek


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftCheekRaiser

Squints the left eye.


Squints the left eye


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftDimpler

Moves the corners of the mouth back in Z.


Moves the corners of the mouth back in Z


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftEyeClosed

Closes the left eyelid. This is a required pose for avatars.


Closes the left eyelid. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftEyeUpperLidRaiser

Raises the left eyelid upwards to reveal more of the eye white above the
iris.


Raises the left eyelid upwards to reveal more of the eye white above the
iris


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftInnerBrowRaiser

Raises the interior half of the left brow upwards.


Raises the interior half of the left brow upwards


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Brows

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftLipCornerDown

Lowers the corners of the mouth downwards in a frown.


Lowers the corners of the mouth downwards in a frown


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftLipCornerPuller

Raises the corners of the mouth upwards in a smile. This is a required
pose for avatars.


Raises the corners of the mouth upwards in a smile. This is a required
pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftLipStretcher

Stretches the corners of the mouth apart. This is a required pose for
avatars.


Stretches the corners of the mouth apart. This is a required pose for
avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftLowerLipDepressor

Lowers the lower lip down away from the upper lip revealing the lower
teeth. This is a required pose for avatars.


Lowers the lower lip down away from the upper lip revealing the lower
teeth. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftNoseWrinkler

Raise the left nostril, pulls the brow down slightly, and wrinkles on the
side of the nose.


Raise the left nostril, pulls the brow down slightly, and wrinkles on the
side of the nose


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Brows

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftOuterBrowRaiser

Raises the outer part of the left brow upwards.


Raises the outer part of the left brow upwards


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Brows

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LeftUpperLipRaiser

Raises the left upper lip away from the lower lip revealing the upper
teeth. This is a required pose for avatars.


Raises the left upper lip away from the lower lip revealing the upper
teeth. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LipPresser

Presses the lips together.


Presses the lips together


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LipsTogether

Brings the lips together relative to JawDrop. This is a required pose for
avatars.


Brings the lips together relative to JawDrop. This is a required pose for
avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.LowerLipSuck

Rolls the lower lip up over the teeth.


Rolls the lower lip up over the teeth


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.MouthLeft

Moves the mouth left.


Moves the mouth left


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.MouthRight

Moves the mouth right.


Moves the mouth right


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.Pucker

Makes a kiss-like shape with the mouth. This is a required pose for
avatars.


Makes a kiss-like shape with the mouth. This is a required pose for
avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightBrowLowerer

Lowers the right brow down.


Lowers the right brow down


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Brows

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightCheekPuff

Puffs up the right cheek.


Puffs up the right cheek


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightCheekRaiser

Squints the right eye.


Squints the right eye


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightDimpler

Moves the corners of the mouth back in Z.


Moves the corners of the mouth back in Z


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightEyeClosed

Closes the right eyelid. This is a required pose for avatars.


Closes the right eyelid. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightEyeUpperLidRaiser

Raises the right eyelid upwards to reveal more of the eye white above the
iris.


Raises the right eyelid upwards to reveal more of the eye white above the
iris


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Eyes

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightInnerBrowRaiser

Raises the interior half of the right brow upwards.


Raises the interior half of the right brow upwards


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Brows

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightLipCornerDown

Lowers the corners of the mouth downwards in a frown.


Lowers the corners of the mouth downwards in a frown


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightLipCornerPuller

Raises the corners of the mouth upwards in a smile. This is a required
pose for avatars.


Raises the corners of the mouth upwards in a smile. This is a required
pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightLipStretcher

Stretches the corners of the mouth apart. This is a required pose for
avatars.


Stretches the corners of the mouth apart. This is a required pose for
avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightLowerLipDepressor

Lowers the lower lip down away from the upper lip revealing the lower
teeth. This is a required pose for avatars.


Lowers the lower lip down away from the upper lip revealing the lower
teeth. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightNoseWrinkler

Raises the right nostril, pulls the brow down slightly, and wrinkles on
the side of the nose.


Raises the right nostril, pulls the brow down slightly, and wrinkles on
the side of the nose


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Brows

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightOuterBrowRaiser

Raises the outer part of the right brow upwards.


Raises the outer part of the right brow upwards


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Brows

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.RightUpperLipRaiser

Raises the right upper lip away from the lower lip revealing the upper
teeth. This is a required pose for avatars.


Raises the right upper lip away from the lower lip revealing the upper
teeth. This is a required pose for avatars.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.TongueDown

Bends the tongue down.


Bends the tongue down


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tongue

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.TongueOut

Extends the tip of the tongue out of the mouth.


Extends the tip of the tongue out of the mouth


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tongue

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.TongueUp

Bends the tongue up.


Bends the tongue up


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tongue

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### FaceControls.UpperLipSuck

Rolls the upper lip around the teeth.


Rolls the upper lip around the teeth


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mouth

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#facecontrols) — 12 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
