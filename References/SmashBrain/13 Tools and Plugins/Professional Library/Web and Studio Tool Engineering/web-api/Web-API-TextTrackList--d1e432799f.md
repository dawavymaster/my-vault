---
title: MDN — TextTrackList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 185c130808b5a124e83c9e9cb95d080140e6a7e711b5c9aa81461054d1c61e97
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 340
---

# MDN — TextTrackList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: textTracks property](Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md) · [TextTrack](Web-API-TextTrack--1961cb5b31.md) · [`<track>` HTML embed text track element](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/texttracklist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/texttracklist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TextTrackList`

## Reference text

The **`TextTrackList`** interface is used to represent a list of the text tracks defined for the associated video or audio element, with each track represented by a separate [TextTrack](Web-API-TextTrack--1961cb5b31.md) object in the list.

Text tracks can be added to a media element declaratively using the [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) element or programmatically using the [HTMLMediaElement.addTextTrack()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/addTextTrack) method.

An instance of this object can be retrieved using the [textTracks](Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md) property of an [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) object.

For a given [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) object _media_, the individual tracks can be accessed using:

- `media.TextTracks[n]`, to get the n-th text track from the object's list of text tracks
- the [`media.textTracks.getTrackById()`](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/getTrackById) method

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList)

## Instance properties

_This interface also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [length](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/length) *[read-only]*
  - : The number of tracks in the list.

## Instance methods

_This interface also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [getTrackById()](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/getTrackById)
  - : Returns the [TextTrack](Web-API-TextTrack--1961cb5b31.md) found within the `TextTrackList` whose [id](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/id) matches the specified string. If no match is found, `null` is returned.

## Events

- [`addtrack`](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/addtrack_event)
  - : Fired when a new text track has been added to the media element.
    Also available via the `onaddtrack` property.
- [`change`](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/change_event)
  - : Fired when a text track has been made active or inactive.
    Also available via the `onchange` property.
- [`removetrack`](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/removetrack_event)
  - : Fired when a new text track has been removed from the media element.
    Also available via the `onremovetrack` property.

## Usage notes

In addition to being able to obtain direct access to the text tracks present on a media element, `TextTrackList` lets you set event handlers on the [addtrack](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/addtrack_event) and [removetrack](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/removetrack_event) events, so that you can detect when tracks are added to or removed from the media element's stream.

## Examples

### Getting a video element's text track list

To get a media element's `TextTrackList`, use its [textTracks](Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md) property.

```js
const textTracks = document.querySelector("video").textTracks;
```

### Monitoring track count changes

In this example, we have an app that displays information about the number of channels available. To keep it up to date, handlers for the [addtrack](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/addtrack_event) and [removetrack](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList/removetrack_event) events are set up.

```js
textTracks.onaddtrack = updateTrackCount;
textTracks.onremovetrack = updateTrackCount;

function updateTrackCount(event) {
  trackCount = textTracks.length;
  drawTrackCountIndicator(trackCount);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackList)
