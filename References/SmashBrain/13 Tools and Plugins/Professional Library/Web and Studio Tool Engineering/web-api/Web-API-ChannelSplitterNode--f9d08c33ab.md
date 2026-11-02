---
title: MDN — ChannelSplitterNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ChannelSplitterNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de2a76aca254a58f285a48a5ea6158b8e5fc7940cfb8d05f2b3ed3f4695de233
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — ChannelSplitterNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [BaseAudioContext: createChannelSplitter() method](Web-API-BaseAudioContext-createChannelSplitter--36683b2ba4.md) · [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md) · [ChannelSplitterNode: ChannelSplitterNode() constructor](Web-API-ChannelSplitterNode-ChannelSplitterNode--b68b1e66ff.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ChannelSplitterNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channelsplitternode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channelsplitternode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ChannelSplitterNode`

## Reference text

The `ChannelSplitterNode` interface, often used in conjunction with its opposite, [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md), separates the different channels of an audio source into a set of mono outputs. This is useful for accessing each channel separately, e.g., for performing channel mixing where gain must be separately controlled on each channel.

[Source image: Default channel splitter node with a single input splitting to form 6 mono outputs.](https://developer.mozilla.org/en-US/docs/Web/API/ChannelSplitterNode/webaudiosplitter.png)

If your `ChannelSplitterNode` always has one single input, the amount of outputs is defined by a parameter on its constructor and the call to [AudioContext.createChannelSplitter()](Web-API-BaseAudioContext-createChannelSplitter--36683b2ba4.md). In the case that no value is given, it will default to `6`. If there are fewer channels in the input than there are outputs, supernumerary outputs are silent.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChannelSplitterNode)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td>variable; defaults to <code>6</code>.</td>
    </tr>
    <tr>
      <th scope="row">Channel count mode</th>
      <td>
        <code>"explicit"</code>. Older implementations, as per earlier versions
        of the spec use <code>"max"</code>.
      </td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td>
        Fixed to the number of outputs. Older implementations, as per earlier
        versions of the spec use <code>2</code> (not used in the default count
        mode).
      </td>
    </tr>
    <tr>
      <th scope="row">Channel interpretation</th>
      <td><code>"discrete"</code></td>
    </tr>
  </tbody>
</table>

## Constructor

- [ChannelSplitterNode()](Web-API-ChannelSplitterNode-ChannelSplitterNode--b68b1e66ff.md)
  - : Creates a new `ChannelSplitterNode` object instance.

## Instance properties

_No specific property; inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Instance methods

_No specific method; inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Example

See [`BaseAudioContext.createChannelSplitter()`](Web-API-BaseAudioContext-createChannelSplitter--36683b2ba4.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChannelSplitterNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChannelSplitterNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
