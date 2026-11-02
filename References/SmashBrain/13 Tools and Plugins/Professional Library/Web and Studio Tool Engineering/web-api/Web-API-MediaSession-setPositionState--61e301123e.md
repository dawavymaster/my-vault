---
title: 'MDN — MediaSession: setPositionState() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setPositionState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cd6c1b8d43122c295257c4f54228ba6bd82513c34fb1bb7a8949548f5e28b59c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 303
---

# MDN — MediaSession: setPositionState() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaMetadata: MediaMetadata() constructor](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md) · [MediaSession](Web-API-MediaSession--5062a79fa9.md) · [Navigator: mediaSession property](Web-API-Navigator-mediaSession--e684534e1c.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setPositionState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasession/setpositionstate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasession/setpositionstate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaSession.setPositionState`

## Reference text

The **`setPositionState()`** method of the
[MediaSession](Web-API-MediaSession--5062a79fa9.md) interface is used to update the current
document's media playback position and speed for presentation by user's device in any
kind of interface that provides details about ongoing media. This can be
particularly useful if your code implements a player for type of media not directly
supported by the browser.

Call this method on the `navigator` object's
[mediaSession](Web-API-Navigator-mediaSession--e684534e1c.md) object.

## Syntax

```js-nolint
setPositionState()
setPositionState(stateDict)
```

### Parameters

- `stateDict` *[optional]*
  - : An object providing updated information about the playback position and speed
    of the document's ongoing media. If the object is empty, the existing playback
    state information is cleared. This object can contain the following
    parameters:
    - `duration` *[optional]*
      - : A floating-point value giving the total duration of the current media in seconds. This should always be a positive number, with positive infinity ([Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity)) indicating media without a defined end, such as a live stream.
    - `playbackRate` *[optional]*
      - : A floating-point value indicating the rate at which the media is being played, as a ratio relative to its normal playback speed. Thus, a value of 1 is playing at normal speed, 2 is playing at double speed, and so forth. Negative values indicate that the media is playing in reverse; -1 indicates playback at the normal speed but backward, -2 is double speed in reverse, and so on.
    - `position` *[optional]*
      - : A floating-point value indicating the last reported playback position of the media in seconds. This must always be a positive value.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : This error can occur in an array of circumstances:
    - The specified object's `duration` is missing, negative, or `null`.
    - Its `position` is either negative or greater than `duration`.
    - Its `playbackRate` is zero.

## Examples

Below is a function which updates the position state of the current
[MediaSession](Web-API-MediaSession--5062a79fa9.md) track.

```js
function updatePositionState() {
  navigator.mediaSession.setPositionState({
    duration: audioEl.duration,
    playbackRate: audioEl.playbackRate,
    position: audioEl.currentTime,
  });
}
```

We can use this function when updating [MediaMetadata](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md) and within callbacks for actions, such as below.

```js
navigator.mediaSession.setActionHandler("seekbackward", (details) => {
  // our time to skip
  const skipTime = details.seekOffset || 10;

  // set our position
  audioEl.currentTime = Math.max(audioEl.currentTime - skipTime, 0);
  updatePositionState();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setPositionState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSession/setPositionState)
