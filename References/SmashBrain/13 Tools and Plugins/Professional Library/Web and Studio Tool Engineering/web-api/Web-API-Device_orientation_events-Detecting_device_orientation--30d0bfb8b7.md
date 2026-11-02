---
title: MDN — Detecting device orientation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Detecting_device_orientation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ce32192082ebf4dac3ccc26498840e455928a2e5fda8fb5ccbf42c3d28c734d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 849
---

# MDN — Detecting device orientation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [2D maze game with device orientation](../games/Games-Tutorials-HTML5_Gamedev_Phaser_Device_Orientation--c07a46998f.md) · [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md) · [DeviceMotionEvent: accelerationIncludingGravity property](Web-API-DeviceMotionEvent-accelerationIncludingGravity--880f813af5.md) · [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md) · [DeviceOrientationEvent: requestPermission() static method](Web-API-DeviceOrientationEvent-requestPermission_static--96e8a0ead9.md) · [Orientation and motion data explained](Web-API-Device_orientation_events-Orientation_and_motion_data_exp--6655db8d25.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Detecting_device_orientation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/device_orientation_events/detecting_device_orientation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/device_orientation_events/detecting_device_orientation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `['api.DeviceMotionEvent', 'api.DeviceOrientationEvent']`

## Reference text

[MDN DefaultAPISidebar — Device Orientation Events](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Detecting_device_orientation)*[secure context required]*

Increasingly, web-enabled devices are capable of determining their **orientation**; that is, they can report data indicating changes to their orientation with relation to the pull of gravity. In particular, hand-held devices such as mobile phones can use this information to automatically rotate the display to remain upright, presenting a wide-screen view of the web content when the device is rotated so that its width is greater than its height.

There are two JavaScript events that handle orientation information. The first one is the [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md), which is sent when the accelerometer detects a change to the orientation of the device. By receiving and processing the data reported by these orientation events, it's possible to interactively respond to rotation and elevation changes caused by the user moving the device.

The second event is the [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md), which is sent when a change in acceleration was added. It is different from the [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md) because it is listening for changes in acceleration as opposed to orientation. Sensors that are commonly capable of detecting [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md) include sensors in laptops to protect moving storage devices. [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md) is more commonly found in mobile devices.

## Requesting permission

Some [user agents](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) require explicit permission from the user before accessing device orientation and motion data. In environments where this is needed, the [DeviceOrientationEvent.requestPermission()](Web-API-DeviceOrientationEvent-requestPermission_static--96e8a0ead9.md) and [DeviceMotionEvent.requestPermission()](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/requestPermission_static) static methods can be used to request this permission. Both methods return a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with `"granted"` or `"denied"`, and both must be called from within a user gesture (such as a `click` event handler).

Because not all user agents implement these methods, you should feature-detect them before calling. The following example shows how to request both permissions from a button click handler:

```js
function handleClick() {
  if (typeof DeviceMotionEvent.requestPermission === "function") {
    // The API requires permission — request it
    Promise.all([
      DeviceMotionEvent.requestPermission(),
      DeviceOrientationEvent.requestPermission(),
    ]).then(([motionPermission, orientationPermission]) => {
      if (
        motionPermission === "granted" &&
        orientationPermission === "granted"
      ) {
        window.addEventListener("devicemotion", handleMotion);
        window.addEventListener("deviceorientation", handleOrientation);
      }
    });
  } else {
    // No permission needed, add event listeners directly
    window.addEventListener("devicemotion", handleMotion);
    window.addEventListener("deviceorientation", handleOrientation);
  }
}
```

## Processing orientation events

All you need to do in order to begin receiving orientation change is to listen to the [deviceorientation](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) event:

```js
window.addEventListener("deviceorientation", handleOrientation);
```

After registering your event listener (in this case, a JavaScript function called `handleOrientation()`), your listener function periodically gets called with updated orientation data.

The orientation event contains four values:

- [DeviceOrientationEvent.absolute](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/absolute)
- [DeviceOrientationEvent.alpha](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/alpha)
- [DeviceOrientationEvent.beta](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/beta)
- [DeviceOrientationEvent.gamma](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/gamma)

The event handler function can look something like this:

```js
function handleOrientation(event) {
  const absolute = event.absolute;
  const alpha = event.alpha;
  const beta = event.beta;
  const gamma = event.gamma;

  // Do stuff with the new orientation data
}
```

> [!NOTE]
> [parallax](https://github.com/wagerfield/parallax) is a polyfill for normalizing the accelerometer and gyroscope data on mobile devices. This is useful for overcoming some of the differences in device support for device orientation.

### Orientation values explained

The value reported for each axis indicates the amount of rotation around a given axis in reference to a standard coordinate frame. These are described in greater detail in the [Orientation and motion data explained](Web-API-Device_orientation_events-Orientation_and_motion_data_exp--6655db8d25.md) article which is summarized below.

- The [DeviceOrientationEvent.alpha](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/alpha) value represents the motion of the device around the z axis, represented in degrees with values ranging from 0 (inclusive) to 360 (exclusive).
- The [DeviceOrientationEvent.beta](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/beta) value represents the motion of the device around the x axis, represented in degrees with values ranging from -180 (inclusive) to 180 (exclusive). This represents a front to back motion of the device.
- The [DeviceOrientationEvent.gamma](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/gamma) value represents the motion of the device around the y axis, represented in degrees with values ranging from -90 (inclusive) to 90 (exclusive). This represents a left to right motion of the device.

### Orientation example

This example will work on any browser supporting the [deviceorientation](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) event and running on a device able to detect its orientation.

So let's imagine a ball in a garden:

```html
<div class="garden">
  <div class="ball"></div>
</div>
Hold the device parallel to the ground. Rotate along its x and y axes to see the
ball move up/down and left/right respectively.
<pre class="output"></pre>
```

This garden is 200 pixel wide (yes, it's a tiny one), and the ball is in the center:

```css
.garden {
  position: relative;
  width: 200px;
  height: 200px;
  border: 5px solid #cccccc;
  border-radius: 10px;
}

.ball {
  position: absolute;
  top: 90px;
  left: 90px;
  width: 20px;
  height: 20px;
  background: green;
  border-radius: 100%;
}
```

Now, if we move our device, the ball will move accordingly:

```js
const ball = document.querySelector(".ball");
const garden = document.querySelector(".garden");
const output = document.querySelector(".output");

const maxX = garden.clientWidth - ball.clientWidth;
const maxY = garden.clientHeight - ball.clientHeight;

function handleOrientation(event) {
  let x = event.beta; // In degree in the range [-180,180)
  let y = event.gamma; // In degree in the range [-90,90)

  output.textContent = `beta: ${x}\n`;
  output.textContent += `gamma: ${y}\n`;

  // Because we don't want to have the device upside down
  // We constrain the x value to the range [-90,90]
  if (x > 90) {
    x = 90;
  }
  if (x < -90) {
    x = -90;
  }

  // To make computation easier we shift the range of
  // x and y to [0,180]
  x += 90;
  y += 90;

  // 10 is half the size of the ball
  // It centers the positioning point to the center of the ball
  ball.style.left = `${(maxY * y) / 180 - 10}px`; // rotating device around the y axis moves the ball horizontally
  ball.style.top = `${(maxX * x) / 180 - 10}px`; // rotating device around the x axis moves the ball vertically
}

window.addEventListener("deviceorientation", handleOrientation);
```

[MDN LiveSampleLink — Orientation_example](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Detecting_device_orientation) to open this example in a new window; because [deviceorientation](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) doesn't work in a cross-origin [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) in all browsers.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Detecting_device_orientation)

## Processing motion events

Motion events are handled the same way as the orientation events except that they have their own event's name: [devicemotion](https://developer.mozilla.org/en-US/docs/Web/API/Window/devicemotion_event)

```js
window.addEventListener("devicemotion", handleMotion);
```

What's really changed are the information provided within the [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md) object passed as a parameter of the event listener (`handleMotion()` in our example).

The motion event contains four properties:

- [DeviceMotionEvent.acceleration](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/acceleration)
- [DeviceMotionEvent.accelerationIncludingGravity](Web-API-DeviceMotionEvent-accelerationIncludingGravity--880f813af5.md)
- [DeviceMotionEvent.rotationRate](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/rotationRate)
- [DeviceMotionEvent.interval](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/interval)

### Motion values explained

The [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md) objects provide web developers with information about the speed of changes for the device's position and orientation. The changes are provided along three axis (see [Orientation and motion data explained](Web-API-Device_orientation_events-Orientation_and_motion_data_exp--6655db8d25.md) for details).

For [acceleration](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/acceleration) and [accelerationIncludingGravity](Web-API-DeviceMotionEvent-accelerationIncludingGravity--880f813af5.md), those axes correspond to the following:

- `x`
  - : Represents the axis from West to East
- `y`
  - : Represents the axis from South to North
- `z`
  - : Represents the axis perpendicular to the ground

For [rotationRate](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/rotationRate), the situation is a bit different; the information corresponds to the following in each case:

- `alpha`
  - : Represents a rotation rate along the axis perpendicular to the screen (or keyboard for desktop).
- `beta`
  - : Represents a rotation rate along the axis going from left to right of the plane of the screen (or keyboard for desktop).
- `gamma`
  - : Represents a rotation rate along the axis going from bottom to top of the plane of the screen (or keyboard for desktop).

Finally, [interval](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/interval) represents the interval of time, in milliseconds, at which data are obtained from the device.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Detecting_device_orientation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Detecting_device_orientation)

## See also

- [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md)
- [DeviceMotionEvent](Web-API-DeviceMotionEvent--944b5e4be1.md)
- [Orientation and motion data explained](Web-API-Device_orientation_events-Orientation_and_motion_data_exp--6655db8d25.md)
- [Using deviceorientation in 3D Transforms](Web-API-Device_orientation_events-Using_device_orientation_with_3--9090096f3f.md)
- [Cyber Orb: 2D maze game with device orientation](../games/Games-Tutorials-HTML5_Gamedev_Phaser_Device_Orientation--c07a46998f.md)
