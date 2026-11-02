---
title: MDN — PannerNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PannerNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18eebdeaac69b14d92f8f9ebc2022f5760866aa86810a12b7cb8fdf41967eaba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 746
---

# MDN — PannerNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioListener](Web-API-AudioListener--48ca8d9eb3.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParam: value property](Web-API-AudioParam-value--b7e665ae42.md) · [BaseAudioContext: createPanner() method](Web-API-BaseAudioContext-createPanner--0ff0f832e1.md) · [PannerNode: PannerNode() constructor](Web-API-PannerNode-PannerNode--e8a1762f96.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PannerNode`

## Reference text

The `PannerNode` interface defines an audio-processing object that represents the location, direction, and behavior of an audio source signal in a simulated physical space. This [AudioNode](Web-API-AudioNode--a6e726fdda.md) uses right-hand Cartesian coordinates to describe the source's _position_ as a vector and its _orientation_ as a 3D directional cone.

A `PannerNode` always has exactly one input and one output: the input can be _mono_ or _stereo_ but the output is always _stereo_ (2 channels); you can't have panning effects without at least two audio channels!

[Source image: The PannerNode defines a spatial position and direction for a given signal.](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/webaudiopannernode.png)

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count mode</th>
      <td><code>"clamped-max"</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td><code>2</code></td>
    </tr>
    <tr>
      <th scope="row">Channel interpretation</th>
      <td><code>"speakers"</code></td>
    </tr>
  </tbody>
</table>

## Constructor

- [PannerNode()](Web-API-PannerNode-PannerNode--e8a1762f96.md)
  - : Creates a new `PannerNode` object instance.

## Instance properties

_Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

> [!NOTE]
> The orientation and position value are set and retrieved using different syntaxes, since they're stored as [AudioParam](Web-API-AudioParam--969f837bc1.md) values. Retrieval is done by accessing, for example, `PannerNode.positionX`. While setting the same property is done with `PannerNode.positionX.value`.

- [PannerNode.coneInnerAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneInnerAngle)
  - : A double value describing the angle, in degrees, of a cone inside of which there will be no volume reduction.
- [PannerNode.coneOuterAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneOuterAngle)
  - : A double value describing the angle, in degrees, of a cone outside of which the volume will be reduced by a constant value, defined by the `coneOuterGain` property.
- [PannerNode.coneOuterGain](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneOuterGain)
  - : A double value describing the amount of volume reduction outside the cone defined by the `coneOuterAngle` attribute. Its default value is `0`, meaning that no sound can be heard.
- [PannerNode.distanceModel](Web-API-PannerNode-distanceModel--07d8014475.md)
  - : An enumerated value determining which algorithm to use to reduce the volume of the audio source as it moves away from the listener. Possible values are `"linear"`, `"inverse"` and `"exponential"`. The default value is `"inverse"`.
- [PannerNode.maxDistance](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/maxDistance)
  - : A double value representing the maximum distance between the audio source and the listener, after which the volume is not reduced any further.
- [PannerNode.orientationX](Web-API-PannerNode-orientationX--90917b5f72.md) *[read-only]*
  - : Represents the horizontal position of the audio source's vector in a right-hand Cartesian coordinate system. While this [AudioParam](Web-API-AudioParam--969f837bc1.md) cannot be directly changed, its value can be altered using its [value](Web-API-AudioParam-value--b7e665ae42.md) property. The default is value is 1.
- [PannerNode.orientationY](Web-API-PannerNode-orientationY--ade85b04cd.md) *[read-only]*
  - : Represents the vertical position of the audio source's vector in a right-hand Cartesian coordinate system. The default is 0. While this [AudioParam](Web-API-AudioParam--969f837bc1.md) cannot be directly changed, its value can be altered using its [value](Web-API-AudioParam-value--b7e665ae42.md) property. The default is value is 0.
- [PannerNode.orientationZ](Web-API-PannerNode-orientationZ--bd2b36fc98.md) *[read-only]*
  - : Represents the longitudinal (back and forth) position of the audio source's vector in a right-hand Cartesian coordinate system. The default is 0. While this [AudioParam](Web-API-AudioParam--969f837bc1.md) cannot be directly changed, its value can be altered using its [value](Web-API-AudioParam-value--b7e665ae42.md) property. The default is value is 0.
- [PannerNode.panningModel](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/panningModel)
  - : An enumerated value determining which spatialization algorithm to use to position the audio in 3D space.
- [PannerNode.positionX](Web-API-PannerNode-positionX--17c078e7ad.md) *[read-only]*
  - : Represents the horizontal position of the audio in a right-hand Cartesian coordinate system. The default is 0. While this [AudioParam](Web-API-AudioParam--969f837bc1.md) cannot be directly changed, its value can be altered using its [value](Web-API-AudioParam-value--b7e665ae42.md) property. The default is value is 0.
- [PannerNode.positionY](Web-API-PannerNode-positionY--cdce9253e2.md) *[read-only]*
  - : Represents the vertical position of the audio in a right-hand Cartesian coordinate system. The default is 0. While this [AudioParam](Web-API-AudioParam--969f837bc1.md) cannot be directly changed, its value can be altered using its [value](Web-API-AudioParam-value--b7e665ae42.md) property. The default is value is 0.
- [PannerNode.positionZ](Web-API-PannerNode-positionZ--687ccdc6dd.md) *[read-only]*
  - : Represents the longitudinal (back and forth) position of the audio in a right-hand Cartesian coordinate system. The default is 0. While this [AudioParam](Web-API-AudioParam--969f837bc1.md) cannot be directly changed, its value can be altered using its [value](Web-API-AudioParam-value--b7e665ae42.md) property. The default is value is 0.
- [PannerNode.refDistance](Web-API-PannerNode-refDistance--2c5eea4b03.md)
  - : A double value representing the reference distance for reducing volume as the audio source moves further from the listener. For distances greater than this the volume will be reduced based on `rolloffFactor` and `distanceModel`.
- [PannerNode.rolloffFactor](Web-API-PannerNode-rolloffFactor--b1d50f62a2.md)
  - : A double value describing how quickly the volume is reduced as the source moves away from the listener. This value is used by all distance models.

## Instance methods

_Inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [PannerNode.setPosition()](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/setPosition) *[deprecated]*
  - : Defines the position of the audio source relative to the listener (represented by an [AudioListener](Web-API-AudioListener--48ca8d9eb3.md) object stored in the [BaseAudioContext.listener](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/listener) attribute.)
- [PannerNode.setOrientation()](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/setOrientation) *[deprecated]*
  - : Defines the direction the audio source is playing in.

## Examples

See [`BaseAudioContext.createPanner()`](Web-API-BaseAudioContext-createPanner--0ff0f832e1.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
