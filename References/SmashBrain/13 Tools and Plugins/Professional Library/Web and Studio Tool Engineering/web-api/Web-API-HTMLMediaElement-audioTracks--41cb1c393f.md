---
title: 'MDN — HTMLMediaElement: audioTracks property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/audioTracks
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ffc115979b8bcf45fe243ec320db24bd262c16a24c210cb1b21bacb51dd1f0eb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — HTMLMediaElement: audioTracks property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) · [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) · [AudioTrackList: getTrackById() method](Web-API-AudioTrackList-getTrackById--6a56eb838a.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/audioTracks) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/audiotracks/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/audiotracks/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMediaElement.audioTracks`

## Reference text

The read-only **`audioTracks`**
property on [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) objects returns
an [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) object listing all of the [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md)
objects representing the media element's audio tracks.

The media element may be
either an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element or a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element.

The returned list is _live_; that is, as tracks are added to and removed from
the media element, the list's contents change dynamically. Once you have a reference to
the list, you can monitor it for changes to detect when new audio tracks are added or
existing ones removed. See [AudioTrackList events](Web-API-AudioTrackList--514ca408b2.md)
to learn more about watching for changes to a media element's track list.

## Value

An [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) object representing the list of audio tracks included
in the media element. The list of tracks can be accessed using array notation, or using
the object's [getTrackById()](Web-API-AudioTrackList-getTrackById--6a56eb838a.md) method.

Each track is represented by an [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) object which provides
information about the track.

## Examples

In this example, all of the audio tracks on a given element are muted.

### HTML

The HTML establishes the element itself.

```html
<video id="video" src="somevideo.mp4"></video>
```

### JavaScript

The JavaScript code handles muting the video element's audio tracks.

```js
const video = document.getElementById("video");

for (const track of video.audioTracks) {
  track.enabled = false;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/audioTracks)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/audioTracks)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md): Interface used to define the `HTMLMediaElement.audioTracks` property
- [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)
- [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md), [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md)
