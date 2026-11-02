---
title: MDN — VideoTrack
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e89937c4e8ff7c64d2501f6e8c2ade47754b5be5d2138f31938013e10517fa78
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 358
---

# MDN — VideoTrack

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement: videoTracks property](Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) · [VideoTrack: kind property](Web-API-VideoTrack-kind--fdd0181bae.md) · [VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) · [Array.prototype.forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videotrack/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videotrack/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.VideoTrack`

## Reference text

The **`VideoTrack`** interface represents a single video track from a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element.

The most common use for accessing a `VideoTrack` object is to toggle its [selected](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack/selected) property in order to make it the active video track for its [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element.

## Instance properties

- [selected](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack/selected)
  - : A Boolean value which controls whether or not the video track is active. Only a single video track can be active at any given time, so setting this property to `true` for one track while another track is active will make that other track inactive.
- [id](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack/id) *[read-only]*
  - : A string which uniquely identifies the track within the media. This ID can be used to locate a specific track within a video track list by calling [VideoTrackList.getTrackById()](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/getTrackById). The ID can also be used as the fragment part of the URL if the media supports seeking by media fragment per the [Media Fragments URI specification](https://www.w3.org/TR/media-frags/).
- [kind](Web-API-VideoTrack-kind--fdd0181bae.md) *[read-only]*
  - : A string specifying the category into which the track falls. For example, the main video track would have a `kind` of `"main"`.
- [label](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack/label) *[read-only]*
  - : A string providing a human-readable label for the track. For example, a track whose `kind` is `"sign"` might have a `label` of `"A sign-language interpretation"`. This string is empty if no label is provided.
- [language](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack/language) *[read-only]*
  - : A string specifying the video track's primary language, or an empty string if unknown. The language is specified as a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag) such as `"en-US"` or `"pt-BR"`.
- [sourceBuffer](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack/sourceBuffer) *[read-only]*
  - : The [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) that created the track. Returns null if the track was not created by a [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) or the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) has been removed from the [MediaSource.sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) attribute of its parent media source.

## Usage notes

To get a `VideoTrack` for a given media element, use the element's [videoTracks](Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md) property, which returns a [VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md) object from which you can get the individual tracks contained in the media:

```js
const el = document.querySelector("video");
const tracks = el.videoTracks;
```

You can then access the media's individual tracks using either array syntax or functions such as [forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md).

This first example gets the first video track on the media:

```js
const firstTrack = tracks[0];
```

The next example scans through all of the media's video tracks, activating the first video track that is in the user's preferred language (taken from a variable `userLanguage`).

```js
for (const track of tracks) {
  if (track.language === userLanguage) {
    track.selected = true;
    break;
  }
}
```

The [language](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack/language) is specified as a valid [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag), for example `"en-US"` for US English.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack)
