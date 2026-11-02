---
title: 'MDN — MediaStreamTrack: getConstraints() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/getConstraints
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a5900ad4999d250b4d1aca38764931e3c66bf1384b96e2a676bcbce9a9c52bc7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
---

# MDN — MediaStreamTrack: getConstraints() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: applyConstraints() method](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) · [MediaStreamTrack: getSettings() method](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) · [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) · [MediaTrackConstraints: facingMode property](Web-API-MediaTrackConstraints-facingMode--5e8cc588fc.md) · [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/getConstraints) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/getconstraints/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/getconstraints/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaStreamTrack.getConstraints`

## Reference text

The **`getConstraints()`** method of
the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) interface returns a
[MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) object containing the set of constraints most
recently established for the track using a prior call to
[applyConstraints()](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md). These
constraints indicate values and ranges of values that the website or application has
specified are required or acceptable for the included constrainable properties.

Constraints can be used to ensure that the media meets certain guidelines you prefer.
For example, you may prefer high definition video but require that the frame rate be a
little low to help keep the data rate low enough not overtax the network. Constraints
can also specify ideal and/or acceptable sizes or ranges of sizes. See [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md) for details on how to work with constrainable properties.

## Syntax

```js-nolint
getConstraints()
```

### Parameters

None.

### Return value

A [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) object which indicates the constrainable
properties the website or app most recently set using
[applyConstraints()](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md). The properties
in the returned object are listed in the same order as when they were set, and only
properties specifically set by the site or app are included.

> [!NOTE]
> The returned set of constraints doesn't necessarily describe
> the actual state of the media. Even if any of the constraints couldn't be met, they
> are still included in the returned object as originally set by the site's code. To get
> the currently active settings for all constrainable properties, you should instead
> call [getSettings()](Web-API-MediaStreamTrack-getSettings--db5dee0684.md).

## Examples

This example obtains the current constraints for a track, sets the
[facingMode](Web-API-MediaTrackConstraints-facingMode--5e8cc588fc.md), and applies the updated
constraints.

```js
function switchCameras(track, camera) {
  const constraints = track.getConstraints();
  constraints.facingMode = camera;
  track.applyConstraints(constraints);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/getConstraints)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/getConstraints)
