---
title: MDN — AudioNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20ab5de3c3525e622220fbaf8afafb1c3d6d1f7403d7023804a99631eef25af6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 831
---

# MDN — AudioNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [AudioNode: channelInterpretation property](Web-API-AudioNode-channelInterpretation--beee5da308.md) · [AudioNode: connect() method](Web-API-AudioNode-connect--fa4276ab8f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audionode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audionode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioNode`

## Reference text

The **`AudioNode`** interface is a generic interface for representing an audio processing module.

Examples include:

- an audio source (e.g., an HTML [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, an [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md), etc.),
- the audio destination,
- intermediate processing module (e.g., a filter like [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) or [ConvolverNode](Web-API-ConvolverNode--75c87d3947.md)), or
- volume control (like [GainNode](Web-API-GainNode--2168985175.md))

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode)

> [!NOTE]
> An `AudioNode` can be target of events, therefore it implements the [EventTarget](Web-API-EventTarget--2559768534.md) interface.

## Instance properties

- [AudioNode.context](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/context) *[read-only]*
  - : Returns the associated [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md), that is the object representing the processing graph the node is participating in.
- [AudioNode.numberOfInputs](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/numberOfInputs) *[read-only]*
  - : Returns the number of inputs feeding the node. Source nodes are defined as nodes having a `numberOfInputs` property with a value of `0`.
- [AudioNode.numberOfOutputs](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/numberOfOutputs) *[read-only]*
  - : Returns the number of outputs coming out of the node. Destination nodes — like [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md) — have a value of `0` for this attribute.
- [AudioNode.channelCount](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCount)
  - : Represents an integer used to determine how many channels are used when [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) connections to any inputs to the node. Its usage and precise definition depend on the value of [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md).
- [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md)
  - : Represents an enumerated value describing the way channels must be matched between the node's inputs and outputs.
- [AudioNode.channelInterpretation](Web-API-AudioNode-channelInterpretation--beee5da308.md)
  - : Represents an enumerated value describing the meaning of the channels. This interpretation will define how audio [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) will happen.
    The possible values are `"speakers"` or `"discrete"`.

## Instance methods

_Also implements methods from the interface_ [EventTarget](Web-API-EventTarget--2559768534.md).

- [AudioNode.connect()](Web-API-AudioNode-connect--fa4276ab8f.md)
  - : Allows us to connect the output of this node to be input into another node, either as audio data or as the value of an [AudioParam](Web-API-AudioParam--969f837bc1.md).
- [AudioNode.disconnect()](Web-API-AudioNode-disconnect--3a160b2a87.md)
  - : Allows us to disconnect the current node from another one it is already connected to.

## Description

### The audio routing graph

[Source image: AudioNodes participating in an AudioContext create an audio routing graph.](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/webaudiobasics.png)

Each `AudioNode` has inputs and outputs, and multiple audio nodes are connected to build a _processing graph_. This graph is contained in an [AudioContext](Web-API-AudioContext--93abcf6983.md), and each audio node can only belong to one audio context.

A _source node_ has zero inputs but one or multiple outputs, and can be used to generate sound. On the other hand, a _destination node_ has no outputs; instead, all its inputs are directly played back on the speakers (or whatever audio output device the audio context uses). In addition, there are _processing nodes_ which have inputs and outputs. The exact processing done varies from one `AudioNode` to another but, in general, a node reads its inputs, does some audio-related processing, and generates new values for its outputs, or lets the audio pass through (for example in the [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md), where the result of the processing is accessed separately).

The more nodes in a graph, the higher the latency will be. For example, if your graph has a latency of 500ms, when the source node plays a sound, it will take half a second until that sound can be heard on your speakers (or even longer because of latency in the underlying audio device). Therefore, if you need to have interactive audio, keep the graph as small as possible, and put user-controlled audio nodes at the end of a graph. For example, a volume control (`GainNode`) should be the last node so that volume changes take immediate effect.

Each input and output has a given amount of _channels_. For example, mono audio has one channel, while stereo audio has two channels. The Web Audio API will up-mix or down-mix the number of channels as required; check the Web Audio spec for details.

For a list of all audio nodes, see the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) homepage.

### Creating an `AudioNode`

There are two ways to create an `AudioNode`: via the _constructor_ and via the _factory method_.

```js
// constructor
const analyserNode = new AnalyserNode(audioCtx, {
  fftSize: 2048,
  maxDecibels: -25,
  minDecibels: -60,
  smoothingTimeConstant: 0.5,
});
```

```js
// factory method
const analyserNode = audioCtx.createAnalyser();
analyserNode.fftSize = 2048;
analyserNode.maxDecibels = -25;
analyserNode.minDecibels = -60;
analyserNode.smoothingTimeConstant = 0.5;
```

You are free to use either constructors or factory methods, or mix both, however there are advantages to using the constructors:

- All parameters can be set during construction time and don't need to be set individually.
- You can [sub-class an audio node](https://github.com/WebAudio/web-audio-api/issues/251). While the actual processing is done internally by the browser and cannot be altered, you could write a wrapper around an audio node to provide custom properties and methods.
- Slightly better performance: In both Chrome and Firefox, the factory methods call the constructors internally.

_Brief history:_ The first version of the Web Audio spec only defined the factory methods. After a [design review in October 2013](https://github.com/WebAudio/web-audio-api/issues/250), it was decided to add constructors because they have numerous benefits over factory methods. The constructors were added to the spec from August to October 2016. Factory methods continue to be included in the spec and are not deprecated.

## Example

This simple snippet of code shows the creation of some audio nodes, and how the `AudioNode` properties and methods can be used. You can find examples of such usage on any of the examples linked to on the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) landing page (for example [Violent Theremin](https://github.com/mdn/webaudio-examples/tree/main/violent-theremin)).

```js
const audioCtx = new AudioContext();

const oscillator = new OscillatorNode(audioCtx);
const gainNode = new GainNode(audioCtx);

oscillator.connect(gainNode).connect(audioCtx.destination);

oscillator.context;
oscillator.numberOfInputs;
oscillator.numberOfOutputs;
oscillator.channelCount;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
