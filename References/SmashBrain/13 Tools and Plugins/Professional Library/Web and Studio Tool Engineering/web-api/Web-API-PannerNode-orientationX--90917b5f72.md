---
title: 'MDN — PannerNode: orientationX property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/orientationX
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e83024fd1349c07855b0ca14b4025831dcfb3e88d83ab3e62f1f77ee1e7452f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 393
---

# MDN — PannerNode: orientationX property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParam: value property](Web-API-AudioParam-value--b7e665ae42.md) · [PannerNode](Web-API-PannerNode--d900ac92c3.md) · [PannerNode: orientationY property](Web-API-PannerNode-orientationY--ade85b04cd.md) · [PannerNode: orientationZ property](Web-API-PannerNode-orientationZ--bd2b36fc98.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/orientationX) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/orientationx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/orientationx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PannerNode.orientationX`

## Reference text

The **`orientationX`** property of the [PannerNode](Web-API-PannerNode--d900ac92c3.md) interface indicates the X (horizontal) component of the
direction in which the audio source is facing, in a 3D Cartesian coordinate space.

The complete vector is defined by the position of the audio source, given as
([positionX](Web-API-PannerNode-positionX--17c078e7ad.md), [positionY](Web-API-PannerNode-positionY--cdce9253e2.md),
[positionZ](Web-API-PannerNode-positionZ--687ccdc6dd.md)), and the orientation
of the audio source (that is, the direction in which it's facing), given as
(`orientationX`,
[orientationY](Web-API-PannerNode-orientationY--ade85b04cd.md),
[orientationZ](Web-API-PannerNode-orientationZ--bd2b36fc98.md)).

Depending on the directionality of the sound (as specified using the attributes
[coneInnerAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneInnerAngle),
[coneOuterAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneOuterAngle), and
[coneOuterGain](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneOuterGain)), the orientation of the
sound may alter the perceived volume of the sound as it's being played. If the sound
is pointing toward the listener, it will be louder than if the sound is pointed away
from the listener.

The [AudioParam](Web-API-AudioParam--969f837bc1.md) contained by this property is read only; however, you
can still change the value of the parameter by assigning a new value to its
[AudioParam.value](Web-API-AudioParam-value--b7e665ae42.md) property.

## Value

An [AudioParam](Web-API-AudioParam--969f837bc1.md) whose `value` is the X component of the
direction in which the audio source is facing, in 3D Cartesian coordinate space.

## Example

In this example, we'll demonstrate how changing the orientation parameters of a
[PannerNode](Web-API-PannerNode--d900ac92c3.md) in combination with [coneInnerAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneInnerAngle) and
[coneOuterAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneOuterAngle) affects volume. To help us visualize how the orientation vector
affects, we can use the [Right-hand rule](https://en.wikipedia.org/wiki/Right-hand_rule):

[Source image: This chart visualizes how the PannerNode orientation vectors affect the direction of the sound cone.](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/orientationX/pannernode-orientation.png)

First, let's start by writing a utility function to figure out our _orientation vector._
The X and Z components are always at a 90° to each other, so we can
use the sine and cosine functions, which are offset by the same amount in radians.
However, normally this would mean the [PannerNode](Web-API-PannerNode--d900ac92c3.md) points to
the **left** of the listener at 0° rotation – since `x = cos(0) = 1` and `z = sin(0) = 0`.
It's more useful to offset the angle by -90°, which means the [PannerNode](Web-API-PannerNode--d900ac92c3.md) will point **directly at the listener** at 0° rotation.

```js
// this utility converts amount of rotation around the Y axis
// (i.e. rotation in the 'horizontal plane') to an orientation vector
const yRotationToVector = (degrees) => {
  // convert degrees to radians and offset the angle so 0 points towards the listener
  const radians = (degrees - 90) * (Math.PI / 180);
  // using cosine and sine here ensures the output values are always normalized
  // i.e. they range between -1 and 1
  const x = Math.cos(radians);
  const z = Math.sin(radians);

  // we hard-code the Y component to 0, as Y is the axis of rotation
  return [x, 0, z];
};
```

Now we can create our [AudioContext](Web-API-AudioContext--93abcf6983.md), an oscillator and a
[PannerNode](Web-API-PannerNode--d900ac92c3.md):

```js
const context = new AudioContext();

const osc = new OscillatorNode(context);
osc.type = "sawtooth";

const panner = new PannerNode(context);
panner.panningModel = "HRTF";
```

Next, we set up the _cone_ of our spatialized sound, determining the area in
which it can be heard:

```js
// this value determines the size of the area in which the sound volume is constant
// if coneInnerAngle === 30, it means that when the sound is rotated
// by at most 15 (30/2) degrees either direction, the volume won't change
panner.coneInnerAngle = 30;
// this value determines the size of the area in which the sound volume decreases gradually
// if coneOuterAngle === 45 and coneInnerAngle === 30, it means that when the sound is rotated
// by between 15 (30/2) and 22.5 (45/2) degrees either direction,
// the volume will decrease gradually
panner.coneOuterAngle = 45;
// this value determines the volume of the sound outside of both inner and outer cone
// setting it to 0 means there is no sound, so we can clearly hear when we leave the cone
// 0 is also the default
panner.coneOuterGain = 0;
// increase the Z position to ensure the cone has an effect
// (otherwise the sound is located at the same position as the listener)
panner.positionZ.setValueAtTime(1, context.currentTime);
```

Having set up the [PannerNode](Web-API-PannerNode--d900ac92c3.md), we can now schedule some updates to its
Y-axis rotation:

```js
// calculate the vector for no rotation
// this means the sound will play at full volume
const [x1, y1, z1] = yRotationToVector(0);
// schedule the no-rotation vector immediately
panner.orientationX.setValueAtTime(x1, context.currentTime);
panner.orientationY.setValueAtTime(y1, context.currentTime);
panner.orientationZ.setValueAtTime(z1, context.currentTime);

// calculate the vector for -22.4 degrees
// since our coneOuterAngle is 45, this will just about make the sound audible
// if we set it to +/-22.5, the sound volume will be 0, as the threshold is exclusive
const [x2, y2, z2] = yRotationToVector(-22.4);
panner.orientationX.setValueAtTime(x2, context.currentTime + 2);
panner.orientationY.setValueAtTime(y2, context.currentTime + 2);
panner.orientationZ.setValueAtTime(z2, context.currentTime + 2);
```

Finally, let's connect all our nodes and start the oscillator!

```js
osc.connect(panner).connect(context.destination);

osc.start(0);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/orientationX)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/orientationX)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Web Audio spatialization basics](Web-API-Web_Audio_API-Web_audio_spatialization_basics--cd4fc8c4e1.md)
- [PannerNode](Web-API-PannerNode--d900ac92c3.md)
