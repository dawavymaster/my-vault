---
title: 'MDN — PannerNode: positionZ property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/positionZ
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b88d04770f4afb39e318e55421f6a67e81efe227cc3b22d7dc37ea1b73e215f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
---

# MDN — PannerNode: positionZ property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParam: value property](Web-API-AudioParam-value--b7e665ae42.md) · [PannerNode](Web-API-PannerNode--d900ac92c3.md) · [PannerNode: orientationX property](Web-API-PannerNode-orientationX--90917b5f72.md) · [PannerNode: orientationY property](Web-API-PannerNode-orientationY--ade85b04cd.md) · [PannerNode: orientationZ property](Web-API-PannerNode-orientationZ--bd2b36fc98.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/positionZ) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/positionz/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/positionz/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PannerNode.positionZ`

## Reference text

The **`positionZ`** property of the [PannerNode](Web-API-PannerNode--d900ac92c3.md) interface specifies the Z coordinate of the audio source's position in 3D Cartesian
coordinates, corresponding to the _depth_ axis (behind-in front of the
listener). The complete vector is defined by the position of the audio source, given
as ([positionX](Web-API-PannerNode-positionX--17c078e7ad.md),
[positionY](Web-API-PannerNode-positionY--cdce9253e2.md),
`positionZ`),
and the orientation of the audio source (that is, the direction in
which it's facing), given as ([orientationX](Web-API-PannerNode-orientationX--90917b5f72.md),
[orientationY](Web-API-PannerNode-orientationY--ade85b04cd.md),
[orientationZ](Web-API-PannerNode-orientationZ--bd2b36fc98.md)).

Depending on the directionality of the sound (as specified using the attributes
[coneInnerAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneInnerAngle),
[coneOuterAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneOuterAngle), and
[codeOuterGain](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneOuterGain)), the orientation of the
sound may alter the perceived volume of the sound as it's being played. If the sound
is pointing toward the listener, it will be louder than if the sound is pointed away
from the listener.

The [AudioParam](Web-API-AudioParam--969f837bc1.md) contained by this property is read only; however, you
can still change the value of the parameter by assigning a new value to its
[AudioParam.value](Web-API-AudioParam-value--b7e665ae42.md) property.

## Value

An [AudioParam](Web-API-AudioParam--969f837bc1.md) whose `value` is the Z coordinate of the audio
source's position, in 3D Cartesian coordinates.

## Examples

The following example starts an oscillator and moves it in front of the listener after
1 second, behind the listener after 2 seconds, and back to the listener's position after
3 seconds. Note that in this case, the change will mainly affect the timbre and
perceived volume of the sound.

```js
const context = new AudioContext();

const osc = new OscillatorNode(context);
const panner = new PannerNode(context);
panner.panningModel = "HRTF";

panner.positionZ.setValueAtTime(1, context.currentTime + 1);
panner.positionZ.setValueAtTime(-1, context.currentTime + 2);
panner.positionZ.setValueAtTime(0, context.currentTime + 3);

osc.connect(panner).connect(context.destination);

osc.start(0);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/positionZ)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/positionZ)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Web Audio spatialization basics](Web-API-Web_Audio_API-Web_audio_spatialization_basics--cd4fc8c4e1.md)
- [PannerNode](Web-API-PannerNode--d900ac92c3.md)
