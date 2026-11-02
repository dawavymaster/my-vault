---
title: MDN — ChannelMergerNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 59ec23f175b64db9cc835f021c28c023c1089bd7a58a1696f1e443565c36d10a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
---

# MDN — ChannelMergerNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [BaseAudioContext: createChannelMerger() method](Web-API-BaseAudioContext-createChannelMerger--4890df2816.md) · [ChannelMergerNode: ChannelMergerNode() constructor](Web-API-ChannelMergerNode-ChannelMergerNode--fab3cf9f60.md) · [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channelmergernode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channelmergernode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ChannelMergerNode`

## Reference text

The `ChannelMergerNode` interface, often used in conjunction with its opposite, [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md), reunites different mono inputs into a single output. Each input is used to fill a channel of the output. This is useful for accessing each channel separately, e.g., for performing channel mixing where gain must be separately controlled on each channel.

[Source image: Default channel merger node with six mono inputs combining to form a single output.](https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode/webaudiomerger.png)

If `ChannelMergerNode` has one single output, but as many inputs as there are channels to merge; the number of inputs is defined as a parameter of its constructor and the call to [AudioContext.createChannelMerger()](Web-API-BaseAudioContext-createChannelMerger--4890df2816.md). In the case that no value is given, it will default to `6`.

Using a `ChannelMergerNode`, it is possible to create outputs with more channels than the rendering hardware is able to process. In that case, when the signal is sent to the [AudioContext.listener](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/listener) object, supernumerary channels will be ignored.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td>variable; defaults to <code>6</code>.</td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count mode</th>
      <td><code>"explicit"</code></td>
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

- [ChannelMergerNode()](Web-API-ChannelMergerNode-ChannelMergerNode--fab3cf9f60.md)
  - : Creates a new `ChannelMergerNode` object instance.

## Instance properties

_No specific property; inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Instance methods

_No specific method; inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Example

See [`BaseAudioContext.createChannelMerger()`](Web-API-BaseAudioContext-createChannelMerger--4890df2816.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
