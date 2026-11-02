---
title: 'MDN — BaseAudioContext: createChannelSplitter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createChannelSplitter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6855cade554c56f3533b31d34d7da42615e8787dd843a5921df922db7e59c04b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 159
---

# MDN — BaseAudioContext: createChannelSplitter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioNode: connect() method](Web-API-AudioNode-connect--fa4276ab8f.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md) · [ChannelSplitterNode: ChannelSplitterNode() constructor](Web-API-ChannelSplitterNode-ChannelSplitterNode--b68b1e66ff.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createChannelSplitter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createchannelsplitter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createchannelsplitter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BaseAudioContext.createChannelSplitter`

## Reference text

The `createChannelSplitter()` method of the [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) Interface is used to create a [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md),
which is used to access the individual channels of an audio stream and process them separately.

> [!NOTE]
> The [ChannelSplitterNode()](Web-API-ChannelSplitterNode-ChannelSplitterNode--b68b1e66ff.md)
> constructor is the recommended way to create a [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md); see
> [Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Syntax

```js-nolint
createChannelSplitter(numberOfOutputs)
```

### Parameters

- `numberOfOutputs`
  - : The number of channels in the input audio stream that you want to output separately;
    the default is 6 if this parameter is not specified.

### Return value

A [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md).

## Examples

The following simple example shows how you could separate a stereo track (say, a piece
of music), and process the left and right channel differently. To use them, you need to
use the second and third parameters of the [AudioNode.connect(AudioNode)](Web-API-AudioNode-connect--fa4276ab8f.md)
method, which allow you to specify the index of the channel to connect from and the
index of the channel to connect to.

```js
const ac = new AudioContext();
ac.decodeAudioData(someStereoBuffer, (data) => {
  const source = ac.createBufferSource();
  source.buffer = data;
  const splitter = ac.createChannelSplitter(2);
  source.connect(splitter);
  const merger = ac.createChannelMerger(2);

  // Reduce the volume of the left channel only
  const gainNode = ac.createGain();
  gainNode.gain.setValueAtTime(0.5, ac.currentTime);
  splitter.connect(gainNode, 0);

  // Connect the splitter back to the second input of the merger: we
  // effectively swap the channels, here, reversing the stereo image.
  gainNode.connect(merger, 0, 1);
  splitter.connect(merger, 1, 0);

  const dest = ac.createMediaStreamDestination();

  // Because we have used a ChannelMergerNode, we now have a stereo
  // MediaStream we can use to pipe the Web Audio graph to WebRTC,
  // MediaRecorder, etc.
  merger.connect(dest);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createChannelSplitter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createChannelSplitter)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
