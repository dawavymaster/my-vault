---
title: MDN — AudioSession
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioSession
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 887a58c45d5ac5b5deb9ec1d9dddddd376df333fe8ec7db1a74d0a61ef20117e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
upstream_status:
- experimental
---

# MDN — AudioSession

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioSession: state property](Web-API-AudioSession-state--88e1b00128.md) · [AudioSession: statechange event](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) · [AudioSession: type property](Web-API-AudioSession-type--d7169c500b.md) · [Audio Session API](Web-API-Audio_Session_API--ac8fdc4ba6.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiosession/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiosession/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioSession`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession)

The **`AudioSession`** interface of the [Audio Session API](Web-API-Audio_Session_API--ac8fdc4ba6.md) lets a web page declare the type of audio it is producing — for example music playback, a video call, or a short notification.
The platform uses the declared type to decide how the page's audio and audio from other applications and tabs should coexist — whether to pause, duck (lower the volume), or play in parallel.

The interface also provides the [state](Web-API-AudioSession-state--88e1b00128.md) property, which indicates if audio is actively playing on the page, is inactive, or has been interrupted, and the [statechange](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) event, which provides notification when the state changes.
While audible media is automatically paused/resumed by interruptions, state monitoring allows the configuration of behavior that is not automatically controlled.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession)

## Instance properties

- [AudioSession.type](Web-API-AudioSession-type--d7169c500b.md) *[experimental]*
  - : A string representing the type of the audio session. Possible values include `"auto"`, `"playback"`, `"transient"`, `"transient-solo"`, `"ambient"`, and `"play-and-record"`.
- [AudioSession.state](Web-API-AudioSession-state--88e1b00128.md) *[read-only]* *[experimental]*
  - : A string representing the current state of the audio session. Possible values are `"active"`, `"interrupted"`, and `"inactive"`.

## Events

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [statechange](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) *[experimental]*
  - : Fired when the [state](Web-API-AudioSession-state--88e1b00128.md) property changes.
    Also available through the [onstatechange](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) event handler property.

## Examples

### Basic usage

The following example sets the audio session type to `"playback"` before starting media playback (provided `AudioSession` is supported).
This signals that the page is playing media such as music or video.

```js
if ("audioSession" in navigator) {
  // Set the audio session type for media playback
  navigator.audioSession.type = "playback";
}

// Play some audio
audioElement.play();
```

### Setting up a video conferencing app

This example sets the audio session type to `"play-and-record"` for a video conferencing application.

First we use [Navigator.audioSession](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/audioSession) to signal that the page needs simultaneous playback and recording.
This may cause the system to route audio through the correct output (for example, earpiece instead of speaker on mobile devices) and prevent other applications' audio from interrupting the call.
Then we start playing the remote media and streaming our own video and audio.

```js
navigator.audioSession.type = "play-and-record";

// Start playing remote media
remoteVideo.srcObject = remoteMediaStream;
remoteVideo.play();

// Start capturing local media
const stream = await navigator.mediaDevices.getUserMedia({
  audio: true,
  video: true,
});
localVideo.srcObject = stream;
```

The following code listens for the [statechange](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) event.
If the session state is `"interrupted"` by the platform, for example due to an incoming phone call, the handler pauses unmuted local and remote video while the interruption lasts (the platform itself will pause and restart any elements that have an audible output).

```js
// Pause local playback and recording while the platform interrupts the call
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
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession)

## See also

- [Navigator.audioSession](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/audioSession)
- [Audio Session API](Web-API-Audio_Session_API--ac8fdc4ba6.md)
