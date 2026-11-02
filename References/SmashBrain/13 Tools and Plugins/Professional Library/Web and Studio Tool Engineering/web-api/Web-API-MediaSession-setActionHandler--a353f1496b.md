---
title: 'MDN — MediaSession: setActionHandler() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setActionHandler
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb455fe84114fa6b7aa15e49bde795e17d8d3c3af5d8b5438bb9284ef3523bfa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 900
---

# MDN — MediaSession: setActionHandler() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document Picture-in-Picture API](Web-API-Document_Picture-in-Picture_API--6777910169.md) · [MediaSession](Web-API-MediaSession--5062a79fa9.md) · [Picture-in-Picture API](Web-API-Picture-in-Picture_API--962b0300bc.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setActionHandler) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasession/setactionhandler/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasession/setactionhandler/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaSession.setActionHandler`

## Reference text

The **`setActionHandler()`** method of the [MediaSession](Web-API-MediaSession--5062a79fa9.md) interface sets a handler for a media session action.
These actions let a web app receive notifications when the user engages a device's built-in physical or onscreen media controls, such as play, stop, or seek buttons.

## Syntax

```js-nolint
setActionHandler(type, callback)
```

### Parameters

- `type`
  - : A string representing an action type to listen for. It will be one
    of the following:
    - `enterpictureinpicture`
      - : Open the media in a [Picture-in-picture](Web-API-Picture-in-Picture_API--962b0300bc.md) or [Document Picture-in-picture](Web-API-Document_Picture-in-Picture_API--6777910169.md) window.
    - `hangup`
      - : End a call.
    - `nextslide`
      - : Move to the next slide, when presenting a slide deck.
    - `nexttrack`
      - : Advance playback to the next track.
    - `pause`
      - : Pause playback of the media.
    - `play`
      - : Begin (or resume) playback of the media.
    - `previousslide`
      - : Move to the previous slide, when presenting a slide deck.
    - `previoustrack`
      - : Move back to the previous track.
    - `seekbackward`
      - : Seek backward through the media from the current position.
        The `seekOffset` property passed to the callback specifies the amount of time to seek backward.
    - `seekforward`
      - : Seek forward from the current position through the media.
        The `seekOffset` property passed to the callback specifies the amount of time to seek forward.
    - `seekto`
      - : Move the playback position to the specified time within the media.
        The time to move to is specified in the `seekTime` property passed to the callback.
        If you intend to perform multiple `seekto` operations in rapid succession, you can also specify the `fastSeek` property passed to the callback with a value of `true`.
        This lets the browser know it can take steps to optimize repeated operations, and is likely to result in improved performance.
    - `skipad`
      - : Skip past the currently playing advertisement or commercial.
        This action may or may not be available, depending on the platform and [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent), or may be disabled due to subscription level or other circumstances.
    - `stop`
      - : Halt playback entirely.
    - `togglecamera`
      - : Turn the user's active camera on or off.
    - `togglemicrophone`
      - : Mute or unmute the user's microphone.
    - `togglescreenshare`
      - : Turn the user's active screenshare on or off.
- `callback`
  - : A function to call when the specified action type is invoked. The callback should not return a value. The callback receives a dictionary containing the following properties:
    - `action`
      - : A string representing the action type. This property allows a single callback to handle multiple action types.
    - `enterPictureInPictureReason` *[optional]*
      - : This property will be available if the action is [`enterpictureinpicture`](#enterpictureinpicture).
        It is an enumerated value that indicates the reason why the browser triggered this action. Possible values are:
        - `contentoccluded`
          - : The page displaying the media has become occluded, for example, due to tab switching or minimization.
        - `useraction`
          - : The user has taken an explicit action to trigger picture-in-picture mode, such as selecting a "picture-in-picture" option from a context menu or the browser chrome.
        - `other`
          - : The reason for entering picture-in-picture mode is something not covered by the other values.
    - `fastSeek` *[optional]*
      - : A [`seekto`](#seekto) action may _optionally_ include this property, which is a Boolean value indicating whether or not to perform a "fast" seek.
        A "fast" seek is a seek being performed in a rapid sequence, such as when fast-forwarding or reversing through the media, rapidly skipping through it.
        This property can be used to indicate that you should use the shortest possible method to seek the media.
        `fastSeek` is not included on the final action in the seek sequence in this situation.
    - `seekOffset` *[optional]*
      - : If the `action` is either [`seekforward`](#seekforward) or [`seekbackward`](#seekbackward) and this property is present, it is a floating point value which indicates the number of seconds to move the play position forward or backward.
        If this property isn't present, those actions should choose a reasonable default distance to skip forward or backward (such as 7 or 10 seconds).
    - `seekTime` *[optional]*
      - : If the `action` is [`seekto`](#seekto), this property must be present and must be a floating-point value indicating the absolute time within the media to move the playback position to, where 0 indicates the beginning of the media. This property is not present for other action types.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

To remove a previously-established action handler, call `setActionHandler()` again, specifying `null` as the `callback`.

The action handler receives as input a single parameter: an object which provides both the action type (so the same function can handle multiple action types) and data needed in order to perform the action.

## Examples

### Setting up action handlers for a music player

This example creates a new media session and assigns action handlers (which don't do anything) to it.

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

The following example sets up two functions for playing and pausing, then uses them as callbacks with the relevant action handlers.

```js
const actionHandlers = [
  // play
  [
    "play",
    async () => {
      // play our audio
      await audioEl.play();
      // set playback state
      navigator.mediaSession.playbackState = "playing";
      // update our status element
      updateStatus(allMeta[index], "Action: play  |  Track is playing…");
    },
  ],
  [
    "pause",
    () => {
      // pause out audio
      audioEl.pause();
      // set playback state
      navigator.mediaSession.playbackState = "paused";
      // update our status element
      updateStatus(allMeta[index], "Action: pause  |  Track has been paused…");
    },
  ],
];

for (const [action, handler] of actionHandlers) {
  try {
    navigator.mediaSession.setActionHandler(action, handler);
  } catch (error) {
    console.log(`The media session action "${action}" is not supported yet.`);
  }
}
```

This example uses appropriate action handlers to allow seeking in either direction through the playing media.

```js
navigator.mediaSession.setActionHandler("seekbackward", (evt) => {
  // User clicked "Seek Backward" media notification icon.
  let skipTime = evt.seekOffset || 10; // Time to skip in seconds
  audio.currentTime = Math.max(audio.currentTime - skipTime, 0);
});

navigator.mediaSession.setActionHandler("seekforward", (evt) => {
  // User clicked "Seek Forward" media notification icon.
  let skipTime = evt.seekOffset || 10; // Time to skip in seconds
  audio.currentTime = Math.min(audio.currentTime + skipTime, audio.duration);
});
```

To remove a media action handler, assign it to null.

```js
navigator.mediaSession.setActionHandler("nexttrack", null);
```

### Supporting multiple actions in one handler function

You can also, if you prefer, use a single function to handle multiple action types, by checking the value of the `action` property:

```js
let skipTime = 7;

navigator.mediaSession.setActionHandler("seekforward", handleSeek);
navigator.mediaSession.setActionHandler("seekbackward", handleSeek);

function handleSeek(details) {
  switch (details.action) {
    case "seekforward":
      audio.currentTime = Math.min(
        audio.currentTime + skipTime,
        audio.duration,
      );
      break;
    case "seekbackward":
      audio.currentTime = Math.max(audio.currentTime - skipTime, 0);
      break;
  }
}
```

Here, the `handleSeek()` function handles both `seekbackward` and `seekforward` actions.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setActionHandler)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setActionHandler)
