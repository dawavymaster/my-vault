---
title: 'MDN — RTCInboundRtpStreamStats: ssrc property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/ssrc
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b2cd4278903fbc1fb133ff0a79c03f638a7446ae9a0cb376a12fc30dc1ba6e7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — RTCInboundRtpStreamStats: ssrc property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCEncodedAudioFrame: getMetadata() method](Web-API-RTCEncodedAudioFrame-getMetadata--f6d6e5f1e2.md) · [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) · [RTCRtpReceiver: getSynchronizationSources() method](Web-API-RTCRtpReceiver-getSynchronizationSources--0b5b6b52a9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/ssrc) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/ssrc/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcinboundrtpstreamstats/ssrc/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_inbound-rtp.ssrc`

## Reference text

The **`ssrc`** property of the [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) dictionary identifies the synchronization source (SSRC) of this stream of [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) packets.

## Value

A positive integer.

## Description

The **`ssrc`** property uniquely identifies the SSRC of the RTP packets whose statistics are covered by this [RTCInboundRtpStreamStats](Web-API-RTCInboundRtpStreamStats--a47c6808a7.md) object.

A synchronization source might be something like a microphone, or a mixer application that combines multiple sources.
All packets from the same source share the same time source and sequence space, and so can be ordered relative to each other.
Note that two streams with the same `ssrc` value refer to the same source.

The manner in which SSRC values are generated is not mandated by the specification, although it does make recommendations.
You should not make any assumptions based on the value of `ssrc` other than that any two objects with the same `ssrc` value refer to the same source.
See [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html) for additional information about `ssrc`.

> [!NOTE]
> The specification includes an example that generates values for `ssrc` using MD5.
> While not part of the standard, exactly, it is a good mechanism that may be used by some browsers; others may use other methods, such as random number generators.
> _Do not_ rely upon these values meaning anything other than "these objects are associated with the same source."

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/ssrc)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats/ssrc)

## See also

- [RTCRtpReceiver.getSynchronizationSources()](Web-API-RTCRtpReceiver-getSynchronizationSources--0b5b6b52a9.md)
- [RTCEncodedAudioFrame.getMetadata()](Web-API-RTCEncodedAudioFrame-getMetadata--f6d6e5f1e2.md)
