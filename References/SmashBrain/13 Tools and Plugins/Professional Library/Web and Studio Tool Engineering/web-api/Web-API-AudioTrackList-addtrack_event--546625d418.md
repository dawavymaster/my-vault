---
title: 'MDN — AudioTrackList: addtrack event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/addtrack_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7de397af5c2214773ad36ac6dea02de6ad6014c2a9fa0c96d9f2441880955be4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
---

# MDN — AudioTrackList: addtrack event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) · [AudioTrackList: removetrack event](Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/addtrack_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotracklist/addtrack_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotracklist/addtrack_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.AudioTrackList.addtrack_event`

## Reference text

The `addtrack` event is fired when a track is added to an [`AudioTrackList`](Web-API-AudioTrackList--514ca408b2.md).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("addtrack", (event) => { })

onaddtrack = (event) => { }
```

## Event type

A [TrackEvent](Web-API-TrackEvent--51c1f0e289.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/addtrack_event)

## Description

### Trigger

The `addtrack` event is called whenever a new track is added to the media
element whose audio tracks are represented by the `AudioTrackList` object.
This happens when tracks are added to the element when the media is first attached to
the element; one `addtrack` event will occur for each audio track in the
media resource.

This event is not cancelable and does not bubble.

### Use cases

You can use this event to react to a new audio track becoming available. You may want to update your UI elements to allow for user selection of the new audio track, for example.

## Examples

Using `addEventListener()`:

```js
const videoElement = document.querySelector("video");

videoElement.audioTracks.addEventListener("addtrack", (event) => {
  console.log(`Audio track: ${event.track.label} added`);
});
```

Using the `onaddtrack` event handler property:

```js
const videoElement = document.querySelector("video");

videoElement.audioTracks.onaddtrack = (event) => {
  console.log(`Audio track: ${event.track.label} added`);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/addtrack_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/addtrack_event)

## See also

- Related events: [`removetrack`](Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md), [`change`](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrackList/change_event)
- This event on [`VideoTrackList`](Web-API-VideoTrackList--b7f71f800b.md) targets: [`addtrack`](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/addtrack_event)
- This event on [`MediaStream`](Web-API-MediaStream--61019d13ad.md) targets: [`addtrack`](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/addtrack_event)
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
