---
title: MDN — IIRFilterNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IIRFilterNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 600a712584e5c6ba44a3b81466f02751ce5c334f478beba9774c9f21afec95c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 433
---

# MDN — IIRFilterNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) · [IIRFilterNode: IIRFilterNode() constructor](Web-API-IIRFilterNode-IIRFilterNode--14d0bb6e8b.md) · [IIRFilterNode: getFrequencyResponse() method](Web-API-IIRFilterNode-getFrequencyResponse--4974768700.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) · [Using IIR filters](Web-API-Web_Audio_API-Using_IIR_filters--3dd4a0b659.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IIRFilterNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/iirfilternode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/iirfilternode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IIRFilterNode`

## Reference text

The **`IIRFilterNode`** interface of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) processor which implements a general **[infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response)** (IIR) filter; this type of filter can be used to implement tone control devices and graphic equalizers as well. It lets the parameters of the filter response be specified, so that it can be tuned as needed.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IIRFilterNode)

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
      <td>Same as on the input</td>
    </tr>
    <tr>
      <th scope="row">Channel interpretation</th>
      <td><code>"speakers"</code></td>
    </tr>
  </tbody>
</table>

Typically, it's best to use the [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) interface to implement higher-order filters. There are several reasons why:

- Biquad filters are typically less sensitive to numeric quirks.
- The filter parameters of biquad filters can be automated.
- All even-ordered IIR filters can be created using [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md).

However, if you need to create an odd-ordered IIR filter, you'll need to use `IIRFilterNode`. You may also find this interface useful if you don't need automation, or for other reasons.

> [!NOTE]
> Once the node has been created, you can't change its coefficients.

`IIRFilterNode`s have a tail-time reference; they continue to output non-silent audio with zero input. As an IIR filter, the non-zero input continues forever, but this can be limited after some finite time in practice, when the output has approached zero closely enough. The actual time that takes depends on the filter coefficients provided.

## Constructor

- [IIRFilterNode()](Web-API-IIRFilterNode-IIRFilterNode--14d0bb6e8b.md)
  - : Creates a new instance of an IIRFilterNode object.

## Instance properties

_This interface has no properties of its own; however, it inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Instance methods

_Inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md). It also has the following additional methods:_

- [getFrequencyResponse()](Web-API-IIRFilterNode-getFrequencyResponse--4974768700.md)
  - : Uses the filter's current parameter settings to calculate the response for frequencies specified in the provided array of frequencies.

## Examples

You can find a [simple IIR filter demo live](https://mdn.github.io/webaudio-examples/iirfilter-node/). Also see the [source code on GitHub](https://github.com/mdn/webaudio-examples/tree/main/iirfilter-node). It includes some different coefficient values for different lowpass frequencies — you can change the value of the `filterNumber` constant to a value between 0 and 3 to check out the different available effects.

Also see our [Using IIR filters](Web-API-Web_Audio_API-Using_IIR_filters--3dd4a0b659.md) guide for a full explanation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IIRFilterNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IIRFilterNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [AudioNode](Web-API-AudioNode--a6e726fdda.md)
- [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md)
