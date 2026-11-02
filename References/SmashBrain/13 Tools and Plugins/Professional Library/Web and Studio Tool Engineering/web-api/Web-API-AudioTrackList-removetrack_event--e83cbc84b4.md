---
title: 'MDN — AudioTrackList: removetrack event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/removetrack_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 59ddd3ae32096da4e854e8321e2657a3a09228e90a3434b66db79f5e06ae94a8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — AudioTrackList: removetrack event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) · [AudioTrackList: addtrack event](Web-API-AudioTrackList-addtrack_event--546625d418.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/removetrack_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotracklist/removetrack_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotracklist/removetrack_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.AudioTrackList.removetrack_event`

## Reference text

The `removetrack` event is fired when a track is removed from an [`AudioTrackList`](Web-API-AudioTrackList--514ca408b2.md).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("removetrack", (event) => { })

onremovetrack = (event) => { }
```

## Event type

A [TrackEvent](Web-API-TrackEvent--51c1f0e289.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/removetrack_event)

## Description

### Trigger

The `removetrack` event is called whenever a track is removed from the media
element whose audio tracks are represented by the `AudioTrackList` object.

This event is not cancelable and does not bubble.

### Use cases

You can use this event to react to a new audio track becoming unavailable. You may want to update your UI elements to disallow for user selection of the removed audio track, for example.

## Examples

Using `addEventListener()`:

```js
const videoElement = document.querySelector("video");

videoElement.audioTracks.addEventListener("removetrack", (event) => {
  console.log(`Audio track: ${event.track.label} removed`);
});
```

Using the `onremovetrack` event handler property:

```js
const videoElement = document.querySelector("video");

videoElement.audioTracks.onremovetrack = (event) => {
  console.log(`Audio track: ${event.track.label} removed`);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/removetrack_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/removetrack_event)

## See also

- Related events: [`addtrack`](Web-API-AudioTrackList-addtrack_event--546625d418.md), [`change`](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/change_event)
- This event on [`VideoTrackList`](Web-API-VideoTrackList--b7f71f800b.md) targets: [`removetrack`](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/removetrack_event)
- This event on [`MediaStream`](Web-API-MediaStream--61019d13ad.md) targets: [`removetrack`](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/removetrack_event)
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
