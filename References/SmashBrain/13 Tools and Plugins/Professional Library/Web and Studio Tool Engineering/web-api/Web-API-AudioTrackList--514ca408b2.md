---
title: MDN — AudioTrackList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 38b8f3efae2a04a4771b1184c0b7160737c57f8f2d54306b7f7cf8bc05f607f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — AudioTrackList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) · [AudioTrackList: addtrack event](Web-API-AudioTrackList-addtrack_event--546625d418.md) · [AudioTrackList: getTrackById() method](Web-API-AudioTrackList-getTrackById--6a56eb838a.md) · [AudioTrackList: removetrack event](Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [HTMLMediaElement: audioTracks property](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotracklist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotracklist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioTrackList`

## Reference text

The **`AudioTrackList`** interface is used to represent a list of the audio tracks contained within a given HTML media element, with each track represented by a separate [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) object in the list.

Retrieve an instance of this object with [HTMLMediaElement.audioTracks](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md). The individual tracks can be accessed using array syntax.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList)

## Instance properties

_This interface also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [length](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/length) *[read-only]*
  - : The number of tracks in the list.

## Instance methods

_This interface also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [getTrackById()](Web-API-AudioTrackList-getTrackById--6a56eb838a.md)
  - : Returns the [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) found within the `AudioTrackList` whose [id](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/id) matches the specified string. If no match is found, `null` is returned.

## Events

- [`addtrack`](Web-API-AudioTrackList-addtrack_event--546625d418.md)
  - : Fired when a new audio track has been added to the media element.
- [`change`](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/change_event)
  - : Fired when a track has been enabled or disabled.
- [`removetrack`](Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md)
  - : Fired when a new audio track has been removed from the media element.

## Usage notes

In addition to being able to obtain direct access to the audio tracks present on a media element, `AudioTrackList` lets you set event handlers on the [addtrack](Web-API-AudioTrackList-addtrack_event--546625d418.md) and [removetrack](Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md) events, so that you can detect when tracks are added to or removed from the media element's stream. See the [addtrack](Web-API-AudioTrackList-addtrack_event--546625d418.md) and [removetrack](Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md) events for details and examples.

## Examples

### Getting a media element's audio track list

To get a media element's `AudioTrackList`, use its [audioTracks](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md) property.

```js
const audioTracks = document.querySelector("video").audioTracks;
```

### Monitoring track count changes

In this example, we have an app that displays information about the number of channels available. To keep it up to date, handlers for the [addtrack](Web-API-AudioTrackList-addtrack_event--546625d418.md) and [removetrack](Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md) events are set up.

```js
audioTracks.onaddtrack = updateTrackCount;
audioTracks.onremovetrack = updateTrackCount;

function updateTrackCount(event) {
  trackCount = audioTracks.length;
  drawTrackCountIndicator(trackCount);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList)
