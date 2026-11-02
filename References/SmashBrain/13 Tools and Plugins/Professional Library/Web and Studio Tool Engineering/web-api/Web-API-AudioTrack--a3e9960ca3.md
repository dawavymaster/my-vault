---
title: MDN — AudioTrack
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5d0b711ac9e84886e614fd55c6acb51044638cade1ff57ef2a8735754461dd0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 384
---

# MDN — AudioTrack

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrack: enabled property](Web-API-AudioTrack-enabled--0a4141b369.md) · [AudioTrack: kind property](Web-API-AudioTrack-kind--b88cab6b86.md) · [AudioTrack: language property](Web-API-AudioTrack-language--be521bb695.md) · [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) · [AudioTrackList: getTrackById() method](Web-API-AudioTrackList-getTrackById--6a56eb838a.md) · [HTMLMediaElement: audioTracks property](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotrack/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotrack/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioTrack`

## Reference text

The **`AudioTrack`** interface represents a single audio track from one of the HTML media elements, [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md).

The most common use for accessing an `AudioTrack` object is to toggle its [enabled](Web-API-AudioTrack-enabled--0a4141b369.md) property in order to mute and unmute the track.

## Instance properties

- [enabled](Web-API-AudioTrack-enabled--0a4141b369.md)
  - : A Boolean value which controls whether or not the audio track's sound is enabled. Setting this value to `false` mutes the track's audio.
- [id](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/id) *[read-only]*
  - : A string which uniquely identifies the track within the media. This ID can be used to locate a specific track within an audio track list by calling [AudioTrackList.getTrackById()](Web-API-AudioTrackList-getTrackById--6a56eb838a.md). The ID can also be used as the fragment part of the URL if the media supports seeking by media fragment per the [Media Fragments URI specification](https://www.w3.org/TR/media-frags/).
- [kind](Web-API-AudioTrack-kind--b88cab6b86.md) *[read-only]*
  - : A string specifying the category into which the track falls. For example, the main audio track would have a `kind` of `"main"`.
- [label](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/label) *[read-only]*
  - : A string providing a human-readable label for the track. For example, an audio commentary track for a movie might have a `label` of `"Commentary with director Christopher Nolan and actors Leonardo DiCaprio and Elliot Page."` This string is empty if no label is provided.
- [language](Web-API-AudioTrack-language--be521bb695.md) *[read-only]*
  - : A string specifying the audio track's primary language, or an empty string if unknown. The language is specified as a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag), such as `"en-US"` or `"pt-BR"`.
- [sourceBuffer](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/sourceBuffer) *[read-only]*
  - : The [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) that created the track. Returns null if the track was not created by a [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) or the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) has been removed from the [MediaSource.sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) attribute of its parent media source.

## Usage notes

To get an `AudioTrack` for a given media element, use the element's [audioTracks](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md) property, which returns an [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) object from which you can get the individual tracks contained in the media:

```js
const el = document.querySelector("video");
const tracks = el.audioTracks;
```

You can then access the media's individual tracks using either array syntax or functions such as [forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md).

This first example gets the first audio track on the media:

```js
const firstTrack = tracks[0];
```

The next example scans through all of the media's audio tracks, enabling any that are in the user's preferred language (taken from a variable `userLanguage`) and disabling any others.

```js
tracks.forEach((track) => {
  track.enabled = track.language === userLanguage;
});
```

The [language](Web-API-AudioTrack-language--be521bb695.md) is specified as a valid [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag), for example `"en-US"` for US English.

## Example

See [`AudioTrack.label`](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/label#examples) for an example that shows how to get an array of track kinds and labels for a specified media element, filtered by kind.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack)
