---
title: 'MDN — MediaStreamTrack: unmute event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/unmute_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bda3005d846a0775845ee56c1230cf495bf9a9bf4703dbf0840b991886f98727
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 261
---

# MDN — MediaStreamTrack: unmute event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: enabled property](Web-API-MediaStreamTrack-enabled--c0f12ea2cb.md) · [MediaStreamTrack: mute event](Web-API-MediaStreamTrack-mute_event--df8fc56c00.md) · [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/unmute_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/unmute_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/unmute_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.MediaStreamTrack.unmute_event`

## Reference text

The **`unmute`** event is sent to a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) when the track's source is once again able to provide media data after a period of not being able to do so.

This ends the [muted](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/muted) state that began with the [mute](Web-API-MediaStreamTrack-mute_event--df8fc56c00.md) event.

> [!NOTE]
> The condition that most people think of as "muted" (that is, a user-controllable way to silence a track) is actually managed using the [MediaStreamTrack.enabled](Web-API-MediaStreamTrack-enabled--c0f12ea2cb.md) property, for which there are no events.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("unmute", (event) => { })

onunmute = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

In this example, event handlers are established for the [mute](Web-API-MediaStreamTrack-mute_event--df8fc56c00.md) and `unmute` events in order to detect when the media is not flowing from the source for the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) stored in the variable `musicTrack`.

```js
musicTrack.addEventListener("mute", (event) => {
  const widget = document.getElementById("timeline-widget");
  widget.style.backgroundColor = "#aaaaaa";
});

musicTrack.addEventListener("unmute", (event) => {
  document.getElementById("timeline-widget").style.backgroundColor = "white";
});
```

With these event handlers in place, when the track `musicTrack` enters its [muted](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/muted) state, the element with the ID `timeline-widget` gets its background color changed to `#aaaaaa`. When the track exits the muted state—detected by the arrival of an `unmuted` event—the background color is restored to white.

You can also use the `onunmute` event handler property to set up a handler for this event; similarly, the [onmute](Web-API-MediaStreamTrack-mute_event--df8fc56c00.md) event handler is available for setting up a handler for the `mute` event. The following example shows this:

```js
musicTrack.onmute = (event) => {
  document.getElementById("timeline-widget").style.backgroundColor = "#aaaaaa";
};

musicTrack.onunmute = (event) => {
  document.getElementById("timeline-widget").style.backgroundColor = "white";
};
```

### Unmute tracks through receivers

The following example shows how to unmute tracks using receivers.

```js
// Peer 1 (Sender)
const transceivers = peer.getTransceivers();

const audioTrack = transceivers[0];
audioTrack.direction = "sendrecv";

const videoTrack = transceivers[1];
videoTrack.direction = "sendrecv";

// Peer 2 (Receiver)
audioTrack.addEventListener("unmute", (event) => {
  // Do something in UI
});

videoTrack.addEventListener("unmute", (event) => {
  // Do something in UI
});
```

`transceivers` is an array of [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) where you can find the audio or video track sent and received. For more information, see the [direction](Web-API-RTCRtpTransceiver-direction--d436d772fe.md) article.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/unmute_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/unmute_event)

## See also

- The [mute](Web-API-MediaStreamTrack-mute_event--df8fc56c00.md) event
