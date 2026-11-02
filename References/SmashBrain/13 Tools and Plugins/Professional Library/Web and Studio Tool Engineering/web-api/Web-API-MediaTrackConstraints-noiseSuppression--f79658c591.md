---
title: 'MDN — MediaTrackConstraints: noiseSuppression property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2ef24aac8368322b1d7d948d7e4595cef5275eda9e25c3bb5a6c26a20bfd5a6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — MediaTrackConstraints: noiseSuppression property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices: getSupportedConstraints() method](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: getSettings() method](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) · [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md) · [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/noisesuppression/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/noisesuppression/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaStreamTrack.applyConstraints.noiseSuppression_constraint`

## Reference text

The [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) dictionary's **`noiseSuppression`** property is a [`ConstrainBoolean`](Web-API-MediaTrackConstraints--c3c44b1a96.md) describing the requested or mandatory constraints placed upon the value of the [`noiseSuppression`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) constrainable property.

If needed, you can determine whether or not this constraint is supported by checking
the value of [`noiseSuppression`](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) as returned
by a call to [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md). However, typically
this is unnecessary since browsers will ignore any constraints they're unfamiliar with.

Noise suppression is typically provided by microphones, although it can be provided by
other input sources as well.

## Value

If this value is a simple `true` or `false`, the user agent will
attempt to obtain media with noise suppression enabled or disabled as specified, if
possible, but will not fail if this can't be done. If, instead, the value is given as an
object with an `exact` field, that field's Boolean value indicates a required
setting for the noise suppression feature; if it can't be met, then the request will
result in an error.

## Examples

See the [Constraint exerciser](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md) example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression)

## See also

- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)
- [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md)
- [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
