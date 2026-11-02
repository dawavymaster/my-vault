---
title: 'MDN — MediaTrackConstraints: deviceId property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/deviceId
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2516ca674e3607fd290629a756ad2109e18d43fc36b254dea9a7a024e443c3f8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 325
---

# MDN — MediaTrackConstraints: deviceId property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices: getSupportedConstraints() method](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: applyConstraints() method](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) · [MediaStreamTrack: getCapabilities() method](Web-API-MediaStreamTrack-getCapabilities--041e7c1e92.md) · [MediaStreamTrack: getSettings() method](Web-API-MediaStreamTrack-getSettings--db5dee0684.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/deviceId) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/deviceid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/deviceid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaStreamTrack.applyConstraints.deviceId_constraint`

## Reference text

The [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) dictionary's
**`deviceId`** property is a [`ConstrainDOMString`](Web-API-MediaTrackConstraints--c3c44b1a96.md)
describing the requested or mandatory constraints placed upon the value of the
[`deviceId`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) constrainable property.

If needed, you can determine whether or not this constraint is supported by checking
the value of [`deviceId`](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) as returned by a
call to [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md). However, typically this
is unnecessary since browsers will ignore any constraints they're unfamiliar with.

Because [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) doesn't include this information, tracks associated with a
[WebRTC](Web-API-WebRTC_API--69874c4967.md) [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
will never include this property.

## Value

An object based on [`ConstrainDOMString`](Web-API-MediaTrackConstraints--c3c44b1a96.md) specifying one or more acceptable,
ideal, and/or exact (mandatory) device IDs which are acceptable as the source of media
content.

Device IDs are unique for a given origin, and are guaranteed to be the same across
browsing sessions on the same origin. However, the value of the `deviceId` is
determined by the source of the track's content, and there's no particular format
mandated by the specification (although some kind of GUID is recommended). That means
that a given track will only return one value for the `deviceId` when you
call [getCapabilities()](Web-API-MediaStreamTrack-getCapabilities--041e7c1e92.md).

Because of this, there's no use for the device ID when calling
[MediaStreamTrack.applyConstraints()](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md), since there is only one possible
value; however, you can record a `deviceId` and use it to ensure that you get
the same source for multiple calls to [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md).

> [!NOTE]
> An exception to the rule that device IDs are the same across browsing sessions:
> private browsing mode will use a different ID, and will change it each browsing
> session.

## Examples

See the [Constraint exerciser](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md) example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/deviceId)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/deviceId)

## See also

- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)
- [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md)
- [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
