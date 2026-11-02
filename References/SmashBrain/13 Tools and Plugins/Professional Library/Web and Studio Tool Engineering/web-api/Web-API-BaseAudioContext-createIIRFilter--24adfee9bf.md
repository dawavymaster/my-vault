---
title: 'MDN — BaseAudioContext: createIIRFilter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createIIRFilter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5dc00e80151138d8b2820cb973c37c05fb45894cda13656ecea38b33aef6ebc8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — BaseAudioContext: createIIRFilter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md) · [IIRFilterNode: IIRFilterNode() constructor](Web-API-IIRFilterNode-IIRFilterNode--14d0bb6e8b.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createIIRFilter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createiirfilter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createiirfilter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BaseAudioContext.createIIRFilter`

## Reference text

The **`createIIRFilter()`** method of the [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) interface creates an [IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md), which represents a general **[infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response)** (IIR) filter which can be configured to serve as various types of filter.

> [!NOTE]
> The [IIRFilterNode()](Web-API-IIRFilterNode-IIRFilterNode--14d0bb6e8b.md)
> constructor is the recommended way to create an [IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md); see
> [Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Syntax

```js-nolint
createIIRFilter(feedforward, feedback)
```

### Parameters

- `feedforward`
  - : An array of floating-point values specifying the feedforward (numerator)
    coefficients for the transfer function of the IIR filter. The maximum length of this
    array is 20, and at least one value must be nonzero.
- `feedback`
  - : An array of floating-point values specifying the feedback (denominator) coefficients
    for the transfer function of the IIR filter. This array may have up to 20 members, the
    first of which must not be zero.

### Return value

An [IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md) implementing the filter with the specified feedback and
feedforward coefficient arrays.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if all of the `feedforward` coefficients are 0, or if the first
    `feedback` coefficient is 0.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if one or both of the input arrays exceeds 20 members.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createIIRFilter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createIIRFilter)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md)
- [AudioNode](Web-API-AudioNode--a6e726fdda.md)
