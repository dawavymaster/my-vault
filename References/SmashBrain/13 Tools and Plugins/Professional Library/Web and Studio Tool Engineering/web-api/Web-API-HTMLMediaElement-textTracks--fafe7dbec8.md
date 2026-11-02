---
title: 'MDN — HTMLMediaElement: textTracks property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/textTracks
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b00acc09b92cb375c4f62e47cad18ee9ec29db63cba38767d0d98ce51e966043
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 365
---

# MDN — HTMLMediaElement: textTracks property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) · [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [TextTrack](Web-API-TextTrack--1961cb5b31.md) · [TextTrackList](Web-API-TextTrackList--d1e432799f.md) · [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/textTracks) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/texttracks/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/texttracks/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMediaElement.textTracks`

## Reference text

The read-only **`textTracks`**
property on [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) objects returns a
[TextTrackList](Web-API-TextTrackList--d1e432799f.md) object listing all of the [TextTrack](Web-API-TextTrack--1961cb5b31.md)
objects representing the media element's text tracks, in the same order as in
the list of text tracks.

You can detect when tracks are added to and removed from an
[`<audio>`](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or
[`<video>`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element
using the `addtrack` and `removetrack` events. However, these
events aren't sent directly to the media element itself. Instead, they're sent to the
track list object of the [`HTMLMediaElement`](Web-API-HTMLMediaElement--876a09f419.md)
that corresponds to the type of track that was added to the element

The returned list is _live_; that is, as tracks are added to and removed from
the media element, the list's contents change dynamically. Once you have a reference to
the list, you can monitor it for changes to detect when new text tracks are added or
existing ones removed.

See [TextTrackList events](Web-API-TextTrackList--d1e432799f.md) to learn
more about watching for changes to a media element's track list.

## Value

A [TextTrackList](Web-API-TextTrackList--d1e432799f.md) object representing the list of text tracks included in the media element. The list of tracks can be accessed using `textTracks[n]` to get the n-th text track from the object's list of text tracks, or using the [`textTracks.getTrackById()`](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/getTrackById)
method.

Each track is represented by a [TextTrack](Web-API-TextTrack--1961cb5b31.md) object which provides
information about the track.

## Examples

We start with a
[`<video>`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) that has
several [`<track>`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md)
children

```html
<video controls>
  <source src="/shared-assets/videos/sintel-short.webm" type="video/webm" />
  <source src="/shared-assets/videos/sintel-short.mp4" type="video/mp4" />
  <track
    kind="subtitles"
    src="/shared-assets/misc/sintel-en.vtt"
    srclang="en"
    label="English" />
  <track
    kind="subtitles"
    src="/shared-assets/misc/sintel-de.vtt"
    srclang="de"
    label="Deutsch" />
  <track
    kind="subtitles"
    src="/shared-assets/misc/sintel-es.vtt"
    srclang="es"
    label="Español" />
</video>
```

The `HTMLMediaElement.textTracks` returns a `TextTrackList` through which we can iterate. Here we set all three tracks to show simultaneously.

```js
const tracks = document.querySelector("video").textTracks;

for (const track of tracks) {
  track.mode = "showing";
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/textTracks)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/textTracks)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/textTracks)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md): Interface used to define the `HTMLMediaElement.textTracks` property
- [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)
- [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md), [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md)
- [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md), [VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md)
- [`addtrack`](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/addtrack_event),
  [`change`](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/change_event),
  [`removetrack`](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/removetrack_event): AudioTrackList events
- [`addtrack`](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/addtrack_event),
  [`change`](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/change_event),
  [`removetrack`](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/removetrack_event): VideoTrackList events
