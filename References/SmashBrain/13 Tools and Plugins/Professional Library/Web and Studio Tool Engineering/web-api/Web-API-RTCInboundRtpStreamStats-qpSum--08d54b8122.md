---
title: 'MDN — RTCInboundRtpStreamStats: qpSum property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/qpSum
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f0731b72b6aff3e1e3d4bb0acda203953b0ba57b1718c7d0f33340f6d931265c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 360
---

# MDN — RTCInboundRtpStreamStats: qpSum property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) · [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/qpSum) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/qpsum/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/qpsum/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_inbound-rtp.qpSum`

## Reference text

The **`qpSum`** property of the [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) dictionary indicates the sum of the **Quantization Parameter** (**QP**) values for every frame sent or received on the video track corresponding to this `RTCInboundRtpStreamStats` object.

In general, a larger numbers indicates that the video data is more heavily compressed.

> [!NOTE]
> This value is only available for video media.

## Value

A positive integer.

## Description

[Quantization](https://en.wikipedia.org/wiki/Quantization) is the process of applying lossy compression to a range of values, resulting in a single **quantum value**.
This value takes the place of the range of values, thereby reducing the number of different values that appear in the overall data set, making the data more compressible.
The quantization process and the amount of compression can be controlled using one or more parameters.

It's important to keep in mind that the value of QP can change periodically—even every frame—so it's difficult to know for certain how substantial the compression is.
The best you can do is make an estimate.
You can, for example, use the value of [RTCReceivedRtpStreamStats.framesDecoded](https://developer.mozilla.org/en-US/docs/Web/API/RTCReceivedRtpStreamStats/framesDecoded) if receiving the media (or [RTCSentRtpStreamStats.framesEncoded](https://developer.mozilla.org/en-US/docs/Web/API/RTCSentRtpStreamStats/framesEncoded) if sending it) to get the number of frames handled so far, and compute an average from there.
See [Calculating average quantization](#calculating_average_quantization) below for a function that does this.

Also, the exact meaning of the QP value depends on the [codec](https://developer.mozilla.org/en-US/docs/Glossary/codec) being used.
For example, for the VP8 codec, the QP value can be anywhere from 1 to 127 and is found in the frame header element `"y_ac_qi"`, whose value is defined in [RFC 6386](https://www.rfc-editor.org/rfc/rfc6386.html).
H.264 uses a QP which ranges from 0 to 51; in this case, it's an index used to derive a scaling matrix used during the quantization process.
Additionally, QP is not likely to be the only parameter the codec uses to adjust the compression. See the individual codec specifications for details.

## Examples

### Calculating average quantization

The `calculateAverageQP()` function shown below computes the average QP for the given [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) object that contains RTP stream statistics, returning 0 if the object doesn't describe an RTP stream.

```js
function calculateAverageQP(stats) {
  let frameCount = 0;

  switch (stats.type) {
    case "inbound-rtp":
    case "remote-inbound-rtp":
      frameCount = stats.framesDecoded;
      break;
    case "outbound-rtp":
    case "remote-outbound-rtp":
      frameCount = stats.framesEncoded;
      break;
    default:
      return 0;
  }

  return status.qpSum / frameCount;
}
```

Note that QP values can vary from codec to codec.
This value is therefore only potentially useful when compared against the same codec.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/qpSum)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/qpSum)
