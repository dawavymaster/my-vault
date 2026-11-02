---
title: MDN — MediaSession
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaSession
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68924e3c5ee8d4d8d7c8edc3b991cf1fc3567ce6519b4489b8d97a4bbc27c60b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 356
---

# MDN — MediaSession

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaMetadata: MediaMetadata() constructor](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md) · [MediaSession: setActionHandler() method](Web-API-MediaSession-setActionHandler--a353f1496b.md) · [MediaSession: setPositionState() method](Web-API-MediaSession-setPositionState--61e301123e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasession/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasession/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaSession`

## Reference text

The **`MediaSession`** interface of the [Media Session API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Session%20API) allows a web page to provide custom behaviors for standard media playback interactions, and to report metadata that can be sent by the user agent to the device or operating system for presentation in standardized user interface elements.

For example, a smartphone might have a standard panel in its lock screen that provides controls for media playback and information display. A browser on the device can use `MediaSession` to make browser playback controllable from that standard/global user interface.

## Instance properties

- [metadata](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/metadata)
  - : Returns an instance of [MediaMetadata](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md), which contains rich media metadata for display in a platform UI.
- [playbackState](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/playbackState)
  - : Indicates whether the current media session is playing. Valid values are `none`, `paused`, or `playing`.

## Instance methods

- [setActionHandler()](Web-API-MediaSession-setActionHandler--a353f1496b.md)
  - : Sets an action handler for a media session action, such as play or pause.
- [setCameraActive()](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setCameraActive)
  - : Indicates to the user agent whether the user's camera is considered to be active.
- [setMicrophoneActive()](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setMicrophoneActive)
  - : Indicates to the user agent whether the user's microphone is considered to be currently muted.
- [setPositionState()](Web-API-MediaSession-setPositionState--61e301123e.md)
  - : Sets the current playback position and speed of the media currently being presented.
- [setScreenshareActive()](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setScreenshareActive) *[experimental]*
  - : Indicates to the user agent the screenshare capture state desired by the page.

## Examples

### Setting up action handlers for a music player

The following example creates a new media session and assigns action handlers to it:

```js
if ("mediaSession" in navigator) {
  navigator.mediaSession.metadata = new MediaMetadata({
    title: "Unforgettable",
    artist: "Nat King Cole",
    album: "The Ultimate Collection (Remastered)",
    artwork: [
      {
        src: "https://dummyimage.com/96x96",
        sizes: "96x96",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/128x128",
        sizes: "128x128",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/192x192",
        sizes: "192x192",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/256x256",
        sizes: "256x256",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/384x384",
        sizes: "384x384",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/512x512",
        sizes: "512x512",
        type: "image/png",
      },
    ],
  });

  navigator.mediaSession.setActionHandler("play", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("pause", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("stop", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("seekbackward", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("seekforward", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("seekto", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("previoustrack", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("nexttrack", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("skipad", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("togglecamera", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("togglemicrophone", () => {
    /* Code excerpted. */
  });
  navigator.mediaSession.setActionHandler("hangup", () => {
    /* Code excerpted. */
  });
}
```

### Playing and pausing audio

The following example sets up two functions for playing and pausing, then uses them as callbacks with the relevant action handlers.

#### HTML

```html
<audio id="audio" controls src="/shared-assets/audio/guitar.mp3"></audio>
<p><output id="status">No media session action received yet.</output></p>
```

#### JavaScript

The action handlers update the output element when they run.

```js
const audioEl = document.getElementById("audio");
const statusEl = document.getElementById("status");

const actionHandlers = [
  [
    "play",
    async () => {
      // Play our audio; with a custom play handler, this doesn't happen
      // automatically
      try {
        await audioEl.play();
        statusEl.textContent = "Action: play | Track is playing…";
      } catch (error) {
        statusEl.textContent = `Unable to play audio: ${error.message}`;
      }
    },
  ],
  [
    "pause",
    () => {
      // Pause our audio
      audioEl.pause();
      statusEl.textContent = "Action: pause | Track has been paused…";
    },
  ],
];

for (const [action, handler] of actionHandlers) {
  try {
    navigator.mediaSession.setActionHandler(action, handler);
  } catch (error) {
    statusEl.textContent = `Unable to register the "${action}" action: ${error.message}`;
  }
}
```

#### Result

Start playback using the audio controls, then use your device's media keys or browser or operating system media controls to play or pause the audio. The available controls depend on your browser and device. The output element shows which media session action handler ran.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession)

### Using action handlers to control a slide presentation

The `"previousslide"` and `"nextslide"` action handlers can be used to handle moving forward and backward through a slide presentation, for example when the user puts their presentation into a [Picture-in-Picture](https://developer.mozilla.org/en-US/docs/Web/API/Picture-in-Picture%20API) window, and presses the browser-supplied controls for navigating through slides.

```js
try {
  navigator.mediaSession.setActionHandler("previousslide", () => {
    log('> User clicked "Previous Slide" icon.');
    if (slideNumber > 1) slideNumber--;
    updateSlide();
  });
} catch (error) {
  log('Warning! The "previousslide" media session action is not supported.');
}

try {
  navigator.mediaSession.setActionHandler("nextslide", () => {
    log('> User clicked "Next Slide" icon.');
    slideNumber++;
    updateSlide();
  });
} catch (error) {
  log('Warning! The "nextslide" media session action is not supported.');
}
```

See [Presenting Slides / Media Session Sample](https://googlechrome.github.io/samples/media-session/slides.html) for a working example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession)
