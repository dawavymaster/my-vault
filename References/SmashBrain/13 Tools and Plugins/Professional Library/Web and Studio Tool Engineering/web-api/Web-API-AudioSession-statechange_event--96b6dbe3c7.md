---
title: 'MDN — AudioSession: statechange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/statechange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea0d5659730a5d3918f1505ef34c23bd9e745d777cda4258b5cf129b3258dddf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
upstream_status:
- experimental
---

# MDN — AudioSession: statechange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioSession](Web-API-AudioSession--bffe9916dc.md) · [AudioSession: state property](Web-API-AudioSession-state--88e1b00128.md) · [Audio Session API](Web-API-Audio_Session_API--ac8fdc4ba6.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/statechange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiosession/statechange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiosession/statechange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.AudioSession.statechange_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/statechange_event)

A **`statechange`** event fires on an [AudioSession](Web-API-AudioSession--bffe9916dc.md) when its [state](Web-API-AudioSession-state--88e1b00128.md) property changes.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("statechange", (event) => { })

onstatechange = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Description

The `state` value changes in response to the page's own audio activity, becoming `"active"` when any audio source or sink in the page is active and `"inactive"` when all audio sources and sinks are stopped.
It can also change to `"interrupted"` in response to a platform-level event such as an incoming phone call or another application taking exclusive control of audio.

When the state changes to or from `"interrupted"`, the browser automatically pauses or resumes audible media elements, suspends or resumes `AudioContext`s, and mutes or unmutes microphone tracks belonging to the session.

The **`statechange`** event allows you to monitor for state changes and perform any operations that aren't handled automatically.
This includes whether or not to pause muted video, or continue to stream an outgoing [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md).

## Examples

### Handling an interruption in a video call

This example shows how code might handle a `statechange` event during a video call.

`remoteVideo` plays the audio from the other participant, so while it's audible the browser pauses and resumes it automatically.
If the user has muted the other participant, though, `remoteVideo` isn't audible and the browser leaves it alone.

`localVideo` shows the user's own camera preview (which is muted).
This and the outgoing microphone track must be paused, resumed, muted, and unmuted by the page itself if needed.

```js
navigator.audioSession.addEventListener("statechange", () => {
  const interrupted = navigator.audioSession.state === "interrupted";

  // remoteVideo is the audio/video from the remote end.
  // We pause it on interruption if it was muted (and hence not paused automatically)
  if (remoteVideo.muted) {
    if (interrupted) {
      remoteVideo.pause();
    } else {
      remoteVideo.play();
    }
  }

  // localVideo is the preview for the local user.
  // This is typically muted by default,
  // so the page must pause and resume it explicitly.
  if (interrupted) {
    localVideo.pause();
  } else {
    localVideo.play();
  }

  // Whether an outgoing track is enabled is always up to the page.
  microphoneTrack.enabled = !interrupted;

  // Control the display of a banner
  // ... and so on ...
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/statechange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/statechange_event)

## See also

- [AudioSession](Web-API-AudioSession--bffe9916dc.md)
- [AudioSession.state](Web-API-AudioSession-state--88e1b00128.md)
- [Audio Session API](Web-API-Audio_Session_API--ac8fdc4ba6.md)
