---
title: 'MDN — RTCCodecStats: sdpFmtpLine property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/sdpFmtpLine
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 91856e764d9e092e6ad09dea131fa2fb91dd96fd8d45e35a56565c1717a388f5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — RTCCodecStats: sdpFmtpLine property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md) · [RTCRtpReceiver: getParameters() method](Web-API-RTCRtpReceiver-getParameters--eb81bd361c.md) · [RTCRtpSender: getParameters() method](Web-API-RTCRtpSender-getParameters--01de4e3762.md) · [RTCRtpSender: setParameters() method](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md) · [RTCRtpTransceiver: setCodecPreferences() method](Web-API-RTCRtpTransceiver-setCodecPreferences--2b19d88a18.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/sdpFmtpLine) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtccodecstats/sdpfmtpline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtccodecstats/sdpfmtpline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_codec.sdpFmtpLine`

## Reference text

The **`sdpFmtpLine`** property of the [RTCCodecStats](Web-API-RTCCodecStats--d6de3f0404.md) dictionary is a string containing the format-specific parameters of the codec.

These are the values in the `"a=fmtp"` line in the codec's [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) (if present) after the payload type number (see [section 5.8 of the IETF specification for JSEP](https://datatracker.ietf.org/doc/html/draft-ietf-rtcweb-jsep-24#section-5.8)).

## Values

A string containing the format-specific parameters of the codec.

## Description

The `"a=fmtp"` line in the codec's [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) line has the following format, where the payload type (see [RTCCodecStats.payloadType](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/payloadType)) and parameters depend on the codec:

```plain
a=fmtp:<payload_type_number> param1=value1; ...; paramN=valueN
```

For example, the following line would indicate that the "opus" codec, which has a `payloadType` 99, has the format-specific parameters `maxplaybackrate` and `stereo`:

```plain
a=fmtp:99 maxplaybackrate=16000; stereo=1;
```

For this codec, the value in `sdpFmtpLine` would be `maxplaybackrate=16000; stereo=1;`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/sdpFmtpLine)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCCodecStats/sdpFmtpLine)

## See also

- `codecs.sdpFmtpLine` option in parameter passed to [`RTCRtpTransceiver.setCodecPreferences()`](Web-API-RTCRtpTransceiver-setCodecPreferences--2b19d88a18.md) and [`RTCRtpSender.setParameters()`](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md).
- `codecs.sdpFmtpLine` in object returned by [`RTCRtpSender.getParameters()`](Web-API-RTCRtpSender-getParameters--01de4e3762.md) and [`RTCRtpReceiver.getParameters()`](Web-API-RTCRtpReceiver-getParameters--eb81bd361c.md).
