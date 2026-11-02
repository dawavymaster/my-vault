---
title: MDN — StereoPannerNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ee572dcdeecc082eebc97c1a239bc6d62bf2fabeb3e862d29a46e22d56a15f7f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 266
---

# MDN — StereoPannerNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [BaseAudioContext: createStereoPanner() method](Web-API-BaseAudioContext-createStereoPanner--18ef40b457.md) · [PannerNode](Web-API-PannerNode--d900ac92c3.md) · [StereoPannerNode: StereoPannerNode() constructor](Web-API-StereoPannerNode-StereoPannerNode--b4d3aed5ce.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/stereopannernode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/stereopannernode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.StereoPannerNode`

## Reference text

The `StereoPannerNode` interface of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) represents a simple stereo panner node that can be used to pan an audio stream left or right. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) audio-processing module that positions an incoming audio stream in a stereo image using a low-cost equal-power [panning algorithm](https://webaudio.github.io/web-audio-api/#panning-algorithm).

The [pan](https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode/pan) property takes a unitless value between `-1` (full left pan) and `1` (full right pan). This interface was introduced as a much simpler way to apply a simple panning effect than having to use a full [PannerNode](Web-API-PannerNode--d900ac92c3.md).

[Source image: The Stereo Panner Node moved the sound's position from the center of two speakers to the left.](https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode/stereopannernode.png)

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode)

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

- [StereoPannerNode()](Web-API-StereoPannerNode-StereoPannerNode--b4d3aed5ce.md)
  - : Creates a new instance of a `StereoPannerNode` object.

## Instance properties

_Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [StereoPannerNode.pan](https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode/pan) *[read-only]*
  - : An [a-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing the amount of panning to apply.

## Instance methods

_No specific method; inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Example

See [`BaseAudioContext.createStereoPanner()`](Web-API-BaseAudioContext-createStereoPanner--18ef40b457.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
