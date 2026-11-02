---
title: 'MDN — HTMLMediaElement: videoTracks property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/videoTracks
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b1ca7deba93d9ceff92fde36d2467021bee13dbf70d601464b919086edb5399a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — HTMLMediaElement: videoTracks property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md) · [VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/videoTracks) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/videotracks/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/videotracks/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMediaElement.videoTracks`

## Reference text

The read-only **`videoTracks`**
property on [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) objects returns a
[VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md) object listing all of the [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md)
objects representing the media element's video tracks.

The returned list is _live_; that is, as tracks are added to and removed from
the media element, the list's contents change dynamically. Once you have a reference to
the list, you can monitor it for changes to detect when new video tracks are added or
existing ones removed. See [VideoTrackList events](Web-API-VideoTrackList--b7f71f800b.md)
to learn more about watching for changes to a media element's track list.

## Value

A [VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md) object representing the list of video tracks included
in the media element. The list of tracks can be accessed using array notation, or using
the object's [getTrackById()](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/getTrackById) method.

Each track is represented by a [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md) object which provides
information about the track.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/videoTracks)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/videoTracks)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md): Interface used to define the `HTMLMediaElement.videoTracks` property
- [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)
- [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md), [VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md)
