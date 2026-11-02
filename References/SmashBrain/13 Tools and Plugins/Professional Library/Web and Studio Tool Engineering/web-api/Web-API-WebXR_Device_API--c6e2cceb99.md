---
title: MDN — WebXR Device API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cba197c7424e45ae657ed409e09cc726c6f1784e26f54a79cd3d85e9bb328e0c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 730
upstream_status:
- experimental
---

# MDN — WebXR Device API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Drawing graphics](../learn_web_development/Learn_web_development-Extensions-Client-side_APIs-Drawing_graphic--b28ecda5fe.md) · [Canvas API](Web-API-Canvas_API--69725bfffc.md) · [Canvas tutorial](Web-API-Canvas_API-Tutorial--f44d1b2d4a.md) · [Navigator: xr property](Web-API-Navigator-xr--6f28c46d14.md) · [WebGLRenderingContext: makeXRCompatible() method](Web-API-WebGLRenderingContext-makeXRCompatible--1da99b7ca4.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webxr_device_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webxr_device_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Navigator.xr`
- spec-urls: `['https://immersive-web.github.io/webxr/', 'https://immersive-web.github.io/anchors/', 'https://immersive-web.github.io/webxr-ar-module/', 'https://immersive-web.github.io/depth-sensing/', 'https://immersive-web.github.io/dom-overlays/', 'https://immersive-web.github.io/webxr-gamepads-module/', 'https://immersive-web.github.io/webxr-hand-input/', 'https://immersive-web.github.io/hit-test/', 'https://immersive-web.github.io/layers/', 'https://immersive-web.github.io/lighting-estimation/']`

## Reference text

[MDN DefaultAPISidebar — WebXR Device API](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API)*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API)

**WebXR** is a group of standards which are used together to support rendering 3D scenes to hardware designed for presenting virtual worlds (**virtual reality**, or **VR**), or for adding graphical imagery to the real world, (**augmented reality**, or **AR**). The **WebXR Device API** implements the core of the WebXR feature set, managing the selection of output devices, render the 3D scene to the chosen device at the appropriate frame rate, and manage motion vectors created using input controllers.

WebXR-compatible devices include fully-immersive 3D headsets with motion and orientation tracking, eyeglasses which overlay graphics atop the real-world scene passing through the frames, and handheld mobile phones which augment reality by capturing the world with a camera and augment that scene with computer-generated imagery.

To accomplish these things, the WebXR Device API provides the following key capabilities:

- Find compatible VR or AR output devices
- Render a 3D scene to the device at an appropriate frame rate
- (Optionally) mirror the output to a 2D display
- Create vectors representing the movements of input controls

At the most basic level, a scene is presented in 3D by computing the perspective to apply to the scene in order to render it from the viewpoint of each of the user's eyes by computing the position of each eye and rendering the scene from that position, looking in the direction the user is currently facing. Each of these two images is rendered into a single framebuffer, with the left eye's rendered image on the left and the right eye's viewpoint rendered into the right half of the buffer. Once both eyes' perspectives on the scene have been rendered, the resulting framebuffer is delivered to the WebXR device to be presented to the user through their headset or other appropriate display device.

While the older [WebVR API](https://developer.mozilla.org/en-US/docs/Web/API/WebVR_API) was designed solely to support Virtual Reality (VR), WebXR provides support for both VR and Augmented Reality (AR) on the web. Support for AR functionality is added by the WebXR Augmented Reality Module.

A typical XR device can have either 3 or 6 degrees of freedom and might or might not have an external positional sensor.

The equipment may also include an accelerometer, barometer, or other sensors which are used to sense when the user moves through space, rotates their head, or the like.

## WebXR reference docs

<div class="index">

### Initialization

- [navigator.xr](Web-API-Navigator-xr--6f28c46d14.md)
- [XRSystem](Web-API-XRSystem--a9c08ad487.md)
- [XRPermissionStatus](https://developer.mozilla.org/en-US/docs/Web/API/XRPermissionStatus)
- `Permissions-Policy`: [`xr-spatial-tracking`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/xr-spatial-tracking)

### Session

- [XRSession](Web-API-XRSession--dbffcc4638.md)
- [XRSessionEvent](Web-API-XRSessionEvent--818ce6ddaf.md)
- [XRRenderState](Web-API-XRRenderState--dd3c01e396.md)

### Frame loop

- [XRFrame](Web-API-XRFrame--5189242084.md)

### Spaces

- [XRSpace](Web-API-XRSpace--ea67420025.md)
- [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md)
- [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md)
- [XRReferenceSpaceEvent](Web-API-XRReferenceSpaceEvent--91287fefe9.md)
- [XRJointSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRJointSpace)

### Views

- [XRView](Web-API-XRView--69bbf910d9.md)
- [XRViewport](Web-API-XRViewport--57e0d1904c.md)
- [XRVisibilityMaskChangeEvent](Web-API-XRVisibilityMaskChangeEvent--750a32cb68.md)

### Geometric primitives

- [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md)

### Pose

- [XRPose](Web-API-XRPose--a42b32179b.md)
- [XRJointPose](https://developer.mozilla.org/en-US/docs/Web/API/XRJointPose)
- [XRViewerPose](Web-API-XRViewerPose--271fc75230.md)

### Input

- [XRHand](Web-API-XRHand--e58bc36363.md)
- [XRInputSource](Web-API-XRInputSource--1995d92932.md)
- [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md)
- [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md)
- [XRInputSourcesChangeEvent](Web-API-XRInputSourcesChangeEvent--d00925aa7f.md)

### Layers

- [XRLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayer)
- [XRLayerEvent](Web-API-XRLayerEvent--c20b3cf726.md)
- [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)
- [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md)
- [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md)
- [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md)
- [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)
- [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md)
- [XRMediaBinding](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding)

### WebGL binding

- [XRWebGLBinding](Web-API-XRWebGLBinding--8fe3ab6459.md)
- [WebGLRenderingContext.makeXRCompatible()](Web-API-WebGLRenderingContext-makeXRCompatible--1da99b7ca4.md)
- [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md)
- [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage)
- [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage)

### Anchors

- [XRAnchor](https://developer.mozilla.org/en-US/docs/Web/API/XRAnchor)
- [XRAnchorSet](https://developer.mozilla.org/en-US/docs/Web/API/XRAnchorSet)

### Depth sensing

- [XRDepthInformation](Web-API-XRDepthInformation--5680e4fb9c.md)
- [XRCPUDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRCPUDepthInformation)
- [XRWebGLDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLDepthInformation)

### Hit testing

- [XRHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestSource)
- [XRTransientInputHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestSource)
- [XRHitTestResult](Web-API-XRHitTestResult--2481dd3d40.md)
- [XRTransientInputHitTestResult](Web-API-XRTransientInputHitTestResult--35962651ae.md)
- [XRRay](Web-API-XRRay--125c01a004.md)

### Lighting estimation

- [XRLightEstimate](https://developer.mozilla.org/en-US/docs/Web/API/XRLightEstimate)
- [XRLightProbe](Web-API-XRLightProbe--8ac77d5c05.md)

</div>

## Guides and tutorials

The following guides and tutorials are a great resource to learn how to comprehend WebXR and the underlying 3D and VR/AR graphics concepts.

<div class="index">

### Foundations and basics

- [Fundamentals of WebXR](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md)
- [Matrix math for the web](Web-API-WebGL_API-Matrix_math_for_the_web--d2ac1bbd55.md)
- [WebXR application life cycle](Web-API-WebXR_Device_API-Lifecycle--7905f9bbce.md)

### Creating a mixed reality experience

- [Starting up and shutting down a WebXR session](Web-API-WebXR_Device_API-Startup_and_shutdown--0a8f669db3.md)
- [Geometry and reference spaces in WebXR](Web-API-WebXR_Device_API-Geometry--7de202314d.md)
- [Spatial tracking in WebXR](Web-API-WebXR_Device_API-Spatial_tracking--66283e8004.md)
- [Rendering and the WebXR frame animation callback](Web-API-WebXR_Device_API-Rendering--1b039b660a.md)
- [Viewpoints and viewers: Simulating cameras in WebXR](Web-API-WebXR_Device_API-Cameras--ea9512c91b.md)
- [A perspective retrospective for WebXR developers](Web-API-WebXR_Device_API-Perspective--a42e9f1d20.md)
- [Lighting a WebXR setting](Web-API-WebXR_Device_API-Lighting--efaf81ada4.md)
- [Using bounded reference spaces](Web-API-WebXR_Device_API-Bounded_reference_spaces--e76f6301ad.md)

### Making it interactive

- [Movement, orientation, and motion: A WebXR example](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md)
- [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md)
- [Targeting and hit detection](Web-API-WebXR_Device_API-Targeting--e376a28ef9.md)

### Performance and security

- [WebXR performance guide](Web-API-WebXR_Device_API-Performance--836e7a8dc0.md)
- [Permissions and security for WebXR](Web-API-WebXR_Device_API-Permissions_and_security--0292c0fc07.md)

</div>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API)

## See also

- [Drawing graphics](../learn_web_development/Learn_web_development-Extensions-Client-side_APIs-Drawing_graphic--b28ecda5fe.md)
- [WebGL API](Web-API-WebGL_API--9deccaa3de.md): Accelerated 2D and 3D graphics on the web
- [Canvas API](Web-API-Canvas_API--69725bfffc.md): 2D drawing for the web
- [Canvas tutorial](Web-API-Canvas_API-Tutorial--f44d1b2d4a.md)
