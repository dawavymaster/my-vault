---
title: 'MDN — HTMLMediaElement: play() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68b111c6826b283d78b34001ac88291ba8b084bf3e6c09ac3507329fe67ccf9d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 595
---

# MDN — HTMLMediaElement: play() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [File](Web-API-File--8e419181af.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/play/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/play/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLMediaElement.play`

## Reference text

The [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md)
**`play()`** method attempts to begin playback of the media.
It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is resolved when playback has been
successfully started.

Failure to begin playback for any reason, such as
permission issues, result in the promise being rejected.

## Syntax

```js-nolint
play()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is resolved when playback has been started, or is
rejected if for any reason playback cannot be started.

> [!NOTE]
> Browsers released before 2019 may not return a value from
> `play()`.

### Exceptions

The promise's **rejection handler** is called with a [DOMException](Web-API-DOMException--e2b088cb9e.md) object
passed in as its sole input parameter (as opposed to a traditional exception being
thrown). Possible errors include:

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Provided if the user agent (browser) or operating system doesn't allow playback of media in the
    current context or situation. The browser may require the user to explicitly start
    media playback by clicking a "play" button, for example because of a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Provided if the media source (which may be specified as a [MediaStream](Web-API-MediaStream--61019d13ad.md),
    [MediaSource](Web-API-MediaSource--4eaee48aa6.md), [Blob](Web-API-Blob--ebae84163e.md), or [File](Web-API-File--8e419181af.md), for example)
    doesn't represent a supported media format.

Other exceptions may be reported, depending on browser implementation details, media
player implementation, and so forth.

## Usage notes

Although the term "autoplay" is usually thought of as referring to pages that
immediately begin playing media upon being loaded, web browsers' autoplay policies also
apply to any script-initiated playback of media, including calls to `play()`.

If the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) is configured not to allow automatic or
script-initiated playback of media, calling `play()` will cause the returned
promise to be immediately rejected with a `NotAllowedError`. Websites should
be prepared to handle this situation. For example, a site should not present a user
interface that assumes playback has begun automatically, but should instead update their
UI based on whether the returned promise is fulfilled or rejected. See the
[example](#examples) below for more information.

> [!NOTE]
> The `play()` method may cause the user to be asked
> to grant permission to play the media, resulting in a possible delay before the
> returned promise is resolved. Be sure your code doesn't expect an immediate response.

For even more in-depth information about autoplay and autoplay blocking, see our
article [Autoplay guide for media and Web Audio APIs](../web-media/Web-Media-Guides-Autoplay--d16546448c.md).

## Examples

### Confirming playback and handling states

This example demonstrates how to confirm that playback has begun and how to gracefully
handle blocked automatic playback.

When this example is executed, it begins by collecting references to the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element as well as the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) used to toggle playback on and off.
It then sets up an event handler for the [click](Web-API-Element-click_event--d744aafd10.md) event on the toggle button and attempts to automatically begin playback by calling the [`async`](../web-javascript/Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md) `playVideo()` function.

A helper function `toggleButton()` lets us define what should happen in the code when we pass it a boolean value representing the playing state (e.g., `toggleButton(true)`)
If playback is successful, the button text and its [`aria-label`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) changes to "Pause".
If playback fails, the button and `aria-label` shows "Play".
This ensures that the `playButton` matches the playback state by watching for the resolution or rejection of the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by `play()`:

```html live-sample___handling-states
<div class="video-box">
  <video
    id="video"
    width="480"
    loop
    src="/shared-assets/videos/flower.mp4"></video>
  <button type="button" id="play-button" aria-label="Play"></button>
</div>
```

```js live-sample___handling-states
let videoElem = document.getElementById("video");
let playButton = document.getElementById("play-button");

playButton.addEventListener("click", handlePlayButton);
playVideo();

function toggleButton(playing) {
  if (playing) {
    playButton.textContent = "Pause";
    playButton.setAttribute("aria-label", "Pause");
  } else {
    playButton.textContent = "Play";
    playButton.setAttribute("aria-label", "Play");
  }
}

async function playVideo() {
  try {
    await videoElem.play();
    toggleButton(true);
  } catch (err) {
    toggleButton(false);
  }
}

function handlePlayButton() {
  if (videoElem.paused) {
    playVideo();
  } else {
    videoElem.pause();
    toggleButton(false);
  }
}
```

```css hidden live-sample___handling-states
.video-box {
  position: relative;
}

#video {
  border: 2px solid black;
}

#play-button {
  position: absolute;
  top: 10px;
  left: 10px;
  padding: 8px 12px;
  background-color: black;
  color: white;
  border: none;
  cursor: pointer;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play)

## See also

- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
- Learning: [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md)
- [Autoplay guide for media and Web Audio APIs](../web-media/Web-Media-Guides-Autoplay--d16546448c.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
