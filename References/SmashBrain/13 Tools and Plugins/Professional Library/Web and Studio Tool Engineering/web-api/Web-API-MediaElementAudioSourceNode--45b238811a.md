---
title: MDN — MediaElementAudioSourceNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ba9799614c5bba84d392f6b44d76f361314652bac185f213d7cbe717e9d15049
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — MediaElementAudioSourceNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext: createMediaElementSource() method](Web-API-AudioContext-createMediaElementSource--8702c7f6ba.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaElementAudioSourceNode: MediaElementAudioSourceNode() constructor](Web-API-MediaElementAudioSourceNode-MediaElementAudioSourceNode--ca9f12e8a6.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaelementaudiosourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaelementaudiosourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaElementAudioSourceNode`

## Reference text

The `MediaElementAudioSourceNode` interface represents an audio source consisting of an HTML [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that acts as an audio source.

A `MediaElementAudioSourceNode` has no inputs and exactly one output, and is created using the [AudioContext.createMediaElementSource()](Web-API-AudioContext-createMediaElementSource--8702c7f6ba.md) method. The number of channels in the output equals the number of channels of the audio referenced by the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) used in the creation of the node, or is 1 if the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) has no audio.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td><code>0</code></td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td>
        2 (but note that [AudioNode.channelCount](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCount) is only used for up-mixing and down-mixing [AudioNode](Web-API-AudioNode--a6e726fdda.md) inputs, and <code>MediaElementAudioSourceNode</code> doesn't have any input)
      </td>
    </tr>
  </tbody>
</table>

## Constructor

- [MediaElementAudioSourceNode()](Web-API-MediaElementAudioSourceNode-MediaElementAudioSourceNode--ca9f12e8a6.md)
  - : Creates a new `MediaElementAudioSourceNode` object instance.

## Instance properties

_Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [mediaElement](https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode/mediaElement) *[read-only]*
  - : The [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) used when constructing this `MediaStreamAudioSourceNode`.

## Instance methods

_Inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Example

See [`AudioContext.createMediaElementSource()`](Web-API-AudioContext-createMediaElementSource--8702c7f6ba.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
