---
title: MDN — Using device orientation with 3D transforms
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Using_device_orientation_with_3D_transforms
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5f3eb795d6c26d39b33ab152c13abb72f7c82c1337c5c01230eb64bca3f006a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 391
---

# MDN — Using device orientation with 3D transforms

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Coordinate systems](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [DOMMatrix: rotateSelf() method](Web-API-DOMMatrix-rotateSelf--4872ee5167.md) · [DOMMatrixReadOnly: rotate() method](Web-API-DOMMatrixReadOnly-rotate--49ce520e79.md) · [Detecting device orientation](Web-API-Device_orientation_events-Detecting_device_orientation--30d0bfb8b7.md) · [Orientation and motion data explained](Web-API-Device_orientation_events-Orientation_and_motion_data_exp--6655db8d25.md) · [CSS transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Using_device_orientation_with_3D_transforms) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/device_orientation_events/using_device_orientation_with_3d_transforms/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/device_orientation_events/using_device_orientation_with_3d_transforms/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Device Orientation Events](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Using_device_orientation_with_3D_transforms)

This article provides tips on how to use device orientation information in tandem with CSS 3D transforms.

## Using orientation to rotate an element

The easiest way to convert [orientation data](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) to a [3D transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) is basically to use the `alpha`, `gamma`, and `beta` values as `rotateZ`, `rotateX` and `rotateY` values.

It is important to keep in mind, however, that the [Device Orientation coordinate system](Web-API-Device_orientation_events-Orientation_and_motion_data_exp--6655db8d25.md) is different from the [CSS coordinate system](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md). Namely, the former is [right-handed](https://en.wikipedia.org/wiki/Right-hand_rule) and its Y axis is positive upwards, while the latter is a left-handed coordinate system whose Y axis is positive to the bottom. Furthermore, the Device Orientation angle rotations should always be done in a Z - X' - Y'' order that does not match the order of some [CSS Transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md). These are some of the practical consequences of these differences:

- The order of angle rotations matters, so make sure the alpha, beta and gamma rotations are applied in this order.
- The [rotate3d()](../web-css/Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md) CSS transformation, and the [`DOMMatrixReadOnly.rotate()`](Web-API-DOMMatrixReadOnly-rotate--49ce520e79.md) and [`DOMMatrix.rotateSelf()`](Web-API-DOMMatrix-rotateSelf--4872ee5167.md) functions apply angle rotations in a Z - Y' - X'' order, so it is not possible to apply the alpha, beta and gamma rotations in the right order with a single call to any of them. Instead, you should rotate each axis individually in the correct order.
- Due to the differences in coordinate systems outlined above, when looking towards the origin rotations are applied clockwise around in CSS and counter-clockwise in the Device Orientation spec. This means alpha and beta need to be inverted (the rotations around Z and X), because they point to different directions in the two coordinate systems. However, gamma (the rotation around Y) should be kept as is.

  Here is a code snippet to sum it up:

  ```js
  const elem = document.getElementById("view3d");

  window.addEventListener("deviceorientation", (e) => {
    elem.style.transform = `rotateZ(${-e.alpha}deg) rotateX(${-e.beta}deg) rotateY(${
      e.gamma
    }deg)`;
  });
  ```

## Convert from `rotate3d()` angles to `deviceorientation` angles

Should you ever need to convert a rotate3d axis-angle to orientation [Euler angles](https://en.wikipedia.org/wiki/Euler_angles), used by `deviceorientation`, you can use the following algorithm:

```js
// convert a rotate3d axis-angle to deviceorientation angles
function orient(aa) {
  const x = aa.x,
    y = aa.y,
    z = aa.z,
    a = aa.a,
    c = Math.cos(aa.a),
    s = Math.sin(aa.a),
    t = 1 - c,
    // axis-angle to rotation matrix
    rm00 = c + x * x * t,
    rm10 = z * s + y * x * t,
    rm20 = -y * s + z * x * t,
    rm01 = -z * s + x * y * t,
    rm11 = c + y * y * t,
    rm21 = x * s + z * y * t,
    rm02 = y * s + x * z * t,
    rm12 = -x * s + y * z * t,
    rm22 = c + z * z * t,
    TO_DEG = 180 / Math.PI,
    ea = [],
    n = Math.hypot(rm22, rm20);

  // rotation matrix to Euler angles
  ea[1] = Math.atan2(-rm21, n);

  if (n > 0.001) {
    ea[0] = Math.atan2(rm01, rm11);
    ea[2] = Math.atan2(rm20, rm22);
  } else {
    ea[0] = 0;
    ea[2] = (rm21 > 0 ? 1 : -1) * Math.atan2(-rm10, rm00);
  }

  return {
    alpha: -ea[0] * TO_DEG - 180,
    beta: -ea[1] * TO_DEG,
    gamma: ea[2] * TO_DEG,
  };
}
```

## See also

- [Using CSS transforms](../web-css/Web-CSS-Guides-Transforms-Using--ad5981b56f.md)
- [Detecting device orientation](Web-API-Device_orientation_events-Detecting_device_orientation--30d0bfb8b7.md)
