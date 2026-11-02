---
title: 'MDN — AudioSession: type property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ee0ff5db465f1b26fb52d5940d273b6885acb820193cc938b66a20125af916e4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 276
upstream_status:
- experimental
---

# MDN — AudioSession: type property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioSession](Web-API-AudioSession--bffe9916dc.md) · [Audio Session API](Web-API-Audio_Session_API--ac8fdc4ba6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiosession/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiosession/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioSession.type`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/type)

The **`type`** property of the [AudioSession](Web-API-AudioSession--bffe9916dc.md) interface represents the type of the audio session.

The audio session type describes the general nature of a web page's audio output, allowing the platform to determine how web-based audio should interact with other audio playing on the device.

## Value

A string representing the audio session type. Possible values are:

- `"auto"`
  - : The default value. The user agent automatically chooses the audio session type based on the audio APIs used by the page, following a fixed priority order — see [`auto` type selection](Web-API-Audio_Session_API--ac8fdc4ba6.md) for details.
- `"playback"`
  - : Audio for media playback, such as video or music playback, podcasts, etc. This is an exclusive type that will pause other playback audio on the device, but may allow non-playback audio (such as notification sounds) to continue.
- `"transient"`
  - : Transient audio, such as notification sounds. This type usually plays on top of other audio and may cause it to duck (reduce in volume).
- `"transient-solo"`
  - : Transient solo audio, such as driving directions or voice prompts. This type pauses or mutes all other audio and plays exclusively. When the audio ends, previously playing audio may resume.
- `"ambient"`
  - : Ambient audio that can mix with other types of audio. This is useful when users want to mix audio from multiple pages or applications.
- `"play-and-record"`
  - : Audio for recording or real-time communication. This is appropriate when the microphone is being used or in video conferencing applications.

## Examples

### Setting the audio session type for media playback

```js
// Set the audio session type for music playback
navigator.audioSession.type = "playback";

// Play music
audioElement.play();
```

### Setting up a video conference call

```js
// Set up for video conferencing (both playback and recording)
navigator.audioSession.type = "play-and-record";

// Start video call
const stream = await navigator.mediaDevices.getUserMedia({
  audio: true,
  video: true,
});
localVideo.srcObject = stream;
```

### Using transient audio for notifications

```js
// Set transient type for a notification sound
navigator.audioSession.type = "transient";

// Play notification
notificationSound.play();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession/type)

## See also

- [AudioSession](Web-API-AudioSession--bffe9916dc.md)
- [Navigator.audioSession](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/audioSession)
- [Audio Session API](Web-API-Audio_Session_API--ac8fdc4ba6.md)
