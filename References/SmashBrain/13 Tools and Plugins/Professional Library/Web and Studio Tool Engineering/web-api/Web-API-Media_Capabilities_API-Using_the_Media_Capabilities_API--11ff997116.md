---
title: MDN — Using the Media Capabilities API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API/Using_the_Media_Capabilities_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f9cf2d5d9c71553948e1044fd659a8b7ba6ed29da626d11e406ef7b6d71859b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 642
---

# MDN — Using the Media Capabilities API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: canPlayType() method](Web-API-HTMLMediaElement-canPlayType--b37bc35454.md) · [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) · [MediaCapabilities: decodingInfo() method](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) · [MediaCapabilities: encodingInfo() method](Web-API-MediaCapabilities-encodingInfo--a5eaf04dd2.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API/Using_the_Media_Capabilities_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/media_capabilities_api/using_the_media_capabilities_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/media_capabilities_api/using_the_media_capabilities_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `api.MediaCapabilities`

## Reference text

[MDN DefaultAPISidebar — Media Capabilities API](https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API/Using_the_Media_Capabilities_API)

The [Media Capabilities API](Web-API-Media_Capabilities_API--05799603ea.md) enables you to query the browser to determine its ability to encode or decode media given a specified set of encoding parameters. These parameters may include the codecs, resolutions, bit rates, frame rates, and other such details.

With the Media Capabilities API, you can determine not just whether the browser can support a given format, but whether or not it can do so efficiently and smoothly. In short, this API replaces—and improves upon—the [MediaSource](Web-API-MediaSource--4eaee48aa6.md) method [isTypeSupported()](Web-API-MediaSource-isTypeSupported_static--6165608d16.md) or the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) method [canPlayType()](Web-API-HTMLMediaElement-canPlayType--b37bc35454.md).

## The MediaCapabilities interface

The [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) is available using the [mediaCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/mediaCapabilities) property which is provided by both the `navigator` object and the [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) object; in other words, the Media Capabilities API is available both on the main thread and from workers.

If the object exists, Media Capabilities API is available. You can, therefore, test for the presence of the API like so:

```js
if ("mediaCapabilities" in navigator) {
  // mediaCapabilities is available
} else {
  // mediaCapabilities IS NOT available
}
```

Taking video as an example, to obtain information about video decoding abilities, you create a video decoding configuration which you pass as a parameter to [MediaCapabilities.decodingInfo()](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) method. This returns a promise that fulfills with information about the media capabilities as to whether the video can be decoded, and whether decoding will be smooth and power efficient. You can also test audio decoding as well as video and audio encoding.

### Creating a video decoding configuration

The [MediaCapabilities.decodingInfo()](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) method takes as a parameter a media decoding configuration.

In our example, we are testing the decoding capabilities of a video configuration. The configuration requires the type of media being tested — e.g., a plain `file` or [MediaSource](Web-API-MediaSource--4eaee48aa6.md) — and a video configuration object that includes values for the `contentType`, `width`, `height`, `bitrate`, and `framerate`:

- The `contentType` must be a string specifying a [valid video MIME type](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md).
- The `width` and `height` are the horizontal and vertical dimensions of the video; these are also used to determine the [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio).
- The `bitrate` is the number of bits used to encode one second of video.
- The `framerate` is the number of frames which are played per second of time when playing the video.

```js
const videoConfiguration = {
  type: "file",
  video: {
    contentType: "video/webm;codecs=vp8",
    width: 800,
    height: 600,
    bitrate: 10000,
    framerate: 15,
  },
};
```

Had we been querying the decodability of an audio file, we would create an audio configuration including the number of channels and sample rate, leaving out the properties that apply only to video—namely, the dimensions and the frame rate:

```js
const audioConfiguration = {
  type: "file",
  audio: {
    contentType: "audio/ogg",
    channels: 2,
    bitrate: 132700,
    samplerate: 5200,
  },
};
```

Had we been testing encoding capabilities, we would have created a slightly different configuration.
In this case the type of media being tested is either `record` (for recording media, i.e., a [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) object) or `transmission` (for media transmitted over electronic means like [`RTCPeerConnection`](Web-API-RTCPeerConnection--b0bba0765f.md)) — plus either an audio or video configuration as described above.

### Querying the browser about decoding abilities

Now that we've created a video decoding configuration we can pass it as a parameter of the [decodingInfo()](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) method to determine if a video matching this configuration would be decodable and if the playback would be smooth and power efficient.

```js
let promise = navigator.mediaCapabilities.decodingInfo(videoConfiguration);
```

The `decodingInfo()` and [encodingInfo()](Web-API-MediaCapabilities-encodingInfo--a5eaf04dd2.md) methods both return promises.
Once the promise states are fulfilled, you can access the `supported`, `smooth`, and `powerEfficient` properties from the returned object.

### Handling the response

Instead of the assigning the promise to a variable, we can output the values returned by the promise to the console:

```js
navigator.mediaCapabilities.decodingInfo(videoConfiguration).then((result) => {
  console.log(
    `This configuration is ${result.supported ? "" : "not "}supported,`,
  );
  console.log(`${result.smooth ? "" : "not "}smooth, and`);
  console.log(`${result.powerEfficient ? "" : "not "}power efficient.`);
});
```

## Handling errors

In our video decoding example, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) would be raised if the media configuration passed to the [decodingInfo()](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) method was invalid. There are a few reasons why an error might occur, including:

- The specified `type` isn't one of the two permitted values: `file` or `media-source`
- The `contentType` given is

The error can be due to the `type` not being one of the two possible values, the `contentType` not being a valid codec MIME type, or invalid or omitted definitions being omitted from the video configuration object.

```js
navigator.mediaCapabilities
  .decodingInfo(videoConfiguration)
  .then(() => console.log("It worked"))
  .catch((error) => console.error(`It failed: ${error}`));
```

## Media Capabilities live example

### CSS

```css
li {
  margin: 1em;
}
```

### HTML

```html
<form>
  <p>
    Select your video configuration and find out if this browser supports the
    codec, and whether decoding will be smooth and power efficient:
  </p>
  <ul>
    <li>
      <label for="codec">Select a codec</label>
      <select id="codec">
        <option>video/webm; codecs=vp8</option>
        <option>video/webm; codecs=vp9</option>
        <option>video/mp4; codecs=avc1</option>
        <option>video/mp4; codecs=avc1.420034</option>
        <option>invalid</option>
      </select>
    </li>
    <li>
      <label for="size">Select a size</label>
      <select id="size">
        <option>7680x4320</option>
        <option>3840x2160</option>
        <option>2560x1440</option>
        <option>1920x1080</option>
        <option>1280x720</option>
        <option selected>800x600</option>
        <option>640x480</option>
        <option>320x240</option>
        <option value=" x ">none</option>
      </select>
    </li>
    <li>
      <label for="framerate">Select a framerate</label>
      <select id="framerate">
        <option>60</option>
        <option>50</option>
        <option>30</option>
        <option>24</option>
        <option selected>15</option>
      </select>
    </li>
    <li>
      <label for="bitrate">Select a bitrate</label>
      <select id="bitrate">
        <option>4000</option>
        <option>2500</option>
        <option>800</option>
      </select>
    </li>
  </ul>
  <p>
    <input type="button" value="Test this Video Configuration" id="try-it" />
  </p>
</form>

<ul id="results"></ul>
```

### JavaScript

```js
let mc = {
  videoConfiguration: {},

  tryIt() {
    mc.createConfiguration();
    mc.testIt();
  },

  createConfiguration() {
    const size = document.getElementById("size").value.split("x");
    mc.videoConfiguration = {
      type: "file",
      video: {
        contentType: document.getElementById("codec").value,
        width: size[0],
        height: size[1],
        bitrate: document.getElementById("bitrate").value,
        framerate: document.getElementById("framerate").value,
      },
    };
  },

  testIt() {
    let content = "";
    navigator.mediaCapabilities
      .decodingInfo(mc.videoConfiguration)
      .then((result) => {
        const li = document.createElement("li"),
          mcv = mc.videoConfiguration.video;
        content = `A ${mcv.width}x${mcv.height}, ${mcv.contentType} at ${
          mcv.framerate
        }fps and ${mcv.bitrate} bps video ${
          result.supported ? " IS " : "IS NOT "
        } supported,`;
        content += `${result.smooth ? " IS " : " is NOT "} smooth, and`;
        content += `${
          result.powerEfficient ? " IS " : " IS NOT "
        }power efficient.`;
        const ul = document.getElementById("results");
        li.textContent = content;
        ul.appendChild(li);
      })
      .catch((error) => {
        const li = document.createElement("li"),
          ul = document.getElementById("results");
        li.textContent = `Codec ${mc.videoConfiguration.video.contentType} threw an error: ${error}`;
        ul.appendChild(li);
      });
  },
};

document.getElementById("try-it").addEventListener("click", mc.tryIt);
```

### Live Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API/Using_the_Media_Capabilities_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Media_Capabilities_API/Using_the_Media_Capabilities_API)

## See also

- [navigator.mediaCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/navigator/mediaCapabilities)
