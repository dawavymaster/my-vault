---
title: MDN — TrackEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TrackEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8361275aedd1270133a62ab14da881db17e697a6a6715d625d98235aec9de406
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — TrackEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) · [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) · [Event](Web-API-Event--dafe6b375e.md) · [HTMLMediaElement: audioTracks property](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md) · [HTMLMediaElement: textTracks property](Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md) · [HTMLMediaElement: videoTracks property](Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TrackEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trackevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trackevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TrackEvent`

## Reference text

The **`TrackEvent`** interface of the [HTML DOM API](Web-API-HTML_DOM_API--7b98315e5a.md) is used for events which represent changes to a set of available tracks on an HTML media element; these events are `addtrack` and `removetrack`.

It's important not to confuse `TrackEvent` with the [RTCTrackEvent](Web-API-RTCTrackEvent--9ba1356c12.md) interface, which is used for tracks which are part of an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

Events based on `TrackEvent` are always sent to one of the media track list types:

- Events involving video tracks are always sent to the [VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md) found in [HTMLMediaElement.videoTracks](Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md)
- Events involving audio tracks are always sent to the [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) specified in [HTMLMediaElement.audioTracks](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md)
- Events affecting text tracks are sent to the [TextTrackList](Web-API-TextTrackList--d1e432799f.md) object indicated by [HTMLMediaElement.textTracks](Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TrackEvent)

## Constructor

- [TrackEvent()](https://developer.mozilla.org/en-US/docs/Web/API/TrackEvent/TrackEvent)
  - : Creates and initializes a new `TrackEvent` object with the event type specified, as well as optional additional properties.

## Instance properties

_`TrackEvent` is based on [Event](Web-API-Event--dafe6b375e.md), so properties of `Event` are also available on `TrackEvent` objects._

- [track](https://developer.mozilla.org/en-US/docs/Web/API/TrackEvent/track) *[read-only]*
  - : The DOM track object the event is in reference to. If not `null`, this is always an object of one of the media track types: [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md), [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md), or [TextTrack](Web-API-TextTrack--1961cb5b31.md).

## Instance methods

_`TrackEvent` has no methods of its own; however, it is based on [Event](Web-API-Event--dafe6b375e.md), so it provides the methods available on `Event` objects._

## Example

This example sets up a function, `handleTrackEvent()`, which is called for any `addtrack` or `removetrack` event on the first [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element found in the document.

```js
const videoElem = document.querySelector("video");

videoElem.videoTracks.addEventListener("addtrack", handleTrackEvent);
videoElem.videoTracks.addEventListener("removetrack", handleTrackEvent);
videoElem.audioTracks.addEventListener("addtrack", handleTrackEvent);
videoElem.audioTracks.addEventListener("removetrack", handleTrackEvent);
videoElem.textTracks.addEventListener("addtrack", handleTrackEvent);
videoElem.textTracks.addEventListener("removetrack", handleTrackEvent);

function handleTrackEvent(event) {
  let trackKind;

  if (event.target instanceof VideoTrackList) {
    trackKind = "video";
  } else if (event.target instanceof AudioTrackList) {
    trackKind = "audio";
  } else if (event.target instanceof TextTrackList) {
    trackKind = "text";
  } else {
    trackKind = "unknown";
  }

  switch (event.type) {
    case "addtrack":
      console.log(`Added a ${trackKind} track`);
      break;
    case "removetrack":
      console.log(`Removed a ${trackKind} track`);
      break;
  }
}
```

The event handler uses the JavaScript [`instanceof`](../web-javascript/Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) operator to determine which type of track the event occurred on, then outputs to console a message indicating what kind of track it is and whether it's being added to or removed from the element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TrackEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TrackEvent)
