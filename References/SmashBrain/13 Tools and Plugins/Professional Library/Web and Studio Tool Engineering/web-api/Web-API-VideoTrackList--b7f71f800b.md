---
title: MDN — VideoTrackList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 10a73582842d35429df90ed576e6f16a16d23b245a3ac85d6ae9295691eb306d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
---

# MDN — VideoTrackList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [HTMLMediaElement: videoTracks property](Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md) · [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) · [Array.prototype.forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videotracklist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videotracklist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.VideoTrackList`

## Reference text

The **`VideoTrackList`** interface is used to represent a list of the video tracks contained within a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, with each track represented by a separate [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md) object in the list.

Retrieve an instance of this object with [HTMLMediaElement.videoTracks](Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md). The individual tracks can be accessed using array syntax or functions such as [forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md) for example.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList)

## Instance properties

_This interface also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [length](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/length) *[read-only]*
  - : The number of tracks in the list.
- [selectedIndex](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/selectedIndex) *[read-only]*
  - : The index of the currently selected track, if any, or `−1` otherwise.

## Instance methods

_This interface also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [getTrackById()](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/getTrackById)
  - : Returns the [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md) found within the `VideoTrackList` whose [id](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack/id) matches the specified string. If no match is found, `null` is returned.

## Events

- [addtrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/addtrack_event)
  - : Fired when a new video track has been added to the media element.
    Also available via the `onaddtrack` property.
- [change](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/change_event)
  - : Fired when a video track has been made active or inactive.
    Also available via the `onchange` property.
- [removetrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/removetrack_event)
  - : Fired when a new video track has been removed from the media element.
    Also available via the `onremovetrack` property.

## Usage notes

In addition to being able to obtain direct access to the video tracks present on a media element, `VideoTrackList` lets you set event handlers on the [addtrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/addtrack_event) and [removetrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/removetrack_event) events, so that you can detect when tracks are added to or removed from the media element's stream.

## Examples

### Getting a media element's video track list

To get a media element's `VideoTrackList`, use its [videoTracks](Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md) property.

```js
const videoTracks = document.querySelector("video").videoTracks;
```

### Monitoring track count changes

In this example, we have an app that displays information about the number of channels available. To keep it up to date, handlers for the [addtrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/addtrack_event) and [removetrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/removetrack_event) events are set up.

```js
videoTracks.onaddtrack = updateTrackCount;
videoTracks.onremovetrack = updateTrackCount;

function updateTrackCount(event) {
  trackCount = videoTracks.length;
  drawTrackCountIndicator(trackCount);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList)
