---
title: MDN — WaveShaperNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WaveShaperNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d5fcb3e47749652b9dd91424eaee501f3de87c26c3ebc1da45cd985ac93c22a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — WaveShaperNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [WaveShaperNode: WaveShaperNode() constructor](Web-API-WaveShaperNode-WaveShaperNode--0d511dd27c.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WaveShaperNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/waveshapernode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/waveshapernode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WaveShaperNode`

## Reference text

The **`WaveShaperNode`** interface represents a non-linear distorter.

It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that uses a curve to apply a wave shaping distortion to the signal. Beside obvious distortion effects, it is often used to add a warm feeling to the signal.

A `WaveShaperNode` always has exactly one input and one output.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WaveShaperNode)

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
      <td><code>"max"</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td><code>2</code> (not used in the default count mode)</td>
    </tr>
    <tr>
      <th scope="row">Channel interpretation</th>
      <td><code>"speakers"</code></td>
    </tr>
  </tbody>
</table>

## Constructor

- [WaveShaperNode()](Web-API-WaveShaperNode-WaveShaperNode--0d511dd27c.md)
  - : Creates a new instance of a `WaveShaperNode` object.

## Instance properties

_Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [WaveShaperNode.curve](https://developer.mozilla.org/en-US/docs/Web/API/WaveShaperNode/curve)
  - : A [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) of numbers describing the distortion to apply.
- [WaveShaperNode.oversample](https://developer.mozilla.org/en-US/docs/Web/API/WaveShaperNode/oversample)
  - : An enumerated value indicating if oversampling must be used. Oversampling is a technique for creating more samples (up-sampling) before applying the distortion effect to the audio signal.

## Instance methods

_No specific method; inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Example

See [`BaseAudioContext.createWaveShaper()`](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createWaveShaper#examples) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WaveShaperNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WaveShaperNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
