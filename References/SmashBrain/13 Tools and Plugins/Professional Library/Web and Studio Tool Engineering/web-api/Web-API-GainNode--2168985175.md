---
title: MDN — GainNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GainNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6366c0fa78898f9b5448b3ba2ca9fdf592f53ee102ba9c9911ce9e1b705c53ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 318
---

# MDN — GainNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParam: value property](Web-API-AudioParam-value--b7e665ae42.md) · [BaseAudioContext: createGain() method](Web-API-BaseAudioContext-createGain--658b66f61b.md) · [GainNode: GainNode() constructor](Web-API-GainNode-GainNode--20b3547838.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GainNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gainnode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gainnode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GainNode`

## Reference text

The `GainNode` interface represents a change in volume. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) audio-processing module that causes a given gain to be applied to the input data before its propagation to the output. A `GainNode` always has exactly one input and one output, both with the same number of channels.

The gain is a unitless value, changing with time, that is multiplied to each corresponding sample of all input channels. If modified, the new gain is instantly applied, causing unaesthetic 'clicks' in the resulting audio. To prevent this from happening, never change the value directly but use the exponential interpolation methods on the [AudioParam](Web-API-AudioParam--969f837bc1.md) interface.

[Source image: The GainNode is increasing the gain of the output.](https://developer.mozilla.org/en-US/docs/Web/API/GainNode/webaudiogainnode.png)

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GainNode)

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

- [GainNode()](Web-API-GainNode-GainNode--20b3547838.md)
  - : Creates and returns a new `GainNode` object. As an alternative, you can use the [BaseAudioContext.createGain()](Web-API-BaseAudioContext-createGain--658b66f61b.md) factory method; see [Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Instance properties

_Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [GainNode.gain](https://developer.mozilla.org/en-US/docs/Web/API/GainNode/gain) *[read-only]*
  - : An [a-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing the amount of gain to apply. You have to set [AudioParam.value](Web-API-AudioParam-value--b7e665ae42.md) or use the methods of `AudioParam` to change the effect of gain.

## Instance methods

_No specific method; inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Example

See [`BaseAudioContext.createGain()`](Web-API-BaseAudioContext-createGain--658b66f61b.md) for example code showing how to use an `AudioContext` to create a `GainNode`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GainNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GainNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
