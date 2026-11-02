---
title: 'MDN — AudioTrackList: getTrackById() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/getTrackById
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5827329063130b0f67bb40266dfb7481b360e8db8a8c3d5e4feda80205b83923
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
---

# MDN — AudioTrackList: getTrackById() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) · [AudioTrack: enabled property](Web-API-AudioTrack-enabled--0a4141b369.md) · [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) · [HTMLMediaElement: audioTracks property](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/getTrackById) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotracklist/gettrackbyid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotracklist/gettrackbyid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioTrackList.getTrackById`

## Reference text

The **[AudioTrackList](Web-API-AudioTrackList--514ca408b2.md)** method **`getTrackById()`** returns the first [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) object from the track list whose [id](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/id) matches the specified string.
This lets you find a specified track if you know its ID string.

## Syntax

```js-nolint
getTrackById(id)
```

### Parameters

- `id`
  - : A string indicating the ID of the track to locate within the track
    list.

### Return value

An [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) object indicating the first track found within the
`AudioTrackList` whose `id` matches the specified string. If no
match is found, this method returns `null`.

The tracks are searched in their natural order; that is, in the order defined by the
media resource itself, or, if the resource doesn't define an order, the relative order
in which the tracks are declared by the media resource.

## Examples

This example suggests a hypothetical game in which movies are used as cut-scenes or
other key set pieces within the game. Each movie has one audio track for each character,
as well as one for the music, sound effects, and so forth. This function allows the game
to disable a specific character's audio in order to adjust the movie's performance based
on occurrences within the game; if the character's dialog isn't relevant, it gets left
out. Obviously, that would require some clever graphic design to make work, but it's a
hypothetical game.

```js
function disableCharacter(videoElem, characterName) {
  videoElem.audioTracks.getTrackById(characterName).enabled = false;
}
```

This short function gets the [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) containing the video's audio
tracks using [HTMLMediaElement.audioTracks](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md), then calls
`getTrackById()` on it, specifying the character's name. The resulting
track's audio is then disabled by setting its [enabled](Web-API-AudioTrack-enabled--0a4141b369.md) flag to `false`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/getTrackById)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/getTrackById)
