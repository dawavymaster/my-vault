---
title: 'MDN — AudioSession: state property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/state
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 43d78988df5b7ff80b8b3e22470c20167af03377d38defa79bb81b75313422d7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 385
upstream_status:
- experimental
---

# MDN — AudioSession: state property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioSession](Web-API-AudioSession--bffe9916dc.md) · [AudioSession: statechange event](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) · [Audio Session API](Web-API-Audio_Session_API--ac8fdc4ba6.md) · [HTMLMediaElement: play() method](Web-API-HTMLMediaElement-play--5fdbed9676.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/state) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiosession/state/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiosession/state/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioSession.state`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/state)

The **`state`** read-only property of the [AudioSession](Web-API-AudioSession--bffe9916dc.md) interface returns the current state of the audio session.

## Value

A string whose value is one of the following:

- `"active"`
  - : The audio session is currently playing sound, recording audio, or both.
- `"interrupted"`
  - : The audio session was active but has been temporarily suspended by the platform, for example because of an incoming phone call or another application taking exclusive control of audio. The session may return to `"active"` once the interruption ends.
- `"inactive"`
  - : The audio session is not playing or recording audio, and is not currently interrupted. This is the default state.

## Description

The platform updates the `state` in response to the page's own audio activity (starting or stopping playback or recording) and to platform-level events, such as another application taking exclusive control of audio or an incoming phone call.
The [statechange](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) event can be monitored for notifications when the value changes.

The property reflects the state of every audio source and sink that the page has created, including [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements, [AudioContext](Web-API-AudioContext--93abcf6983.md) instances, and microphone [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)s obtained with [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md).
The session becomes `"active"` when any of these is producing or capturing audible sound, and returns to `"inactive"` when all of them are stopped.
Starting or stopping an individual source doesn't otherwise change the reported state.

When the state becomes `"interrupted"`, because something else has taken exclusive control of audio, the browser automatically pauses playing media elements, suspends `AudioContext`s, and mutes microphone tracks that belong to the session.
It then automatically resumes them when the state returns to `"active"`.
Note that this only applies to elements that are producing audible output when the state is interrupted; a muted or silent element is never affected and must be explicitly paused or resumed if needed.
See the [statechange](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) event page for an example.

The value of `state` doesn't stop you calling [HTMLMediaElement.play()](Web-API-HTMLMediaElement-play--5fdbed9676.md) or other mechanisms to start audio, but such a call will likely fail if another app is still holding exclusive control of audio.
In this case the `state` stays `"inactive"` or `"interrupted"`, the method returns without error, but no sound may actually be produced.
You should instead wait for the [statechange](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) event to report that `state` has returned to `"active"` on its own.

## Examples

### Basic usage

```js
navigator.audioSession.addEventListener("statechange", () => {
  statusElement.textContent = `Audio session: ${navigator.audioSession.state}`;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/state)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/state)

## See also

- [AudioSession](Web-API-AudioSession--bffe9916dc.md)
- [statechange](Web-API-AudioSession-statechange_event--96b6dbe3c7.md) event
- [Audio Session API](Web-API-Audio_Session_API--ac8fdc4ba6.md)
