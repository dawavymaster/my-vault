---
title: 'MDN — MediaTrackConstraints: echoCancellation property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/echoCancellation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ebef4b6e6e99d2c457b90c338261d35f0d6e6908b6c6898de00609f12aa9f775
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 412
---

# MDN — MediaTrackConstraints: echoCancellation property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices: getSupportedConstraints() method](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: getSettings() method](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) · [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md) · [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/echoCancellation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/echocancellation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/echocancellation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaStreamTrack.applyConstraints.echoCancellation_constraint`

## Reference text

The [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) dictionary's
**`echoCancellation`** property is a
[`ConstrainBooleanOrDOMString`](Web-API-MediaTrackConstraints--c3c44b1a96.md) describing the requested or mandatory constraints placed
upon the value of the [`echoCancellation`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) constrainable property.

If needed, you can determine whether or not this constraint is supported by checking
the value of [`echoCancellation`](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) as returned
by a call to [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md). However, typically
this is unnecessary since browsers will ignore any constraints they're unfamiliar with.

## Value

A boolean, a string, or a [`ConstrainBooleanOrDOMString`](Web-API-MediaTrackConstraints--c3c44b1a96.md) object.

If the browser supports specific echo cancellation types, the value can be set as one of the following:

- `"all"` *[experimental]*
  - : All user system-generated audio captured by the user's microphone is removed. This is useful for example in situations where you want to avoid capturing privacy-sensitive audio such as screen reader output and system notifications.
- `"remote-only"` *[experimental]*
  - : Only user system-generated audio captured by the user's microphone from remote sources (as represented by [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)s sourced from an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)) is removed. This is useful when you want to remove echo from communication with remote peers but still share local audio, such as in the case of a music lesson where the teacher wants to hear their student(s) playing along to an audio track but still communicate clearly with them.
- `true`
  - : The browser decides what audio will be removed from the signals recorded by the microphone. It must attempt to cancel at least as much as `remote-only` and should attempt to cancel as much as `all`.
- `false`
  - : No audio is removed; no echo cancellation will take place.

If the browser doesn't support specific echo cancellation types, the value can be `true` or `false`.

If set as one of the above values, the user agent will attempt to obtain media with echo cancellation enabled or disabled as specified, if possible, but will not fail if this can't be done.

If the value is given as an object with an `exact` field, that field's value indicates a required setting for the echo cancellation feature; if it can't be met, then the request will result in an error.

## Examples

See the [Constraint exerciser](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md) example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/echoCancellation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/echoCancellation)

## See also

- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)
- [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md)
- [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
