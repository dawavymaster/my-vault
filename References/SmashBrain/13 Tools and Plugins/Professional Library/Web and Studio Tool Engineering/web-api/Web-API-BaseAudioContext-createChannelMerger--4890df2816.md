---
title: 'MDN — BaseAudioContext: createChannelMerger() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createChannelMerger
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ff78034c9a3cb38afd1c25005a0b178d8f6f50a2786539d5ea2f17908c1e5a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — BaseAudioContext: createChannelMerger() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioNode: connect() method](Web-API-AudioNode-connect--fa4276ab8f.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md) · [ChannelMergerNode: ChannelMergerNode() constructor](Web-API-ChannelMergerNode-ChannelMergerNode--fab3cf9f60.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createChannelMerger) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createchannelmerger/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createchannelmerger/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BaseAudioContext.createChannelMerger`

## Reference text

The `createChannelMerger()` method of the [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) interface creates a [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md),
which combines channels from multiple audio streams into a single audio stream.

> [!NOTE]
> The [ChannelMergerNode()](Web-API-ChannelMergerNode-ChannelMergerNode--fab3cf9f60.md) constructor is the
> recommended way to create a [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md); see
> [Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Syntax

```js-nolint
createChannelMerger(numberOfInputs)
```

### Parameters

- `numberOfInputs`
  - : The number of channels in the input audio streams, which the output stream will
    contain; the default is 6 if this parameter is not specified.

### Return value

A [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md).

## Examples

The following example shows how you could separate a stereo track (say, a piece of
music), and process the left and right channel differently. To use them, you need to use
the second and third parameters of the [AudioNode.connect(AudioNode)](Web-API-AudioNode-connect--fa4276ab8f.md)
method, which allow you to specify both the index of the channel to connect from and the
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createChannelMerger)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createChannelMerger)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
