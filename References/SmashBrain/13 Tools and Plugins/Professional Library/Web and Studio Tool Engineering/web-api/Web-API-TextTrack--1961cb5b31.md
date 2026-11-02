---
title: MDN — TextTrack
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TextTrack
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f5763ec6f1183d260ea2a5605b8a4ef3ea4e4a4a4368ac1ba514bf78182358f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 544
---

# MDN — TextTrack

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) · [HTMLMediaElement: textTracks property](Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md) · [HTMLTrackElement](Web-API-HTMLTrackElement--37ddd98d59.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/texttrack/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/texttrack/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TextTrack`

## Reference text

The **`TextTrack`** interface of the [WebVTT API](Web-API-WebVTT_API--99a8487691.md) represents a text track associated with a media element.

An object of this type owns the list of [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) objects that will be displayed over the video at various points.

`TextTrack` objects can be added to a [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) or [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) element using the [HTMLMediaElement.addTextTrack()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/addTextTrack) method, which has the same effect as adding text tracks declaratively using [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) elements inside a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) or [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element.
The `TextTrack` objects are stored in a [TextTrackList](Web-API-TextTrackList--d1e432799f.md), which can be retrieved using the [HTMLMediaElement.textTracks](Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md) property.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack)

## Instance properties

_This interface also inherits properties from [EventTarget](Web-API-EventTarget--2559768534.md)._

- [TextTrack.activeCues](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/activeCues) *[read-only]*
  - : A [TextTrackCueList](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCueList) object listing the currently active set of text track cues. Track cues are active if the current playback position of the media is between the cues' start and end times. Thus, for displayed cues such as captions or subtitles, the active cues are currently being displayed.
- [TextTrack.cues](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/cues) *[read-only]*
  - : A [TextTrackCueList](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCueList) which contains all of the track's cues.
- [TextTrack.id](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/id) *[read-only]*
  - : A string which identifies the track, if it has one. If it doesn't have an ID, then this value is an empty string (`""`). If the `TextTrack` is associated with a [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) element, then the track's ID matches the element's ID.
- [TextTrack.inBandMetadataTrackDispatchType](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/inBandMetadataTrackDispatchType) *[read-only]*
  - : Returns a string which indicates the track's in-band metadata track dispatch type.
- [TextTrack.kind](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/kind) *[read-only]*
  - : Returns a string indicating what kind of text track the `TextTrack` describes. It must be one of the permitted values.
- [TextTrack.label](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/label) *[read-only]*
  - : A human-readable string which contains the text track's label, if one is present; otherwise, this is an empty string (`""`), in which case a custom label may need to be generated by your code using other attributes of the track, if the track's label needs to be exposed to the user.
- [TextTrack.language](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/language) *[read-only]*
  - : A string specifying the language in which the text track's contents is written. The value must be a valid [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag), for example `"en-US"` for United States English or `"pt-BR"` for Brazilian Portuguese.
- [TextTrack.mode](Web-API-TextTrack-mode--2c5fa15416.md)
  - : A string specifying the track's current mode, which must be one of the permitted values. Changing this property's value changes the track's current mode to match. The default is `disabled`, unless the [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) element's [`default`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) boolean attribute is set to `true` — in which case the default mode is `showing`.
- [sourceBuffer](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/sourceBuffer) *[read-only]*
  - : The [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) that created the track. Returns null if the track was not created by a [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) or the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) has been removed from the [MediaSource.sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) attribute of its parent media source.

## Instance methods

_This interface also inherits methods from [EventTarget](Web-API-EventTarget--2559768534.md)._

> [!NOTE]
> The [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md) interface is an abstract class used as the parent for other cue interfaces such as [VTTCue](Web-API-VTTCue--0e2a0fd6af.md). Therefore, when adding or removing a cue you will be passing in one of the cue types that inherit from `TextTrackCue`.

- [TextTrack.addCue()](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/addCue)
  - : Adds a cue (specified as a [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md) object) to the track's list of cues.
- [TextTrack.removeCue()](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/removeCue)
  - : Removes a cue (specified as a [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md) object) from the track's list of cues.

## Events

- [`cuechange`](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/cuechange_event)
  - : Fired when cues are entered and exited. A given text cue appears when the cue is entered and disappears when the cue is exited.
    Also available via the `oncuechange` property.

## Example

The following example adds a new `TextTrack` to a video, then sets it to display using [TextTrack.mode](Web-API-TextTrack-mode--2c5fa15416.md).

```js
let video = document.querySelector("video");
let track = video.addTextTrack("captions", "Captions", "en");
track.mode = "showing";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack)

## See also

- [WebVTT](Web-API-WebVTT_API--99a8487691.md)
- [TextTrackCueList](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCueList)
- [VTTCue](Web-API-VTTCue--0e2a0fd6af.md)
- [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md)
- [HTMLTrackElement](Web-API-HTMLTrackElement--37ddd98d59.md)
