---
title: MDN — Video and audio APIs
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Video_and_audio_APIs
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e938d017ac348d376630b6cd255c3e9da8facc10b86d3fd2a66fb09a8e67a9c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3144
---

# MDN — Video and audio APIs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Dynamic scripting with JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md) · [DOM scripting introduction](Learn_web_development-Core-Scripting-DOM_scripting--28be5615e0.md) · [Making network requests with JavaScript](Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md) · [JavaScript object basics](Learn_web_development-Core-Scripting-Object_basics--7562cec689.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [HTML video and audio](Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Video_and_audio_APIs) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/client-side_apis/video_and_audio_apis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/client-side_apis/video_and_audio_apis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Extensions/Client-side_APIs/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Video_and_audio_APIs)

HTML comes with elements for embedding rich media in documents — [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) — which in turn come with their own APIs for controlling playback, seeking, etc. This article shows you how to do common tasks such as creating custom playback controls.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        Familiarity with <a href="Learn_web_development-Core-Structuring_content--5f44fc4322.md">HTML</a>, <a href="Learn_web_development-Core-Styling_basics--fe237d2fbc.md">CSS</a>, and <a href="Learn_web_development-Core-Scripting--fd7e44438f.md">JavaScript</a>, especially <a href="Learn_web_development-Core-Scripting-Object_basics--7562cec689.md">JavaScript object basics</a> and core API coverage such as <a href="Learn_web_development-Core-Scripting-DOM_scripting--28be5615e0.md">DOM scripting</a> and <a href="Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md">Network requests</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>
        <ul>
          <li>What codecs are, and the different video and audio formats.</li>
          <li>Understand key functionality associated with audio and video — play, pause, stop, seeking backward and forward, duration, and current time.</li>
          <li>Using the <code>HTMLMediaElement</code> API to build a basic custom media player, for better accessibility or more consistency across browsers.</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## HTML video and audio

The [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements allow us to embed video and audio into web pages. As we showed in [HTML video and audio](Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md), a typical implementation looks like this:

```html
<video controls>
  <source src="rabbit320.mp4" type="video/mp4" />
  <source src="rabbit320.webm" type="video/webm" />
  <p>
    Your browser doesn't support HTML video. Here is a
    <a href="rabbit320.mp4">link to the video</a> instead.
  </p>
</video>
```

This creates a video player inside the browser like so:

```html hidden live-sample___multiple-formats
<h1>Below is a video that will play in all modern browsers</h1>

<video controls>
  <source
    src="https://mdn.github.io/learning-area/html/multimedia-and-embedding/video-and-audio-content/rabbit320.mp4"
    type="video/mp4" />
  <source
    src="https://mdn.github.io/learning-area/html/multimedia-and-embedding/video-and-audio-content/rabbit320.webm"
    type="video/webm" />
</video>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Video_and_audio_APIs)

You can review what all the HTML features do in the article linked above; for our purposes here, the most interesting attribute is [`controls`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), which enables the default set of playback controls. If you don't specify this, you get no playback controls:

```html hidden live-sample___multiple-formats-no-controls
<h1>Below is a video that will play in all modern browsers</h1>

<video>
  <source
    src="https://mdn.github.io/learning-area/html/multimedia-and-embedding/video-and-audio-content/rabbit320.mp4"
    type="video/mp4" />
  <source
    src="https://mdn.github.io/learning-area/html/multimedia-and-embedding/video-and-audio-content/rabbit320.webm"
    type="video/webm" />
</video>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Video_and_audio_APIs)

This is not as immediately useful for video playback, but it does have advantages. One big issue with the native browser controls is that they are different in each browser — not very good for cross-browser support! Another big issue is that the native controls in most browsers aren't very keyboard-accessible.

You can solve both these problems by hiding the native controls (by removing the `controls` attribute), and programming your own with HTML, CSS, and JavaScript. In the next section, we'll look at the basic tools we have available to do this.

## The HTMLMediaElement API

Part of the HTML spec, the [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) API provides features to allow you to control video and audio players programmatically — for example [HTMLMediaElement.play()](../web-api/Web-API-HTMLMediaElement-play--5fdbed9676.md), [HTMLMediaElement.pause()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/pause), etc. This interface is available to both [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements, as the features you'll want to implement are nearly identical. Let's go through an example, adding features as we go.

Our finished example will look (and function) something like the following:

```html hidden live-sample___custom-video-player
<div class="player">
  <video controls>
    <source src="/shared-assets/videos/sintel-short.mp4" type="video/mp4" />
    <source src="/shared-assets/videos/sintel-short.webm" type="video/webm" />
  </video>
  <div class="controls">
    <button class="play" data-icon="P" aria-label="play pause toggle"></button>
    <button class="stop" data-icon="S" aria-label="stop"></button>
    <div class="timer">
      <div></div>
      <span>00:00</span>
    </div>
    <button class="rwd" data-icon="B" aria-label="rewind"></button>
    <button class="fwd" data-icon="F" aria-label="fast forward"></button>
  </div>
</div>
<p>
  Sintel &copy; copyright Blender Foundation |
  <a href="https://studio.blender.org/films/sintel/"
    >studio.blender.org/films/sintel/</a
  >.
</p>
```

```css hidden live-sample___custom-video-player
body {
  overflow: hidden;
}

@font-face {
  font-family: "HeydingsControlsRegular";
  src: url("https://mdn.github.io/learning-area/javascript/apis/video-audio/finished/fonts/heydings_controls-webfont.woff")
    format("woff");
  font-weight: normal;
  font-style: normal;
}

video {
  border: 1px solid black;
}

p {
  position: absolute;
  top: 310px;
}

.player {
  position: absolute;
}

.controls {
  visibility: hidden;
  opacity: 0.5;
  width: 400px;
  border-radius: 10px;
  position: absolute;
  bottom: 20px;
  left: 50%;
  margin-left: -200px;
  background-color: black;
  box-shadow: 3px 3px 5px black;
  transition: 1s all;
  display: flex;
}

.player:hover .controls,
.player:focus-within .controls {
  opacity: 1;
}

button,
.controls {
  background: linear-gradient(to bottom, #222222, #666666);
}

button::before {
  font-family: "HeydingsControlsRegular";
  font-size: 20px;
  position: relative;
  content: attr(data-icon);
  color: #aaaaaa;
  text-shadow: 1px 1px 0px black;
}

.play::before {
  font-size: 22px;
}

button,
.timer {
  height: 38px;
  line-height: 19px;
  box-shadow: inset 0 -5px 25px #0000004d;
  border-right: 1px solid #333333;
}

button {
  position: relative;
  border: 0;
  flex: 1;
  outline: none;
}

.play {
  border-radius: 10px 0 0 10px;
}

.fwd {
  border-radius: 0 10px 10px 0;
}

.timer {
  line-height: 38px;
  font-size: 10px;
  font-family: monospace;
  text-shadow: 1px 1px 0px black;
  color: white;
  flex: 5;
  position: relative;
}

.timer div {
  position: absolute;
  background-color: rgb(255 255 255 / 20%);
  left: 0;
  top: 0;
  width: 0;
  height: 38px;
  z-index: 2;
}

.timer span {
  position: absolute;
  z-index: 3;
  left: 19px;
}

button:hover,
button:focus {
  box-shadow: inset 1px 1px 2px black;
}

button:active {
  box-shadow: inset 3px 3px 2px black;
}

.active::before {
  color: red;
}
```

```js hidden live-sample___custom-video-player
const media = document.querySelector("video");
const controls = document.querySelector(".controls");

const play = document.querySelector(".play");
const stop = document.querySelector(".stop");
const rwd = document.querySelector(".rwd");
const fwd = document.querySelector(".fwd");

const timerWrapper = document.querySelector(".timer");
const timer = document.querySelector(".timer span");
const timerBar = document.querySelector(".timer div");

media.removeAttribute("controls");
controls.style.visibility = "visible";

play.addEventListener("click", playPauseMedia);
stop.addEventListener("click", stopMedia);
media.addEventListener("ended", stopMedia);
rwd.addEventListener("click", mediaBackward);
fwd.addEventListener("click", mediaForward);
media.addEventListener("timeupdate", setTime);

let intervalFwd;
let intervalRwd;

function playPauseMedia() {
  rwd.classList.remove("active");
  fwd.classList.remove("active");
  clearInterval(intervalRwd);
  clearInterval(intervalFwd);
  if (media.paused) {
    play.setAttribute("data-icon", "u");
    media.play();
  } else {
    play.setAttribute("data-icon", "P");
    media.pause();
  }
}

function stopMedia() {
  rwd.classList.remove("active");
  fwd.classList.remove("active");
  media.pause();
  media.currentTime = 0;
  clearInterval(intervalRwd);
  clearInterval(intervalFwd);
  play.setAttribute("data-icon", "P");
}

function mediaBackward() {
  clearInterval(intervalFwd);
  fwd.classList.remove("active");

  if (rwd.classList.contains("active")) {
    rwd.classList.remove("active");
    clearInterval(intervalRwd);
    media.play();
  } else {
    rwd.classList.add("active");
    media.pause();
    intervalRwd = setInterval(windBackward, 200);
  }
}

function mediaForward() {
  clearInterval(intervalRwd);
  rwd.classList.remove("active");

  if (fwd.classList.contains("active")) {
    fwd.classList.remove("active");
    clearInterval(intervalFwd);
    media.play();
  } else {
    fwd.classList.add("active");
    media.pause();
    intervalFwd = setInterval(windForward, 200);
  }
}

function windBackward() {
  if (media.currentTime <= 3) {
    rwd.classList.remove("active");
    clearInterval(intervalRwd);
    stopMedia();
  } else {
    media.currentTime -= 3;
  }
}

function windForward() {
  if (media.currentTime >= media.duration - 3) {
    fwd.classList.remove("active");
    clearInterval(intervalFwd);
    stopMedia();
  } else {
    media.currentTime += 3;
  }
}

function setTime() {
  const minutes = Math.floor(media.currentTime / 60);
  const seconds = Math.floor(media.currentTime - minutes * 60);

  const minuteValue = minutes.toString().padStart(2, "0");
  const secondValue = seconds.toString().padStart(2, "0");

  const mediaTime = `${minuteValue}:${secondValue}`;
  timer.textContent = mediaTime;

  const barLength =
    timerWrapper.clientWidth * (media.currentTime / media.duration);
  timerBar.style.width = `${barLength}px`;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Video_and_audio_APIs)

### Getting started

To get started with this example, follow these steps:

1. Create a new directory on your hard drive called `custom-video-player`.
2. Create a new file inside it called `index.html` and fill it with the following content:
   ```html
   <!doctype html>
   <html lang="en-gb">
     <head>
       <meta charset="utf-8" />
       <meta name="viewport" content="width=device-width, initial-scale=1" />
       <title>Video player example</title>
       <link rel="stylesheet" type="text/css" href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Video_and_audio_APIs/style.css" />
     </head>
     <body>
       <div class="player">
         <video controls>
           <source
             src="https://developer.mozilla.org/shared-assets/videos/sintel-short.mp4"
             type="video/mp4" />
           <source
             src="https://developer.mozilla.org/shared-assets/videos/sintel-short.webm"
             type="video/webm" />
         </video>
         <div class="controls">
           <button
             class="play"
             data-icon="P"
             aria-label="play pause toggle"></button>
           <button class="stop" data-icon="S" aria-label="stop"></button>
           <div class="timer">
             <div></div>
             <span>00:00</span>
           </div>
           <button class="rwd" data-icon="B" aria-label="rewind"></button>
           <button class="fwd" data-icon="F" aria-label="fast forward"></button>
         </div>
       </div>
       <p>
         Sintel &copy; copyright Blender Foundation |
         <a href="https://studio.blender.org/films/sintel/"
           >studio.blender.org/films/sintel/</a
         >.
       </p>
       [Embedded interactive content — see upstream page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Video_and_audio_APIs)
     </body>
   </html>
   ```
3. Create another new file inside it called `style.css`, and fill it with the following content:

   ```css
   @font-face {
     font-family: "HeydingsControlsRegular";
     src: url("https://mdn.github.io/learning-area/javascript/apis/video-audio/finished/fonts/heydings_controls-webfont.woff")
       format("woff");
     font-weight: normal;
     font-style: normal;
   }

   video {
     border: 1px solid black;
   }

   p {
     position: absolute;
     top: 310px;
   }

   .player {
     position: absolute;
   }

   .controls {
     visibility: hidden;
     opacity: 0.5;
     width: 400px;
     border-radius: 10px;
     position: absolute;
     bottom: 20px;
     left: 50%;
     margin-left: -200px;
     background-color: black;
     box-shadow: 3px 3px 5px black;
     transition: 1s all;
     display: flex;
   }

   .player:hover .controls,
   .player:focus-within .controls {
     opacity: 1;
   }

   button,
   .controls {
     background: linear-gradient(to bottom, #222222, #666666);
   }

   button::before {
     font-family: "HeydingsControlsRegular";
     font-size: 20px;
     position: relative;
     content: attr(data-icon);
     color: #aaaaaa;
     text-shadow: 1px 1px 0px black;
   }

   .play::before {
     font-size: 22px;
   }

   button,
   .timer {
     height: 38px;
     line-height: 19px;
     box-shadow: inset 0 -5px 25px #0000004d;
     border-right: 1px solid #333333;
   }

   button {
     position: relative;
     border: 0;
     flex: 1;
     outline: none;
   }

   .play {
     border-radius: 10px 0 0 10px;
   }

   .fwd {
     border-radius: 0 10px 10px 0;
   }

   .timer {
     line-height: 38px;
     font-size: 10px;
     font-family: monospace;
     text-shadow: 1px 1px 0px black;
     color: white;
     flex: 5;
     position: relative;
   }

   .timer div {
     position: absolute;
     background-color: rgb(255 255 255 / 20%);
     left: 0;
     top: 0;
     width: 0;
     height: 38px;
     z-index: 2;
   }

   .timer span {
     position: absolute;
     z-index: 3;
     left: 19px;
   }

   button:hover,
   button:focus {
     box-shadow: inset 1px 1px 2px black;
   }

   button:active {
     box-shadow: inset 3px 3px 2px black;
   }

   .active::before {
     color: red;
   }
   ```

4. Create another new file in the directory called `custom-player.js`. Leave it blank for now.

At this point, if you load the HTML you should see a perfectly normal HTML video player, with the native controls rendered.

#### Exploring the HTML

Open the HTML index file. You'll see a number of features; the HTML is dominated by the video player and its controls:

- The whole player is wrapped in a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element, so it can all be styled as one unit if needed.
- The [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element contains two [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements so that different formats can be loaded depending on the browser viewing the site.
- The controls HTML is probably the most interesting:
  - We have four [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)s — play/pause, stop, rewind, and fast forward.
  - Each `<button>` has a `class` name, a `data-icon` attribute for defining what icon should be shown on each button (we'll show how this works in the below section), and an `aria-label` attribute to provide an understandable description of each button, since we're not providing a human-readable label inside the tags. The contents of `aria-label` attributes are read out by screen readers when their users focus on the elements that contain them.
  - There is also a timer [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), which will report the elapsed time when the video is playing. Just for fun, we are providing two reporting mechanisms — a [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) containing the elapsed time in minutes and seconds, and an extra `<div>` that we will use to create a horizontal indicator bar that gets longer as the time elapses.

#### Exploring the CSS

Now open the CSS file and have a look inside. The CSS for the example is not too complicated, but we'll highlight the most interesting bits here. First of all, notice the `.controls` styling:

```css
.controls {
  visibility: hidden;
  opacity: 0.5;
  width: 400px;
  border-radius: 10px;
  position: absolute;
  bottom: 20px;
  left: 50%;
  margin-left: -200px;
  background-color: black;
  box-shadow: 3px 3px 5px black;
  transition: 1s all;
  display: flex;
}

.player:hover .controls,
.player:focus-within .controls {
  opacity: 1;
}
```

- We start off with the [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md) of the custom controls set to `hidden`. In our JavaScript later on, we will set the controls to `visible`, and remove the `controls` attribute from the `<video>` element. This is so that, if the JavaScript doesn't load for some reason, users can still use the video with the native controls.
- We give the controls an [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) of `0.5` by default, so that they are less distracting when you are trying to watch the video. Only when you are hovering/focusing over the player do the controls appear at full opacity.
- We lay out the buttons inside the control bar using flexbox ([display](https://developer.mozilla.org/en-US/docs/Web/CSS/display): flex), to make things easier.

Next, let's look at our button icons:

```css
@font-face {
  font-family: "HeydingsControlsRegular";
  src: url("https://mdn.github.io/learning-area/javascript/apis/video-audio/finished/fonts/heydings_controls-webfont.woff")
    format("woff");
  font-weight: normal;
  font-style: normal;
}

button::before {
  font-family: "HeydingsControlsRegular";
  font-size: 20px;
  position: relative;
  content: attr(data-icon);
  color: #aaaaaa;
  text-shadow: 1px 1px 0px black;
}
```

First of all, at the top of the CSS we use a [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) block to import a custom web font. This is an icon font — all the characters of the alphabet equate to common icons you might want to use in an application.

Next, we use generated content to display an icon on each button:

- We use the [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md) selector to display the content before each [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element.
- We use the [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) property to set the content to be displayed in each case to be equal to the contents of the [`data-icon`](../web-html/Web-HTML-How_to-Use_data_attributes--03342fb2f0.md) attribute. In the case of our play button, `data-icon` contains a capital "P".
- We apply the custom web font to our buttons using [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family). In this font, "P" is actually a "play" icon, so therefore the play button has a "play" icon displayed on it.

Icon fonts are cool for many reasons — cutting down on HTTP requests because you don't need to download those icons as image files, great scalability, and the fact that you can use text properties to style them — like [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and [text-shadow](../web-css/Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md).

Last but not least, let's look at the CSS for the timer:

```css
.timer {
  line-height: 38px;
  font-size: 10px;
  font-family: monospace;
  text-shadow: 1px 1px 0px black;
  color: white;
  flex: 5;
  position: relative;
}

.timer div {
  position: absolute;
  background-color: rgb(255 255 255 / 20%);
  left: 0;
  top: 0;
  width: 0;
  height: 38px;
  z-index: 2;
}

.timer span {
  position: absolute;
  z-index: 3;
  left: 19px;
}
```

- We set the outer `.timer` element to have `flex: 5`, so it takes up most of the width of the controls bar. We also give it [position: relative](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md), so that we can position elements inside it conveniently according to its boundaries, and not the boundaries of the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element.
- The inner `<div>` is absolutely positioned to sit directly on top of the outer `<div>`. It is also given an initial width of 0, so you can't see it at all. As the video plays, the width will be increased via JavaScript as the video elapses.
- The `<span>` is also absolutely positioned to sit near the left-hand side of the timer bar.
- We also give our inner `<div>` and `<span>` the right amount of [z-index](../web-css/Web-CSS-Reference-Properties-z-index--251e9b18fb.md) so that the timer will be displayed on top, and the inner `<div>` below that. This way, we make sure we can see all the information — one box is not obscuring another.

### Implementing the JavaScript

We've got a fairly complete HTML and CSS interface already; now we just need to wire up all the buttons to get the controls working.

1. At the top of the `custom-player.js` file, insert the following code:

   ```js
   const media = document.querySelector("video");
   const controls = document.querySelector(".controls");

   const play = document.querySelector(".play");
   const stop = document.querySelector(".stop");
   const rwd = document.querySelector(".rwd");
   const fwd = document.querySelector(".fwd");

   const timerWrapper = document.querySelector(".timer");
   const timer = document.querySelector(".timer span");
   const timerBar = document.querySelector(".timer div");
   ```

   Here we are creating constants to hold references to all the objects we want to manipulate. We have three groups:
   - The `<video>` element, and the controls bar.
   - The play/pause, stop, rewind, and fast forward buttons.
   - The outer timer wrapper `<div>`, the digital timer readout `<span>`, and the inner `<div>` that gets wider as the time elapses.

2. Next, insert the following at the bottom of your code:

   ```js
   media.removeAttribute("controls");
   controls.style.visibility = "visible";
   ```

   These two lines remove the default browser controls from the video, and make the custom controls visible.

#### Playing and pausing the video

Let's implement probably the most important control — the play/pause button.

1. First of all, add the following to the bottom of your code, so that the `playPauseMedia()` function is invoked when the play button is clicked:

   ```js
   play.addEventListener("click", playPauseMedia);
   ```

2. Now to define `playPauseMedia()` — add the following, again at the bottom of your code:

   ```js
   function playPauseMedia() {
     if (media.paused) {
       play.setAttribute("data-icon", "u");
       media.play();
     } else {
       play.setAttribute("data-icon", "P");
       media.pause();
     }
   }
   ```

   Here we use an [`if`](../web-javascript/Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md) statement to check whether the video is paused. The [HTMLMediaElement.paused](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/paused) property returns true if the media is paused, which is any time the video is not playing, including when it is set at 0 duration after it first loads. If it is paused, we set the `data-icon` attribute value on the play button to "u", which is a "paused" icon, and invoke the [HTMLMediaElement.play()](../web-api/Web-API-HTMLMediaElement-play--5fdbed9676.md) method to play the media.

   On the second click, the button will be toggled back again — the "play" icon will be shown again, and the video will be paused with [HTMLMediaElement.pause()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/pause).

#### Stopping the video

1. Next, let's add functionality to handle stopping the video. Add the following [`addEventListener()`](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) lines below the previous one you added:

   ```js
   stop.addEventListener("click", stopMedia);
   media.addEventListener("ended", stopMedia);
   ```

   The [click](../web-api/Web-API-Element-click_event--d744aafd10.md) event is obvious — we want to stop the video by running our `stopMedia()` function when the stop button is clicked. We do however also want to stop the video when it finishes playing — this is marked by the [ended](../web-api/Web-API-HTMLMediaElement-ended_event--ad97f45207.md) event firing, so we also set up a listener to run the function on that event firing too.

2. Next, let's define `stopMedia()` — add the following function below `playPauseMedia()`:

   ```js
   function stopMedia() {
     media.pause();
     media.currentTime = 0;
     play.setAttribute("data-icon", "P");
   }
   ```

   there is no `stop()` method on the HTMLMediaElement API — the equivalent is to `pause()` the video, and set its [currentTime](../web-api/Web-API-HTMLMediaElement-currentTime--ffa3b45bb6.md) property to 0. Setting `currentTime` to a value (in seconds) immediately jumps the media to that position.

   All there is left to do after that is to set the displayed icon to the "play" icon. Regardless of whether the video was paused or playing when the stop button is pressed, you want it to be ready to play afterwards.

#### Seeking back and forth

There are many ways that you can implement rewind and fast-forward functionality; here we are showing you a relatively complex way of doing it, which doesn't break when the different buttons are pressed in an unexpected order.

1. First of all, add the following two [`addEventListener()`](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) lines below the previous ones:

   ```js
   rwd.addEventListener("click", mediaBackward);
   fwd.addEventListener("click", mediaForward);
   ```

2. Now on to the event handler functions — add the following code below your previous functions to define `mediaBackward()` and `mediaForward()`:

   ```js
   let intervalFwd;
   let intervalRwd;

   function mediaBackward() {
     clearInterval(intervalFwd);
     fwd.classList.remove("active");

     if (rwd.classList.contains("active")) {
       rwd.classList.remove("active");
       clearInterval(intervalRwd);
       media.play();
     } else {
       rwd.classList.add("active");
       media.pause();
       intervalRwd = setInterval(windBackward, 200);
     }
   }

   function mediaForward() {
     clearInterval(intervalRwd);
     rwd.classList.remove("active");

     if (fwd.classList.contains("active")) {
       fwd.classList.remove("active");
       clearInterval(intervalFwd);
       media.play();
     } else {
       fwd.classList.add("active");
       media.pause();
       intervalFwd = setInterval(windForward, 200);
     }
   }
   ```

   You'll notice that first, we initialize two variables — `intervalFwd` and `intervalRwd` — you'll find out what they are for later on.

   Let's step through `mediaBackward()` (the functionality for `mediaForward()` is exactly the same, but in reverse):
   1. We clear any classes and intervals that are set on the fast forward functionality — we do this because if we press the `rwd` button after pressing the `fwd` button, we want to cancel any fast forward functionality and replace it with the rewind functionality. If we tried to do both at once, the player would break.
   2. We use an `if` statement to check whether the `active` class has been set on the `rwd` button, indicating that it has already been pressed. The [classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList) is a rather handy property that exists on every element — it contains a list of all the classes set on the element, as well as methods for adding/removing classes, etc. We use the `classList.contains()` method to check whether the list contains the `active` class. This returns a boolean `true`/`false` result.
   3. If `active` has been set on the `rwd` button, we remove it using `classList.remove()`, clear the interval that has been set when the button was first pressed (see below for more explanation), and use [HTMLMediaElement.play()](../web-api/Web-API-HTMLMediaElement-play--5fdbed9676.md) to cancel the rewind and start the video playing normally.
   4. If it hasn't yet been set, we add the `active` class to the `rwd` button using `classList.add()`, pause the video using [HTMLMediaElement.pause()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/pause), then set the `intervalRwd` variable to equal a [setInterval()](../web-api/Web-API-Window-setInterval--cb337cff91.md) call. When invoked, `setInterval()` creates an active interval, meaning that it runs the function given as the first parameter every x milliseconds, where x is the value of the 2nd parameter. So here we are running the `windBackward()` function every 200 milliseconds — we'll use this function to wind the video backwards constantly. To stop a [setInterval()](../web-api/Web-API-Window-setInterval--cb337cff91.md) running, you have to call [clearInterval()](https://developer.mozilla.org/en-US/docs/Web/API/Window/clearInterval), giving it the identifying name of the interval to clear, which in this case is the variable name `intervalRwd` (see the `clearInterval()` call earlier on in the function).

3. Finally, we need to define the `windBackward()` and `windForward()` functions invoked in the `setInterval()` calls. Add the following below your two previous functions:

   ```js
   function windBackward() {
     if (media.currentTime <= 3) {
       rwd.classList.remove("active");
       clearInterval(intervalRwd);
       stopMedia();
     } else {
       media.currentTime -= 3;
     }
   }

   function windForward() {
     if (media.currentTime >= media.duration - 3) {
       fwd.classList.remove("active");
       clearInterval(intervalFwd);
       stopMedia();
     } else {
       media.currentTime += 3;
     }
   }
   ```

   Again, we'll just run through the first one of these functions as they work almost identically, but in reverse to one another. In `windBackward()` we do the following — bear in mind that when the interval is active, this function is being run once every 200 milliseconds.
   1. We start off with an `if` statement that checks to see whether the current time is less than 3 seconds, i.e., if rewinding by another three seconds would take it back past the start of the video. This would cause strange behavior, so if this is the case we stop the video playing by calling `stopMedia()`, remove the `active` class from the rewind button, and clear the `intervalRwd` interval to stop the rewind functionality. If we didn't do this last step, the video would just keep rewinding forever.
   2. If the current time is not within 3 seconds of the start of the video, we remove three seconds from the current time by executing `media.currentTime -= 3`. So in effect, we are rewinding the video by 3 seconds, once every 200 milliseconds.

#### Updating the elapsed time

The very last piece of our media player to implement is the time-elapsed displays. To do this we'll run a function to update the time displays every time the [timeupdate](../web-api/Web-API-HTMLMediaElement-timeupdate_event--f8a9417a17.md) event is fired on the `<video>` element. The frequency with which this event fires depends on your browser, CPU power, etc. ([see this Stack Overflow post](https://stackoverflow.com/questions/9678177/how-often-does-the-timeupdate-event-fire-for-an-html5-video)).

1. Add the following `addEventListener()` line just below the others:

   ```js
   media.addEventListener("timeupdate", setTime);
   ```

2. Now to define the `setTime()` function. Add the following at the bottom of your file:

   ```js
   function setTime() {
     const minutes = Math.floor(media.currentTime / 60);
     const seconds = Math.floor(media.currentTime - minutes * 60);

     const minuteValue = minutes.toString().padStart(2, "0");
     const secondValue = seconds.toString().padStart(2, "0");

     const mediaTime = `${minuteValue}:${secondValue}`;
     timer.textContent = mediaTime;

     const barLength =
       timerWrapper.clientWidth * (media.currentTime / media.duration);
     timerBar.style.width = `${barLength}px`;
   }
   ```

This is a fairly long function, so let's go through it step by step:

1. First of all, we work out the number of minutes and seconds in the [HTMLMediaElement.currentTime](../web-api/Web-API-HTMLMediaElement-currentTime--ffa3b45bb6.md) value.
2. Then we initialize two more variables — `minuteValue` and `secondValue`. We use [padStart()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/padStart) to make each value 2 characters long, even if the numeric value is only a single digit.
3. The actual time value to display is set as `minuteValue` plus a colon character plus `secondValue`.
4. The [Node.textContent](../web-api/Web-API-Node-textContent--bc984df7ef.md) value of the timer is set to the time value, so it displays in the UI.
5. The length we should set the inner `<div>` to is worked out by first working out the width of the outer `<div>` (any element's [clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth) property will contain its length), and then multiplying it by the [HTMLMediaElement.currentTime](../web-api/Web-API-HTMLMediaElement-currentTime--ffa3b45bb6.md) divided by the total [HTMLMediaElement.duration](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/duration) of the media.
6. We set the width of the inner `<div>` to equal the calculated bar length, plus "px", so it will be set to that number of pixels.

#### Fixing play and pause

There is one problem left to fix. If the play/pause or stop buttons are pressed while the rewind or fast forward functionality is active, they just don't work. How can we fix it so that they cancel the `rwd`/`fwd` button functionality and play/stop the video as you'd expect? This is fairly easy to fix.

1. First of all, add the following lines inside the `stopMedia()` function — anywhere will do:

   ```js
   rwd.classList.remove("active");
   fwd.classList.remove("active");
   clearInterval(intervalRwd);
   clearInterval(intervalFwd);
   ```

2. Now add the same lines again, at the very start of the `playPauseMedia()` function (just before the start of the `if` statement).

3. At this point, you can delete the equivalent lines from the `windBackward()` and `windForward()` functions, as that functionality has been implemented in the `stopMedia()` function instead.

> [!NOTE]
> You could also further improve the efficiency of the code by creating a separate function that runs these lines, then calling that anywhere it is needed, rather than repeating the lines multiple times in the code. But we'll leave that one up to you.

## Summary

I think we've taught you enough in this article. The [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) API makes a wealth of functionality available for creating simple video and audio players, and that's only the tip of the iceberg. See the "See also" section below for links to more complex and interesting functionality.

Here are some suggestions for ways you could enhance the existing example we've built up:

1. The time display currently breaks if the video is an hour long or more (well, it won't display hours; just minutes and seconds). Can you figure out how to change the example to make it display hours?
2. Because `<audio>` elements have the same [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) functionality available to them, you could easily get this player to work for an `<audio>` element too. Try doing so.
3. Can you work out a way to turn the timer inner `<div>` element into a true seek bar/scroller — i.e., when you click somewhere on the bar, it jumps to that relative position in the video playback? As a hint, you can find out the X and Y values of the element's left/right and top/bottom sides via the [`getBoundingClientRect()`](../web-api/Web-API-Element-getBoundingClientRect--9a9c63429b.md) method, and you can find the coordinates of a mouse click via the event object of the click event, called on the [Document](../web-api/Web-API-Document--50ea3a2869.md) object. For example:

   ```js
   document.onclick = function (e) {
     console.log(e.x, e.y);
   };
   ```

## See also

- [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md)
- [HTML video and audio](Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) — simple guide to `<video>` and `<audio>` HTML.
- [Audio and video delivery](../web-media/Web-Media-Guides-Audio_and_video_delivery--071474aeeb.md) — detailed guide to delivering media inside the browser, with many tips, tricks, and links to further more advanced tutorials.
- [Audio and video manipulation](../web-media/Web-Media-Guides-Audio_and_video_manipulation--60d9086375.md) — detailed guide to manipulating audio and video, e.g., with [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md), [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md), and more.
- [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) reference pages.
- [Guide to media types and formats on the web](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)

[MDN PreviousMenuNext — Learn_web_development/Extensions/Client-side_APIs/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Video_and_audio_APIs)
