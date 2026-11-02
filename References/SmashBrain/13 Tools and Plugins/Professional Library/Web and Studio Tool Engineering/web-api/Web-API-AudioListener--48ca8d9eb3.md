---
title: MDN — AudioListener
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioListener
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 88b2222ad131890b8e6a7d8e57ad22a3c9cbcd6660f660ab92951e002e86f9d0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 529
---

# MDN — AudioListener

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [BaseAudioContext: createPanner() method](Web-API-BaseAudioContext-createPanner--0ff0f832e1.md) · [PannerNode](Web-API-PannerNode--d900ac92c3.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) · [Web audio spatialization basics](Web-API-Web_Audio_API-Web_audio_spatialization_basics--cd4fc8c4e1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiolistener/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiolistener/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioListener`

## Reference text

The `AudioListener` interface represents the position and orientation of the unique person listening to the audio scene, and is used in [audio spatialization](Web-API-Web_Audio_API-Web_audio_spatialization_basics--cd4fc8c4e1.md). All [PannerNode](Web-API-PannerNode--d900ac92c3.md)s spatialize in relation to the `AudioListener` stored in the [BaseAudioContext.listener](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/listener) attribute.

It is important to note that there is only one listener per context and that it isn't an [AudioNode](Web-API-AudioNode--a6e726fdda.md).

[Source image: We see the position, up and front vectors of an AudioListener, with the up and front vectors at 90° from the other.](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/webaudiolistenerreduced.png)

## Instance properties

> [!NOTE]
> The position, forward, and up value are set and retrieved using different syntaxes. Retrieval is done by accessing, for example, `AudioListener.positionX`, while setting the same property is done with `AudioListener.positionX.value`.

- [AudioListener.positionX](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/positionX) *[read-only]*
  - : Represents the horizontal position of the listener in a right-hand cartesian coordinate system. The default is 0.
- [AudioListener.positionY](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/positionY) *[read-only]*
  - : Represents the vertical position of the listener in a right-hand cartesian coordinate system. The default is 0.
- [AudioListener.positionZ](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/positionZ) *[read-only]*
  - : Represents the longitudinal (back and forth) position of the listener in a right-hand cartesian coordinate system. The default is 0.
- [AudioListener.forwardX](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/forwardX) *[read-only]*
  - : Represents the horizontal position of the listener's forward direction in the same cartesian coordinate system as the position (`positionX`, `positionY`, and `positionZ`) values. The forward and up values are linearly independent of each other. The default is 0.
- [AudioListener.forwardY](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/forwardY) *[read-only]*
  - : Represents the vertical position of the listener's forward direction in the same cartesian coordinate system as the position (`positionX`, `positionY`, and `positionZ`) values. The forward and up values are linearly independent of each other. The default is 0.
- [AudioListener.forwardZ](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/forwardZ) *[read-only]*
  - : Represents the longitudinal (back and forth) position of the listener's forward direction in the same cartesian coordinate system as the position (`positionX`, `positionY`, and `positionZ`) values. The forward and up values are linearly independent of each other. The default is -1.
- [AudioListener.upX](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/upX) *[read-only]*
  - : Represents the horizontal position of the top of the listener's head in the same cartesian coordinate system as the position (`positionX`, `positionY`, and `positionZ`) values. The forward and up values are linearly independent of each other. The default is 0.
- [AudioListener.upY](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/upY) *[read-only]*
  - : Represents the vertical position of the top of the listener's head in the same cartesian coordinate system as the position (`positionX`, `positionY`, and `positionZ`) values. The forward and up values are linearly independent of each other. The default is 1.
- [AudioListener.upZ](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/upZ) *[read-only]*
  - : Represents the longitudinal (back and forth) position of the top of the listener's head in the same cartesian coordinate system as the position (`positionX`, `positionY`, and `positionZ`) values. The forward and up values are linearly independent of each other. The default is 0.

## Instance methods

- [AudioListener.setOrientation()](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/setOrientation) *[deprecated]*
  - : Sets the orientation of the listener.
- [AudioListener.setPosition()](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener/setPosition) *[deprecated]*
  - : Sets the position of the listener.

> [!NOTE]
> Although these methods are deprecated they are currently the only way to set the orientation and position in Firefox (see [Firefox bug 1283029](https://bugzil.la/1283029)).

## Deprecated features

The `setOrientation()` and `setPosition()` methods have been replaced by setting their property value equivalents. For example `setPosition(x, y, z)` can be achieved by setting `positionX.value`, `positionY.value`, and `positionZ.value` respectively.

## Example

See [`BaseAudioContext.createPanner()`](Web-API-BaseAudioContext-createPanner--0ff0f832e1.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioListener)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
