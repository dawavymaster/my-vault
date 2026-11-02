---
title: MDN — Web audio playbackRate explained
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Audio_and_video_delivery/WebAudio_playbackRate_explained
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8017958c9063d15abcc4b4f0e98966d539055047343c97ab8b3b14c02a42b5a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 297
---

# MDN — Web audio playbackRate explained

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: playbackRate property](../web-api/Web-API-HTMLMediaElement-playbackRate--4cc036f21f.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Audio_and_video_delivery/WebAudio_playbackRate_explained) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/media/guides/audio_and_video_delivery/webaudio_playbackrate_explained/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/media/guides/audio_and_video_delivery/webaudio_playbackrate_explained/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [playbackRate](../web-api/Web-API-HTMLMediaElement-playbackRate--4cc036f21f.md) property of the [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements allows us to change the speed, or rate, at which a piece of web audio or video is playing. This article explains `playbackRate` in detail.

## playbackRate basics

Let's starting by looking at a brief example of `playbackRate` usage:

```js
const audio = document.createElement("audio");
audio.setAttribute("src", "audio-file.mp3");
audio.playbackRate = 0.5;
```

Here we create an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element, and set its `src` to a file of our choice. Next we set `playbackRate` to 0.5, which represents half normal speed (the `playbackRate` is a multiplier applied to the original rate).

## A complete example

Let's create a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element first, and set up video and playback rate controls in HTML:

```html
<video id="myVideo" controls loop>
  <source src="/shared-assets/videos/flower.mp4" type="video/mp4" />
  <source src="/shared-assets/videos/flower.webm" type="video/webm" />
</video>

<form>
  <input id="pbr" type="range" value="1" min="0.5" max="4" step="0.1" />
  <p>Playback Rate <span id="currentPbr">1</span></p>
</form>
```

Some basic CSS:

```css
form {
  font-family: monospace;
}

video {
  width: 500px;
  aspect-ratio: 16 / 9;
}
```

And apply some JavaScript to it:

```js
const v = document.getElementById("myVideo");
const p = document.getElementById("pbr");
const c = document.getElementById("currentPbr");

p.addEventListener("input", () => {
  c.textContent = p.value;
  v.playbackRate = p.value;
});
```

Finally, we listen for the `input` event firing on the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element, allowing us to react to the playback rate control being changed.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Audio_and_video_delivery/WebAudio_playbackRate_explained)

## defaultPlaybackRate and ratechange

In addition to `playbackRate`, we also have a `defaultPlaybackRate` property available, which lets us set the default playback rate: the playback rate to which the media resets; for example, if we change the source of the video, or (in some browsers) when an `ended` event is generated.

So `defaultPlaybackRate` allows us to set the playback rate _before_ playing the media, while `playbackRate` allows us to change it during media playback.

There is also an event available called `ratechange`, which fires every time the `playbackRate` changes.

### Notes

- Most browsers stop playing audio outside `playbackRate` bounds of 0.5 and 4, leaving the video playing silently. For most applications, it's recommended that you limit the range to between 0.5 and 4.
- The pitch of the audio track does not change when `playBackRate` is altered.
- Negative values indicating the media should play in reverse is not currently supported by most browsers.

## See also

- [Hyperaudio's Playback Rate Test](https://hyperaud.io/lab/pbr-test/)
- [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md): interface which defines the [playbackRate](../web-api/Web-API-HTMLMediaElement-playbackRate--4cc036f21f.md) property.
