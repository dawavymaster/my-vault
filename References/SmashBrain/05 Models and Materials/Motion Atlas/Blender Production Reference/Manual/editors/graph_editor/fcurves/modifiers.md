---
title: "F-Curve Modifiers"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/graph_editor/fcurves/modifiers.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/modifiers.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/modifiers.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modifiers; F-Curve Modifiers
**Source index terms:** F-Curve Modifiers
Reference anchor: `bpy.types.FCurveModifiers`. ^rst-982cb9c86803809b

Reference anchor: `bpy.types.FModifier`. ^rst-8699487fbee9d399

# F-Curve Modifiers

Section anchor. ^rst-7a7c6417e3f5eeb2

**UI reference**
:Panel:     **Sidebar region → Modifiers**
F-Curve modifiers are similar to object modifiers, in that they add non-destructive effects
that can be adjusted at any time and layered to create more complex effects.

Modifiers are evaluated from top to bottom.
You can change their order by dragging the dots in their top right corner.

Some modifiers require being first and cannot be used together.
These currently include the [Cycles](modifiers.md#^rst-36e3ebcebe64764b)
and [Smooth (Gaussian)](modifiers.md#^rst-6a2ab1199490f8e3) modifiers.

## Interface

Section anchor. ^rst-554511c7cad56583

Reference anchor: `bpy.types.FModifier.name`. ^rst-54d7be50f8145a6a

**Name**
By default, modifiers are named after their function, but this can be changed.

Reference anchor: `bpy.types.FModifier.mute`. ^rst-af2bda854b48c807

**Mute**
Click the checkbox in a modifier's header to disable it.

**Delete**
Click the cross in a modifier's header to delete it.

**Influence**
Lets you blend between the original curve and the modified one.

**Restrict Frame Range**
**Start/End**
The frame on which the modifier's effect starts/ends.
**Blend In/Out**
The number of frames, relative the start/end values above, it takes the modifier to fade in/out.

## Adding a Modifier

Section anchor. ^rst-f3a96701a8d0a65a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_sidebar_modifiers_panel.png).
Modifiers panel.

F-Curve Modifiers can be added in several ways.  Via the Channel Menu in the Graph Editor,
the channel region context menu (right click in the channel region),
plus they can be added and managed in the *Modifiers* tab of the Sidebar.

To add a modifier, first select an F-Curve (in the channel region or by selecting one of its keyframes),
then chose *Add F-Curve Modifer* from one of the menus or by clicking the *Add Modifier* dropdown in the Sidebar.
This will let you choose which type of the modifier to add to the selected F-Curves.

## Deleting F-Curve Modifiers

Section anchor. ^rst-572505332f736003

Just like adding an F-Curve Modifier, there are several ways you can remove them.
Single modifiers can be removed by clicking the *X* icon next to the modifier in the Sidebar.
Multiple modifiers can be removed at once with the *Delete F-Curve Modifiers* operator.

This can be found in the Channel Menu, or the Channel Region context menu (right click in the channel region).
After choosing this menu option, you can open the [redo panel](../../../interface/undo_redo.md#^rst-aef268894086f8e8)
to adjust the settings if needed.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_delete-f-mods-redo-panel.png).
Redo Panel

**Mode**
Method used to remove F-Curve Modifiers from the selected curves.

**:Remove All:**
This will delete all the F-Curve Modifiers from the selected curves (default option).

**:Remove Type:**
Only remove the specific type of modifier from the selected curves, leaving the others untouched.

**:Remove First:**
Remove the modifier that is at the top stack on each of the selected curves.

**Type**
Specify which type of modifier to remove (this option will only be visible when the Mode is set to 'Remove Type').

## Types of Modifiers

Section anchor. ^rst-4521f030bcacc2ec

**Source index terms:** F-Curve Modifiers; Generator Modifier
Reference anchor: `bpy.types.FModifierGenerator`. ^rst-561ce0ba162335d3

### Generator Modifier

Section anchor. ^rst-c622c20c1f1b97fb

Creates a polynomial function.
These are basic mathematical formulas that represent lines, parabolas,
and other more complex curves, depending on the values used.

**See also**
The [Wikipedia Page ](https://en.wikipedia.org/wiki/Polynomial)
for more information on polynomials.

**Mode**
Method used to represent the equation.

**:Expanded Polynomial:**
Equation in the form $y = A + Bx^1 + Cx^2 + ... + Dx^n$.
**:Factorized Polynomial:**
Equation in the form $y = (Ax + B)(Cx + D)$.

**Additive**
Add the polynomial to the curve rather than replacing it.

**Order**
The highest power of `x` for this polynomial.

**Constant**
The constants A, B, C... in the equation.

**Source index terms:** F-Curve Modifiers; Built-in Function Modifier
Reference anchor: `bpy.types.FModifierFunctionGenerator`. ^rst-16474a015d095fc2

### Built-in Function Modifier

Section anchor. ^rst-5fe67e710b2da7fd

These are additional formulas, each with the same options to control their shape.
Consult mathematics reference for more detailed information on each function:

**Type**
The built-in function to use:

  - [Sine ](https://en.wikipedia.org/wiki/Sine)
  - [Cosine ](https://en.wikipedia.org/wiki/Trigonometric_functions)
  - [Tangent ](https://en.wikipedia.org/wiki/Trigonometric_functions)
  - [Square Root ](https://en.wikipedia.org/wiki/Square_root)
  - [Natural Logarithm ](https://en.wikipedia.org/wiki/Natural_logarithm)
  - Normalized Sine: $sin(x)/x$

**Additive**
Add the function to the curve rather than replacing it.

**Amplitude**
Adjusts the Y scaling.
**Phase Multiplier**
Adjusts the X scaling.
**Phase Offset**
Adjusts the X offset.
**Value Offset**
Adjusts the Y offset.

**Source index terms:** F-Curve Modifiers; Envelope Modifier
Reference anchor: `bpy.types.FModifierEnvelope`. ^rst-a82e0b4dea7ad262

Reference anchor: `bpy.types.FModifierEnvelopeControlPoint`. ^rst-c49309ee073f32e8

### Envelope Modifier

Section anchor. ^rst-869884eba8616501

Lets you reshape the curve. First, you define an envelope, which consists of two horizontal
lines that more or less match the curve's lower and upper bounds. Then, you add control points,
where each point can push, squeeze, and stretch the envelope (and the curve along with it)
at a certain frame.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_modifiers_envelope.png).
The Envelope modifier.

**Reference**
The value which the envelope is centered around.
**Min/Max**
The offset from the reference value to the envelope's initial lower/upper bound.

**Add Control Point**
Adds a control point at the current frame.

**Point**
**Frame**
The frame of the control point.
**Min/Max**
The offset from the reference value to the envelope's adjusted lower/upper bound
at this frame.

**Source index terms:** F-Curve Modifiers; Cycles Modifier
Reference anchor: `bpy.types.FModifierCycles`. ^rst-36e3ebcebe64764b

### Cycles Modifier

Section anchor. ^rst-afd91f8f7f8d1bf5

Makes the curve repeat itself.

**Note**
The Cycles Modifier has to be the first modifier in the list.

This modifier needs to know exactly where the keyframes are located,
which is not possible when other modifiers are processed first.
This means this modifier is not compatible with the [Smooth (Gaussian) Modifier](modifiers.md#^rst-93a94aec3f16ed43).

**Before/After Mode**
**No Cycles**
Do not repeat the curve before/after the original.
**Repeat Motion**
Repeats the curve, keeping the values of each copy the same.
**Repeat with Offset**
Repeats the curve, offsetting each copy vertically so that its first keyframe matches the
previous last keyframe.
**Repeat Mirrored**
Repeats the curve, flipping every other copy horizontally.

**Count**
The number of copies to create. A value of 0 means infinite.

#### Trivially Cyclic Curves

Section anchor. ^rst-85fa4a508bb54d7c

When the *Cycle Mode* for both ends is set to either *Repeat Motion* or
*Repeat with Offset*, and no other options of the modifier are
changed from their defaults, it defines a simple infinite cycle.

This special case receives some additional support from other areas of Blender:

- Automatic Bézier handle placement is aware of the cycle and adjusts to achieve a smooth transition.
- The [Cycle-Aware Keying](../../../animation/animation_editors.md#^rst-f31b1f39d3d4f7df)
option can be enabled to take the cycle into account when inserting new keyframes.

**Source index terms:** F-Curve Modifiers; Noise Modifier
Reference anchor: `bpy.types.FModifierNoise`. ^rst-504ca630e21097c8

### Noise Modifier

Section anchor. ^rst-c4ceae9d65d4f532

Modifies the curve with a noise formula.
This is useful for adding subtle or extreme randomness to animated movements,
like camera shake.

**Blend Type**
- :Replace: Adds noise in the range [-0.5, 0.5].
- :Add: Adds noise in the range [0, 1].
- :Subtract: Subtracts noise in the range [0, 1].
- :Multiply: Multiplies by noise in the range [0, 1].

**Scale**
Changes the horizontal scale of the noise. Higher values make for less dense oscillation.
**Strength**
Changes the vertical scale of the noise.
**Offset**
Offsets the noise in time.
**Phase**
Adjusts the random seed of the noise.
**Depth**
Adjusts how detailed the noise function is.
**Lacunarity**
Gap between successive frequencies. Depth has to be greater than 0 for this to have an effect.
**Roughness**
The amount of high frequency detail. Depth has to be greater than 0 for this to have an effect.

**Source index terms:** F-Curve Modifiers; Limits Modifier
Reference anchor: `bpy.types.FModifierLimits`. ^rst-540fc13eb5599ef9

### Limits Modifier

Section anchor. ^rst-635322775e25d02c

Limits the curve to specific time and value ranges.

**Minimum, Maximum X**
Removes the original curve data to the left of the minimum frame and to the right of the maximum,
replacing it by [Constant extrapolation](../channels/editing.md#^rst-51b174f98c286940).
**Minimum, Maximum Y**
Clamps the curve values, never letting them go below the minimum or above the maximum.

**Source index terms:** F-Curve Modifiers; Stepped Interpolation Modifier
Reference anchor: `bpy.types.FModifierStepped`. ^rst-fd1d44ea5fee0f6f

### Stepped Interpolation Modifier

Section anchor. ^rst-39816f5453640145

Gives the curve a stepped appearance by sampling it every N frames and making it hold its value
after each sample. In a sense, this lowers the curve's frame rate by letting it change its value
less frequently, producing choppy movement as a result.

**Step Size**
The number of frames to hold each step.
**Offset**
The number of frames to offset the sample points.
**Start Frame**
The frame where to start applying the effect.
**End Frame**
The frame where to stop applying the effect.

### Smooth (Gaussian) Modifier

Section anchor. ^rst-93a94aec3f16ed43

Uses Gaussian smoothing to reduce detail and noise in the curve.
It performs the same smoothing as the [Smoothing Operator](editing.md#^rst-fa8821bc0bb752ff).

This uses linear interpolation for subframes which can introduce issues related to motion blur.

Note that this can be a resource-heavy modifier, and its effect on performance can become noticeable
when used on many F-Curves.

**Note**
The Smooth (Gaussian) modifier has to be the first modifier in the list.

This modifier needs to know exactly where the keyframes are located,
which is not possible when other modifiers are processed first.
This means this modifier is not compatible with the [Cycles Modifier](modifiers.md#^rst-afd91f8f7f8d1bf5).

**Sigma**
The shape of the Gaussian distribution in frames.
Lower values will increase sharpness, reducing the smoothing effect.
Larger values will result in more smoothing, but are limited by the Filter Width (see below).
**Filter Width**
The number of frames the filter "sees" around each keyframe.
Higher values allow more smoothing (larger Sigma can then smooth over more frames),
but this will decrease performance.

**Source index terms:** F-Curve Modifiers; Gaussian Smoothing
Reference anchor: `bpy.types.FModifierSmooth`. ^rst-6a2ab1199490f8e3

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/modifiers.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/graph_editor/fcurves/modifiers.html)
