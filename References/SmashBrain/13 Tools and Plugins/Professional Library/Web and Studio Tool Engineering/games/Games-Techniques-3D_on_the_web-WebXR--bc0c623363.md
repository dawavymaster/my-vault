---
title: MDN — WebXR — Virtual and Augmented Reality for the Web
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_on_the_web/WebXR
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cc7c6d6c00bec62eb7e0a7ac017655e5ef394829aaf8af978893281e286c54c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 618
---

# MDN — WebXR — Virtual and Augmented Reality for the Web

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Building up a basic demo with A-Frame](Games-Techniques-3D_on_the_web-Building_up_a_basic_demo_with_A-Fr--b952a5543d.md) · [Detecting device orientation](../web-api/Web-API-Device_orientation_events-Detecting_device_orientation--30d0bfb8b7.md) · [Gamepad API](../web-api/Web-API-Gamepad_API--abac16851f.md) · [WebXR Device API](../web-api/Web-API-WebXR_Device_API--c6e2cceb99.md) · [Fundamentals of WebXR](../web-api/Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) · [Starting up and shutting down a WebXR session](../web-api/Web-API-WebXR_Device_API-Startup_and_shutdown--0a8f669db3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_on_the_web/WebXR) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/techniques/3d_on_the_web/webxr/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/techniques/3d_on_the_web/webxr/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The concepts of virtual reality (VR) and augmented reality (AR) aren't new, but the technology is more accessible than ever. We can also use a JavaScript API to make use of it in web applications. This article introduces WebXR from the perspective of its use in games.

> [!NOTE]
> You may see references to the non-standard WebVR API. WebVR was never ratified as a standard, was implemented and enabled by default in very few browsers, and supported only a few devices. The **WebVR** API is replaced by the [**WebXR** Device API](../web-api/Web-API-WebXR_Device_API--c6e2cceb99.md).

## VR devices

With the popularity of existing VR headsets such as Meta Quest, Valve Index, and PlayStation VR, the future looks bright — we already have sufficient technology to create meaningful VR gaming experiences.

[Source image: Three different VR devices: the Meta Quest 3, the Valve Index, and the Sony PSVR2.](https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_on_the_web/WebXR/hmds.jpg)

## The WebXR API

The core of any WebXR experience is built on top of two foundational concepts:

1. The application must receive real-time data about your headset's position and your controllers' positions in three-dimensional space
2. The application must render a real-time, stereoscopic view to the headset's display(s) according to that positional data

The [WebXR API](../web-api/Web-API-WebXR_Device_API--c6e2cceb99.md) is the central API for capturing information about XR devices connected to a computer. The API can capture headset and controller position, orientation, velocity, acceleration, and other information that you can use in your games.

There are other APIs useful for creating games such as [the Gamepad API](../web-api/Web-API-Gamepad_API--abac16851f.md) for non-XR controller inputs and the [Device Orientation API](../web-api/Web-API-Device_orientation_events-Detecting_device_orientation--30d0bfb8b7.md) for handling display orientation.

### Using the WebXR API

The best place to start with the WebXR API is with our [Fundamentals of WebXR](../web-api/Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) guide. After that, see [Starting up and shutting down a WebXR session](../web-api/Web-API-WebXR_Device_API-Startup_and_shutdown--0a8f669db3.md).

## Tools and techniques

[A-Frame](https://aframe.io/) is a web framework that offers simple building blocks for WebXR, so you can rapidly build and experiment with VR websites and games. You can read MDN's [Building up a basic demo with A-Frame](Games-Techniques-3D_on_the_web-Building_up_a_basic_demo_with_A-Fr--b952a5543d.md) tutorial for more details.

Separately, Three.js is one of the most popular 3D engines for the web, and it can be used for WebXR games. Check out Three.js' [How to create VR content](https://threejs.org/docs/#manual/en/introduction/How-to-create-VR-content) documentation to help you make WebXR games with Three.js.

[Source image: A 3D representation of a landscape: it's a pinkish sunset, with a blue mountainous land in the background surrounded by a mirror sea and a darker blue island in the second plan.](https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_on_the_web/WebXR/sechelt.jpg)

Immersion takes priority over gameplay and graphics - you must feel part of the experience. It's not easy to achieve, but it doesn't require realistic images. On the contrary, even basic shapes soaring past at high frame rates can be thrilling if the experience is immersive. Remember: experimenting is key - feel free to go with what works well for your project.

## The future of WebXR

Consumer devices are available on the market, and we have JavaScript APIs to support them on the web. As hardware becomes more affordable and the ecosystem matures, developers can focus on building experiences through good UX and UI. It's the perfect time to dive in and experiment with WebXR.

## See also

- [WebVR Device API](../web-api/Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Fundamentals of WebXR](../web-api/Web-API-WebXR_Device_API-Fundamentals--58881974ba.md)
- [Building up a basic demo with A-Frame](Games-Techniques-3D_on_the_web-Building_up_a_basic_demo_with_A-Fr--b952a5543d.md)
