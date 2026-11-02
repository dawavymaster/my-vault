---
title: MDN — Using the Screen Capture API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API/Using_Screen_Capture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2077a0242e384c7a1477fa98ff33be5d29bdbc3154c1a1bc225abd4e26fdba02
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2051
---

# MDN — Using the Screen Capture API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [HTMLCanvasElement: captureStream() method](Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md) · [HTMLMediaElement: srcObject property](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) · [MediaDevices: devicechange event](Web-API-MediaDevices-devicechange_event--a845aa76bc.md) · [MediaDevices: enumerateDevices() method](Web-API-MediaDevices-enumerateDevices--3151361caa.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API/Using_Screen_Capture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screen_capture_api/using_screen_capture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screen_capture_api/using_screen_capture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `api.MediaDevices.getDisplayMedia`

## Reference text

[MDN DefaultAPISidebar — Screen Capture API](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API/Using_Screen_Capture)

In this article, we will examine how to use the Screen Capture API and its [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) method to capture part or all of a screen for streaming, recording, or sharing during a [WebRTC](Web-API-WebRTC_API--69874c4967.md) conference session.

> [!NOTE]
> It may be useful to note that recent versions of the [WebRTC adapter.js shim](https://github.com/webrtcHacks/adapter) include implementations of `getDisplayMedia()` to enable screen sharing on browsers that support it but do not implement the current standard API. This works with at least Chrome, Edge, and Firefox.

## Capturing screen contents

Capturing screen contents as a live [MediaStream](Web-API-MediaStream--61019d13ad.md) is initiated by calling [navigator.mediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md), which returns a promise that resolves to a stream containing the live screen contents. The `displayMediaOptions` object referenced in the below examples might look something like this:

```js
const displayMediaOptions = {
  video: {
    displaySurface: "browser",
  },
  audio: {
    suppressLocalAudioPlayback: false,
  },
  preferCurrentTab: false,
  selfBrowserSurface: "exclude",
  systemAudio: "include",
  surfaceSwitching: "include",
  monitorTypeSurfaces: "include",
};
```

### Starting screen capture: `async`/`await` style

```js
async function startCapture(displayMediaOptions) {
  let captureStream = null;

  try {
    captureStream =
      await navigator.mediaDevices.getDisplayMedia(displayMediaOptions);
  } catch (err) {
    console.error(`Error: ${err}`);
  }
  return captureStream;
}
```

You can write this code either using an asynchronous function and the [`await`](../web-javascript/Web-JavaScript-Reference-Operators-await--a592a78f72.md) operator, as shown above, or using the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) directly, as seen below.

### Starting screen capture: `Promise` style

```js
function startCapture(displayMediaOptions) {
  return navigator.mediaDevices
    .getDisplayMedia(displayMediaOptions)
    .catch((err) => {
      console.error(err);
      return null;
    });
}
```

Either way, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) responds by presenting a user interface that prompts the user to choose the screen area to share. Both of these implementations of `startCapture()` return the [MediaStream](Web-API-MediaStream--61019d13ad.md) containing the captured display imagery.

See [Options and constraints](#options_and_constraints), below, for more on both how to specify the type of surface you want and other ways to adjust the resulting stream.

### Example of a window allowing the user to select a display surface to capture

[Source image: Screenshot of Chrome's window for picking a source surface](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API/Using_Screen_Capture/chrome-screen-capture-window.png)

You can then use the captured stream, `captureStream`, for anything that accepts a stream as input. The [examples](#examples) below show a few ways to make use of the stream.

### Visible vs. logical display surfaces

For the purposes of the Screen Capture API, a **display surface** is any content object that can be selected by the API for sharing purposes. Sharing surfaces include the contents of a browser tab, a complete window, and a monitor (or group of monitors combined together into one surface).

There are two types of display surface. A **visible display surface** is a surface which is entirely visible on the screen, such as the frontmost window or tab, or the entire screen.

A **logical display surface** is one which is in part or completely obscured, either by being overlapped by another object to some extent, or by being entirely hidden or offscreen. How these are handled by the Screen Capture API varies. Generally, the browser will provide an image which obscures the hidden portion of the logical display surface in some way, such as by blurring or replacing with a color or pattern. This is done for security reasons, as the content that cannot be seen by the user may contain data which they do not want to share.

A user agent might allow the capture of the entire content of an obscured window after gaining permission from the user to do so. In this case, the user agent may include the obscured content, either by getting the current contents of the hidden portion of the window or by presenting the most-recently-visible contents if the current contents are not available.

### Options and constraints

The options object passed into [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) is used to set options for the resulting stream.

The `video` and `audio` objects passed into the options object can also hold additional constraints particular to those media tracks. See [Properties of shared screen tracks](Web-API-MediaTrackConstraints--c3c44b1a96.md) for details about additional constraints for configuring a screen-capture stream that are added to [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md), supported constraints returned by [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md), and current settings returned by [MediaStreamTrack.getSettings()](Web-API-MediaStreamTrack-getSettings--db5dee0684.md).

None of the constraints are applied in any way until after the content to capture has been selected. The constraints alter what you see in the resulting stream. For example, if you specify a [width](Web-API-MediaTrackConstraints-width--7b6c9ea077.md) constraint for the video, it's applied by scaling the video after the user selects the area to share. It doesn't establish a restriction on the size of the source itself.

> [!NOTE]
> Constraints _never_ cause changes to the list of sources available for capture by the Screen Sharing API. This ensures that web applications can't force the user to share specific content by restricting the source list until only one item is left.

While display capture is in effect, the machine which is sharing screen contents will display some form of indicator so the user is aware that sharing is taking place.

> [!NOTE]
> For privacy and security reasons, screen sharing sources are not enumerable using [enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md). Related to this, the [devicechange](Web-API-MediaDevices-devicechange_event--a845aa76bc.md) event is never sent when there are changes to the sources available for `getDisplayMedia()`.

### Capturing shared audio

[getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) is most commonly used to capture video of a user's screen (or parts thereof). However, [user agents](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) may allow the capture of audio along with the video content. The source of this audio might be the selected window, the entire computer's audio system, or the user's microphone (or a combination of all of the above).

Before starting a project that will require sharing of audio, be sure to check the [browser compatibility](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) for `getDisplayMedia()` to see if the browsers you wish compatibility with have support for audio in captured screen streams.

To request that the screen be shared with included audio, the options passed into `getDisplayMedia()` might look like this:

```js
const displayMediaOptions = {
  video: true,
  audio: true,
};
```

This allows the user total freedom to select whatever they want, within the limits of what the user agent supports. This could be refined further by specifying additional options, and constraints inside the `audio` and `video` objects:

```js
const displayMediaOptions = {
  video: {
    displaySurface: "window",
  },
  audio: {
    echoCancellation: true,
    noiseSuppression: true,
    sampleRate: 44100,
    suppressLocalAudioPlayback: true,
  },
  surfaceSwitching: "include",
  selfBrowserSurface: "exclude",
  systemAudio: "exclude",
};
```

In this example the display surface captured is to be the whole window. The audio track should ideally have noise suppression and echo cancellation features enabled, as well as an ideal audio sample rate of 44.1kHz, and suppression of local audio playback.

In addition, the app is hinting to the user agent that it should:

- Provide a control during screen sharing to allow the user to dynamically switch the shared tab.
- Hide the current tab from the list of options presented to the user when capture is requested.
- Not include the system audio among the possible audio sources offered to the user.

Capturing audio is always optional, and even when web content requests a stream with both audio and video, the returned [MediaStream](Web-API-MediaStream--61019d13ad.md) may still have only one video track, with no audio.

## Using the captured stream

The [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) resolves to a [MediaStream](Web-API-MediaStream--61019d13ad.md) that contains at least one video stream that contains the screen or screen area, and which is adjusted or filtered based upon the constraints specified when `getDisplayMedia()` was called.

### Potential risks

Privacy and security issues surrounding screen sharing are usually not overly serious, but they do exist. The largest potential issue is users inadvertently sharing content they did not wish to share.

For example, privacy and/or security violations can easily occur if the user is sharing their screen and a visible background window happens to contain personal information, or if their password manager is visible in the shared stream. This effect can be amplified when capturing logical display surfaces, which may contain content that the user doesn't know about at all, let alone see.

User agents which take privacy seriously should obfuscate content that is not actually visible onscreen, unless authorization has been given to share that content specifically.

### Authorizing capture of display contents

Before streaming of captured screen contents can begin, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) will ask the user to confirm the sharing request, and to select the content to share.

## Examples

### Streaming screen capture

In this example, the contents of the captured screen area are streamed into a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element on the same page.

#### JavaScript

There isn't all that much code needed in order to make this work, and if you're familiar with using [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) to capture video from a camera, you'll find [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) to be very familiar.

##### Setup

First, some constants are set up to reference the elements on the page to which we'll need access: the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) into which the captured screen contents will be streamed, a box into which logged output will be drawn, and the start and stop buttons that will turn on and off capture of screen imagery.

The object `displayMediaOptions` contains the options to pass into `getDisplayMedia()`; here, the [displaySurface](Web-API-MediaTrackConstraints-displaySurface--43b8cf56d3.md) property is set to `window`, indicating that the whole window should be captured.

Finally, event listeners are established to detect user clicks on the start and stop buttons.

```js
const videoElem = document.getElementById("video");
const logElem = document.getElementById("log");
const startElem = document.getElementById("start");
const stopElem = document.getElementById("stop");

// Options for getDisplayMedia()

const displayMediaOptions = {
  video: {
    displaySurface: "window",
  },
  audio: false,
};

// Set event listeners for the start and stop buttons
startElem.addEventListener("click", (evt) => {
  startCapture();
});

stopElem.addEventListener("click", (evt) => {
  stopCapture();
});
```

##### Logging content

This example overrides certain [console](Web-API-console--614132cbee.md) methods to output their messages to the [pre](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md) block whose ID is `log`.

```js
console.log = (msg) => (logElem.textContent = `${logElem.textContent}\n${msg}`);
console.error = (msg) =>
  (logElem.textContent = `${logElem.textContent}\nError: ${msg}`);
```

This allows us to use [console.log()](Web-API-console-log_static--e8f16ac90e.md) and [console.error()](Web-API-console-error_static--3cb0cf764e.md) to log information to the log box in the document.

##### Starting display capture

The `startCapture()` method, below, starts the capture of a [MediaStream](Web-API-MediaStream--61019d13ad.md) whose contents are taken from a user-selected area of the screen. `startCapture()` is called when the "Start Capture" button is clicked.

```js
async function startCapture() {
  logElem.textContent = "";

  try {
    videoElem.srcObject =
      await navigator.mediaDevices.getDisplayMedia(displayMediaOptions);
    dumpOptionsInfo();
  } catch (err) {
    console.error(err);
  }
}
```

After clearing the contents of the log in order to get rid of any leftover text from the previous attempt to connect, `startCapture()` calls [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md), passing into it the constraints object defined by `displayMediaOptions`. Using [await](../web-javascript/Web-JavaScript-Reference-Operators-await--a592a78f72.md), the following line of code does not get executed until after the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by `getDisplayMedia()` resolves. Upon resolution, the promise returns a [MediaStream](Web-API-MediaStream--61019d13ad.md), which will stream the contents of the screen, window, or other region selected by the user.

The stream is connected to the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element by storing the returned `MediaStream` into the element's [srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md).

The `dumpOptionsInfo()` function—which we will look at in a moment—dumps information about the stream to the log box for educational purposes.

If any of that fails, the [`catch()`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) clause outputs an error message to the log box.

##### Stopping display capture

The `stopCapture()` method is called when the "Stop Capture" button is clicked. It stops the stream by getting its track list using [MediaStream.getTracks()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getTracks), then calling each track's [stop()](Web-API-MediaStreamTrack-stop--160999bce3.md) method. Once that's done, `srcObject` is set to `null` to make sure it's understood by anyone interested that there's no stream connected.

```js
function stopCapture(evt) {
  let tracks = videoElem.srcObject.getTracks();

  tracks.forEach((track) => track.stop());
  videoElem.srcObject = null;
}
```

##### Dumping configuration information

For informational purposes, the `startCapture()` method shown above calls a method named `dumpOptions()`, which outputs the current track settings as well as the constraints that were placed upon the stream when it was created.

```js
function dumpOptionsInfo() {
  const videoTrack = videoElem.srcObject.getVideoTracks()[0];

  console.log("Track settings:");
  console.log(JSON.stringify(videoTrack.getSettings(), null, 2));
  console.log("Track constraints:");
  console.log(JSON.stringify(videoTrack.getConstraints(), null, 2));
}
```

The track list is obtained by calling [getVideoTracks()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getVideoTracks) on the captured screen's [MediaStream](Web-API-MediaStream--61019d13ad.md). The settings currently in effect are obtained using [getSettings()](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) and the established constraints are gotten with [getConstraints()](Web-API-MediaStreamTrack-getConstraints--869cb5e0b7.md)

#### HTML

The HTML starts with an introductory paragraph, then gets into the meat of things.

```html
<p>
  This example shows you the contents of the selected part of your display.
  Click the Start Capture button to begin.
</p>

<p>
  <button id="start">Start Capture</button>&nbsp;<button id="stop">
    Stop Capture
  </button>
</p>

<video id="video" autoplay></video>
<br />

<strong>Log:</strong>
<br />
<pre id="log"></pre>
```

The key parts of the HTML are:

1. A [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) labeled "Start Capture" which, when clicked, calls the `startCapture()` function to request access to, and begin capturing, screen contents.
2. A second button, "Stop Capture", which upon being clicked calls `stopCapture()` to terminate capture of screen contents.
3. A [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) into which the captured screen contents are streamed.
4. A [pre](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md) block into which logged text is placed by the intercepted [console](Web-API-console--614132cbee.md) method.

#### CSS

The CSS is entirely cosmetic in this example. The video is given a border, and its width is set to occupy nearly the entire available horizontal space (`width: 98%`). [max-width](../web-css/Web-CSS-Reference-Properties-max-width--b49537626f.md) is set to `860px` to set an absolute upper limit on the video's size,

```css
#video {
  border: 1px solid #999999;
  width: 98%;
  max-width: 860px;
}

#log {
  width: 25rem;
  height: 15rem;
  border: 1px solid black;
  padding: 0.5rem;
  overflow: scroll;
}
```

#### Result

The final product looks like this. If your browser supports Screen Capture API, clicking "Start Capture" will present the [user agent's](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) interface for selecting a screen, window, or tab to share.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API/Using_Screen_Capture)

## Security

In order to function when [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) is enabled, you will need the `display-capture` permission. This can be done using the [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) header or—if you're using the Screen Capture API in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), the `<iframe>` element's [`allow`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute.

For example, this line in the HTTP headers will enable Screen Capture API for the document and any embedded [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements that are loaded from the same origin:

```http
Permissions-Policy: display-capture=(self)
```

If you're performing screen capture within an `<iframe>`, you can request permission just for that frame, which is clearly more secure than requesting permission more generally:

```html
<iframe src="https://mycode.example.net/etc" allow="display-capture"> </iframe>
```

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API/Using_Screen_Capture)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [Taking still photos with WebRTC](Web-API-Media_Capture_and_Streams_API-Taking_still_photos--cee505b1ec.md)
- [HTMLCanvasElement.captureStream()](Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md) to obtain a [MediaStream](Web-API-MediaStream--61019d13ad.md) with the live contents of a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)
