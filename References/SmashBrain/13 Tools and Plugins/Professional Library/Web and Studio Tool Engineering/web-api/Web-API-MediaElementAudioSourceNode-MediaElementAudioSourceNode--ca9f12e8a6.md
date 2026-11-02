---
title: 'MDN — MediaElementAudioSourceNode: MediaElementAudioSourceNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode/MediaElementAudioSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b23ce6557f02249380821ae69b5743c8205a1941e57649491bee195336c9447
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — MediaElementAudioSourceNode: MediaElementAudioSourceNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [AudioNode: channelInterpretation property](Web-API-AudioNode-channelInterpretation--beee5da308.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) · [Basic concepts behind Web Audio API](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode/MediaElementAudioSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaelementaudiosourcenode/mediaelementaudiosourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaelementaudiosourcenode/mediaelementaudiosourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.MediaElementAudioSourceNode.MediaElementAudioSourceNode`

## Reference text

The **`MediaElementAudioSourceNode()`** constructor creates a new [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) object instance.

## Syntax

```js-nolint
new MediaElementAudioSourceNode(context, options)
```

### Parameters

- `context`
  - : An [AudioContext](Web-API-AudioContext--93abcf6983.md) representing the audio context you want the node to be associated with.
- `options`
  - : An object defining the properties you want the `MediaElementAudioSourceNode` to have:
    - `mediaElement`
      - : An [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) that will be used as the source for the audio.
    - `channelCount`
      - : An integer used to determine how many channels are used when [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) connections to any inputs to the node. (See
        [AudioNode.channelCount](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCount) for more information.) Its usage and precise
        definition depend on the value of `channelCountMode`.
    - `channelCountMode`
      - : A string describing the way channels must be matched between
        the node's inputs and outputs. (See [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md) for more
        information including default values.)
    - `channelInterpretation`
      - : A string describing the meaning of the channels. This
        interpretation will define how audio [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) will happen.
        The possible values are `"speakers"` or `"discrete"`. (See
        [AudioNode.channelInterpretation](Web-API-AudioNode-channelInterpretation--beee5da308.md) for more information including default
        values.)

### Return value

A new [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) object instance.

## Examples

```js
const ac = new AudioContext();
const mediaElement = document.createElement("audio");

const myAudioSource = new MediaElementAudioSourceNode(ac, {
  mediaElement,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode/MediaElementAudioSourceNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaElementAudioSourceNode/MediaElementAudioSourceNode)
