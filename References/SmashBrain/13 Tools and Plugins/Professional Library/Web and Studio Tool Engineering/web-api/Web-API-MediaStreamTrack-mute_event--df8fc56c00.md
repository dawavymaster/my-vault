---
title: 'MDN — MediaStreamTrack: mute event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/mute_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f47270fff5332f2983f7280eceff955cfd6484802ce1396ee07014ff4515a9e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — MediaStreamTrack: mute event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: enabled property](Web-API-MediaStreamTrack-enabled--c0f12ea2cb.md) · [MediaStreamTrack: unmute event](Web-API-MediaStreamTrack-unmute_event--eb29c31354.md) · [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/mute_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/mute_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/mute_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.MediaStreamTrack.mute_event`

## Reference text

The **`mute`** event is sent to a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) when the track's source is temporarily unable to provide media data.

When the track is once again able to produce media output, an [unmute](Web-API-MediaStreamTrack-unmute_event--eb29c31354.md) event is sent.

During the time between the `mute` event and the `unmute` event, the value of the track's [muted](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/muted) property is `true`.

> [!NOTE]
> The condition that most people think of as "muted" (that is, a user-toggled state of silencing a track) is actually managed using the [MediaStreamTrack.enabled](Web-API-MediaStreamTrack-enabled--c0f12ea2cb.md) property, for which there are no events.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("mute", (event) => { })

onmute = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

In this example, event handlers are established for the `mute` and [unmute](Web-API-MediaStreamTrack-unmute_event--eb29c31354.md) events in order to detect when the media is not flowing from the source for the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) referenced by `musicTrack`.

```js
musicTrack.addEventListener("mute", (event) => {
  const widget = document.getElementById("timeline-widget");
  widget.style.backgroundColor = "#aaaaaa";
});

musicTrack.addEventListener("unmute", (event) => {
  document.getElementById("timeline-widget").style.backgroundColor = "white";
});
```

With these event handlers in place, when the track `musicTrack` enters its [muted](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/muted) state, the element with the ID `timeline-widget` gets its background color changed to `#aaaaaa`. When the track exits the muted state—detected by the arrival of an `unmute` event—the background color is restored to white.

You can also use the `onmute` event handler property to set up a handler for this event; similarly, the [onunmute](Web-API-MediaStreamTrack-unmute_event--eb29c31354.md) event handler is available for setting up a handler for the `unmute` event. The following example shows this:

```js
musicTrack.onmute = (event) => {
  document.getElementById("timeline-widget").style.backgroundColor = "#aaaaaa";
};

musicTrack.onunmute = (event) => {
  document.getElementById("timeline-widget").style.backgroundColor = "white";
};
```

### Mute tracks through receivers

The following example shows how to mute tracks using receivers.

```js
// Peer 1 (Sender)
const transceivers = peer.getTransceivers();

const audioTrack = transceivers[0];
audioTrack.direction = "recvonly";

const videoTrack = transceivers[1];
videoTrack.direction = "recvonly";

// Peer 2 (Receiver)
audioTrack.addEventListener("mute", (event) => {
  // Do something in UI
});

videoTrack.addEventListener("mute", (event) => {
  // Do something in UI
});
```

`transceivers` is an array of [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) where you can find the audio or video track sent and received. For more information, see the [direction](Web-API-RTCRtpTransceiver-direction--d436d772fe.md) article.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/mute_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/mute_event)

## See also

- [unmute](Web-API-MediaStreamTrack-unmute_event--eb29c31354.md) event
- [direction](Web-API-RTCRtpTransceiver-direction--d436d772fe.md)
