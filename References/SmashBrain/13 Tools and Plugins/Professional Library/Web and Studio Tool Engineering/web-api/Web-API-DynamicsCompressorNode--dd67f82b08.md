---
title: MDN — DynamicsCompressorNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87ab0bd5a14b2eb3a8b821b3d4ad4fa322fcbdf0c96f4cd860398a3f68e21616
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 345
---

# MDN — DynamicsCompressorNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [BaseAudioContext: createDynamicsCompressor() method](Web-API-BaseAudioContext-createDynamicsCompressor--88aa32a031.md) · [DynamicsCompressorNode: DynamicsCompressorNode() constructor](Web-API-DynamicsCompressorNode-DynamicsCompressorNode--41ba25d0b0.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dynamicscompressornode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dynamicscompressornode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DynamicsCompressorNode`

## Reference text

The `DynamicsCompressorNode` interface provides a compression effect, which lowers the volume of the loudest parts of a signal.
Compression can help prevent clipping and distortion when multiple sounds are combined, and it is also used in music production and game audio for dynamic control, tone shaping, and creative effects.
`DynamicsCompressorNode` is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that has exactly one input and one output.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode)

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

- [DynamicsCompressorNode()](Web-API-DynamicsCompressorNode-DynamicsCompressorNode--41ba25d0b0.md)
  - : Creates a new instance of a `DynamicsCompressorNode` object.

## Instance properties

_Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [DynamicsCompressorNode.threshold](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/threshold) *[read-only]*
  - : A [k-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing the decibel value above which the compression will start taking effect.
- [DynamicsCompressorNode.knee](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/knee) *[read-only]*
  - : A [k-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) containing a decibel value representing the range above the threshold where the curve smoothly transitions to the compressed portion.
- [DynamicsCompressorNode.ratio](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/ratio) *[read-only]*
  - : A [k-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing the amount of change, in dB, needed in the input for a 1 dB change in the output.
- [DynamicsCompressorNode.reduction](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/reduction) *[read-only]*
  - : A `float` representing the amount of gain reduction currently applied by the compressor to the signal.
- [DynamicsCompressorNode.attack](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/attack) *[read-only]*
  - : A [k-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing the amount of time, in seconds, required to reduce the gain by 10 dB.
- [DynamicsCompressorNode.release](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode/release) *[read-only]*
  - : A [k-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing the amount of time, in seconds, required to increase the gain by 10 dB.

## Instance methods

_No specific methods; inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Example

See [`BaseAudioContext.createDynamicsCompressor()`](Web-API-BaseAudioContext-createDynamicsCompressor--88aa32a031.md) example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
