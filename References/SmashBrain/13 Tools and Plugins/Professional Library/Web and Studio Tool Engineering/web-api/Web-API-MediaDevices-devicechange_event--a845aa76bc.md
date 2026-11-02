---
title: 'MDN — MediaDevices: devicechange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/devicechange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0c18b5c2a71a9e9953bee7d59f6adca4f35383fbb794f38b8b4d81366139bf4d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 525
---

# MDN — MediaDevices: devicechange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) · [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) · [MediaDevices: enumerateDevices() method](Web-API-MediaDevices-enumerateDevices--3151361caa.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/devicechange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/devicechange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/devicechange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.MediaDevices.devicechange_event`

## Reference text

*[secure context required]*

The **`devicechange`** event is sent to a [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) instance whenever a media device such as a camera, microphone, or speaker is connected to or removed from the system.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("devicechange", (event) => { })

ondevicechange = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Example

In this example, we create a function called `updateDeviceList()`, which is
called once when [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) successfully obtains a
stream, and then is called any time the device list changes. It displays in the browser
window two lists: one of audio devices and one of video devices, with both the device's
label (name) and whether it's an input or an output device. Because the example provides
a handler for the `devicechange` event, the list is refreshed any time a
media device is attached to or removed from the device running the sample.

```html hidden
<p>Click the start button below to begin the demonstration.</p>
<div id="startButton" class="button">Start</div>
<video id="video" width="160" height="120" autoplay></video><br />

<div class="left">
  <h2>Audio devices:</h2>
  <ul class="deviceList" id="audioList"></ul>
</div>
<div class="right">
  <h2>Video devices:</h2>
  <ul class="deviceList" id="videoList"></ul>
</div>

<output></output>
```

```css hidden
body {
  font:
    14px "Open Sans",
    "Arial",
    sans-serif;
}

video {
  margin-top: 20px;
  border: 1px solid black;
}

.button {
  cursor: pointer;
  width: 160px;
  border: 1px solid black;
  font-size: 16px;
  text-align: center;
  padding-top: 2px;
  padding-bottom: 4px;
  color: white;
  background-color: darkgreen;
}

h2 {
  margin-bottom: 4px;
}

.left {
  float: left;
  width: 48%;
  margin-right: 2%;
}

.right {
  float: right;
  width: 48%;
  margin-left: 2%;
}

.deviceList {
  border: 1px solid black;
  list-style-type: none;
  margin-top: 2px;
  padding: 6px;
}
```

```js hidden
// UI elements
const videoElement = document.querySelector("#video");
const logElement = document.querySelector("output");
const startButton = document.querySelector("#startButton");

function log(msg) {
  logElement.innerText += `${msg}\n`;
}

startButton.addEventListener("click", () => {
  const constraints = {
    video: {
      width: 160,
      height: 120,
      frameRate: 30,
    },
    audio: {
      sampleRate: 44100,
      sampleSize: 16,
      volume: 0.25,
    },
  };

  navigator.mediaDevices
    .getUserMedia(constraints)
    .then((stream) => {
      videoElement.srcObject = stream;
      updateDeviceList();
    })
    .catch((err) => {
      log(`${err.name}: ${err.message}`);
    });
});
```

We set up global variables that contain references to the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md)
elements that are used to list the audio and video devices:

```js
const audioList = document.getElementById("audioList");
const videoList = document.getElementById("videoList");
```

### Getting and drawing the device list

Now let's take a look at `updateDeviceList()` itself. This method is called
any time we want to fetch the current list of media devices and then update the
displayed lists of audio and video devices using that information.

```js
function updateDeviceList() {
  navigator.mediaDevices.enumerateDevices().then((devices) => {
    audioList.textContent = "";
    videoList.textContent = "";

    devices.forEach((device) => {
      const elem = document.createElement("li");
      const [kind, type, direction] = device.kind.match(/(\w+)(input|output)/i);

      elem.innerHTML = `<strong>${device.label}</strong> (${direction})`;
      if (type === "audio") {
        audioList.appendChild(elem);
      } else if (type === "video") {
        videoList.appendChild(elem);
      }
    });
  });
}
```

`updateDeviceList()` consists entirely of a call to the function
[enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md) on the
[MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) object referenced in the
[navigator.mediaDevices](https://developer.mozilla.org/en-US/docs/Web/API/navigator/mediaDevices) property, as well as the code that's run when the
[Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by `enumerateDevices()` is fulfilled. The
fulfillment handler is called when the device list is ready. The list is passed into the
fulfillment handler as an array of [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) objects, each
describing one media input or output device.

A [forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md) loop is used to scan through all the
devices. For each device, we create a new [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) object to be used to
display it to the user.

The line
`let [kind, type, direction] = device.kind.match(/(\w+)(input|output)/i);`
deserves special notice. This uses [destructuring assignment](../web-javascript/Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md) to assign the values of the first three items in the array returned by
[String.match()](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-match--67ee1c1087.md) to the variables `kind`, `type`, and
`direction`. We do this because the value of
[MediaDeviceInfo.kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/kind) is a single string that includes both the media type
and the direction the media flows, such as "audioinput" or "videooutput". This line,
then, pulls out the type ("audio" or "video") and direction ("input" or "output") so
they can be used to construct the string displayed in the list.

Once the string is assembled, containing the device's name in bold and the direction in
parentheses, it's appended to the appropriate list by calling
[appendChild()](Web-API-Node-appendChild--4f942c0924.md) on either `audioList` or
`videoList`, as appropriate based on the device type.

### Handling device list changes

We call `updateDeviceList()` in two places. The first is in the
[getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) promise's fulfillment
handler, to initially fill out the list when the stream is opened. The second is in the
event handler for this `devicechange` event:

```js
navigator.mediaDevices.ondevicechange = (event) => {
  updateDeviceList();
};
```

With this code in place, each time the user plugs in a camera, microphone, or other
media device, or turns one on or off, we call `updateDeviceList()` to redraw
the list of connected devices.

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/devicechange_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/devicechange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/devicechange_event)
