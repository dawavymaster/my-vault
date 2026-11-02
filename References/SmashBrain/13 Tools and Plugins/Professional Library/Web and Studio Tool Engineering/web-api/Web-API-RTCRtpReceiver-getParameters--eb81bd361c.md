---
title: 'MDN — RTCRtpReceiver: getParameters() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getParameters
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77fe826c86fe0592c46255a4874a94098bc244f97b06009f064339c9d4571f12
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 436
---

# MDN — RTCRtpReceiver: getParameters() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [Codecs used by WebRTC](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getParameters) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/getparameters/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/getparameters/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpReceiver.getParameters`

## Reference text

The **`getParameters()`** method of the [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) interface returns an object describing the current configuration for how the receiver's [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/track) is decoded.

## Syntax

```js-nolint
getParameters()
```

### Parameters

None.

### Return value

An object indicating the current configuration of the receiver.

<!-- Spec defines as RTCRtpReceiveParameters, which is just a RTCRtpParameters -->

- `codecs`
  - : An array of objects describing the [media codecs](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md) that the receiver is ready to use.
    This is the subset of codecs that the receiver has indicated it prefers and that the remote endpoint has indicated it is prepared to send.
    This parameter cannot be changed once initially set.

    Each codec object in the array may have the following properties: <!-- RTCRtpCodecParameters -->
    - `channels` *[optional]*
      - : A positive integer indicating the number of channels supported by the codec.
        For example, for audio codecs a value of 1 specifies monaural sound, while 2 indicates stereo.

    - `clockRate`
      - : A positive integer specifying the codec's clock rate in Hertz (Hz).
        The clock rate is the rate at which the codec's RTP timestamp advances.
        Most codecs have specific values or ranges of values they permit.
        The IANA maintains a [list of codecs and their parameters](https://www.iana.org/assignments/rtp-parameters#rtp-parameters-1), including their clock rates.

    - `mimeType`
      - : A string indicating the codec's MIME media type and subtype, specified as a string of the form `"type/subtype"`.
        The MIME type strings used by RTP differ from those used elsewhere.
        IANA maintains a [registry of valid MIME types](https://www.iana.org/assignments/rtp-parameters#rtp-parameters-2).
        Also see [Codecs used by WebRTC](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md) for details about potential codecs that might be referenced here.

    - `payloadType`
      - : The [RTP payload type](https://www.iana.org/assignments/rtp-parameters#rtp-parameters-1) used to identify this codec.

    - `sdpFmtpLine` *[optional]*
      - : A string giving the format specific parameters field from the `a=fmtp` line in the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) which corresponds to the codec [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) from the remote peer, if the field is present.
        If there is no parameters field, this property is left out.
        See [section 5.8 of the IETF specification for JSEP](https://datatracker.ietf.org/doc/html/draft-ietf-rtcweb-jsep-24#section-5.8) for more information.

- `headerExtensions`
  - : An array of zero or more RTP header extensions, each identifying an extension supported by the sender or receiver.
    Header extensions are described in [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html). This parameter cannot be changed once initially set.
- `rtcp`
  - : An object providing the configuration parameters used for [RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP) on the sender or receiver.
    This parameter cannot be changed once initially set.

    The object may have the following properties: <!-- RTCRtcpParameters -->
    - `cname`
      - : A string giving the canonical name (CNAME) used by RTCP (e.g., in SDES messages).
    - `reducedSize`
      - : A boolean that is `true` if reduced-size RTCP is configured ([RFC 5506](https://www.rfc-editor.org/rfc/rfc5506.html)), and `false` if compound RTCP is specified ([RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html)).

## Examples

This example obtains the canonical name (CNAME) being used for [RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP) on an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md).

```js
function getRtcpCNAME(receiver) {
  let parameters = receiver.getParameters();

  return parameters.rtcp.cname;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getParameters)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getParameters)
