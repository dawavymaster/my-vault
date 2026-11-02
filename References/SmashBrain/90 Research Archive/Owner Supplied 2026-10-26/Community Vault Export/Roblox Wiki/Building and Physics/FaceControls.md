> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# FaceControls

> [!success] Checked 2026-10-22
> [FaceControls](https://create.roblox.com/docs/reference/engine/classes/FaceControls). It drives a head only as a child of that head `MeshPart`. The description says the pose properties can only be set between 0 and 1. `JawLeft` says every pose is clamped to that range and defaults to 0.

A `FaceControls` instance changes facial expressions when it is a child of an animatable head. That head is a skinned `MeshPart` with an internal rig, this object, and a cage `WrapTarget` for tight facial accessories. The facs-to-joint mapping and the `Bone` instances are not exposed. Scripts reach the face only through `FaceControls`. Editing a pose deforms the mesh, and the same properties can be keyed in the Animation Editor. Without this child, the head `MeshPart` behaves like a regular `MeshPart`.

The description says the properties can only be set between 0 and 1. `JawLeft` says that, like every `FaceControls` property, the value is clamped between 0 and 1 and defaults to 0, which means no displacement. Those are the only two range sentences. The page does not say what a write outside that range does beyond them.

All 50 pose properties are floats, `ReadWrite`, with read and write security `None`, and thread safety `ReadSafe`. None of them load or save.

A head published to the Marketplace must include this minimum subset. The same names are marked as a required pose on their property lines: `EyesLookDown`, `EyesLookLeft`, `EyesLookRight`, `EyesLookUp`, `JawDrop`, `LeftEyeClosed`, `LeftLipCornerPuller`, `LeftLipStretcher`, `LeftLowerLipDepressor`, `LeftUpperLipRaiser`, `LipsTogether`, `Pucker`, `RightEyeClosed`, `RightLipCornerPuller`, `RightLipStretcher`, `RightLowerLipDepressor`, and `RightUpperLipRaiser`.

The dumps group the rest, and the optional poses in those groups, like this.

- Brows, none required: `Corrugator`, `LeftBrowLowerer`, `LeftInnerBrowRaiser`, `LeftNoseWrinkler`, `LeftOuterBrowRaiser`, `RightBrowLowerer`, `RightInnerBrowRaiser`, `RightNoseWrinkler`, `RightOuterBrowRaiser`.
- Eyes, besides the required look and blink poses: `LeftCheekRaiser`, `LeftEyeUpperLidRaiser`, `RightCheekRaiser`, `RightEyeUpperLidRaiser`.
- Jaw, besides `JawDrop`: `JawLeft` and `JawRight`. `JawLeft` moves the mouth and jaw to the character's left. `JawRight` moves them to the character's right.
- Mouth, besides the required poses: `ChinRaiser`, `ChinRaiserUpperLip`, `FlatPucker`, `Funneler`, `LeftCheekPuff`, `LeftDimpler`, `LeftLipCornerDown`, `LipPresser`, `LowerLipSuck`, `MouthLeft`, `MouthRight`, `RightCheekPuff`, `RightDimpler`, `RightLipCornerDown`, `UpperLipSuck`.
- Tongue, none required: `TongueDown`, `TongueOut`, `TongueUp`.

## Links
MeshPart · [[WrapLayer]] · [[Layered Clothing]] · [[Attachment and Bone]] · [[Humanoid Basics]] · [[Building and Physics]]
