---
title: 'MDN — MediaStreamTrack: ended event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/ended_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe668ea5783a7af17dd50e8bc4f41295236a37fd6136e7ea6ef4513169a8b87c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — MediaStreamTrack: ended event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioScheduledSourceNode: ended event](Web-API-AudioScheduledSourceNode-ended_event--9062f5a326.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLMediaElement: ended event](Web-API-HTMLMediaElement-ended_event--ad97f45207.md) · [HTMLMediaElement: playing event](Web-API-HTMLMediaElement-playing_event--35065d55ac.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/ended_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/ended_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/ended_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.MediaStreamTrack.ended_event`

## Reference text

The **`ended`** event of the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) interface is fired when playback or streaming has stopped because the end of the media was reached or because no further data is available.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("ended", (event) => { })

onended = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Usage notes

`ended` events fire when the media stream track's source permanently stops sending data on the stream. There are various ways this can happen, including:

- There is no more data left to send.
- The user revoked the permissions needed for the data to be sent.
- The hardware generating the source data has been removed or ejected.
- A remote peer has permanently stopped sending data.
- The only case where the track ends but the `ended` event is not fired is when calling [MediaStreamTrack.stop](Web-API-MediaStreamTrack-stop--160999bce3.md).

Pausing media _does not_ generate an `ended` event.

## Examples

This example sets up an event handler for the `ended` event, which changes an on-screen icon to indicate that the track is no longer active.

```js
track.addEventListener("ended", () => {
  let statusElem = document.getElementById("status-icon");
  statusElem.src = "/images/stopped-icon.png";
});
```

You can also set up the event handler using the `onended` property:

```js
track.onended = () => {
  let statusElem = document.getElementById("status-icon");

  statusElem.src = "/images/stopped-icon.png";
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/ended_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/ended_event)

## See also

- The HTMLMediaElement [playing](Web-API-HTMLMediaElement-playing_event--35065d55ac.md) event
- The HTMLMediaElement [waiting](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waiting_event) event
- The HTMLMediaElement [seeking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeking_event) event
- [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)
- [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)
- The HTMLMediaElement [ended](Web-API-HTMLMediaElement-ended_event--ad97f45207.md) event
- The AudioScheduledSourceNode [ended](Web-API-AudioScheduledSourceNode-ended_event--9062f5a326.md) event
