---
title: MDN — XRViewerPose
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRViewerPose
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e695673b98806355c6c0be174be67ce87210e19c1f0be3649a3cf10d63a32b5c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 630
---

# MDN — XRViewerPose

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: viewport() method](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Movement, orientation, and motion: A WebXR example](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRFrame: getViewerPose() method](Web-API-XRFrame-getViewerPose--df6a05107d.md) · [XRPose](Web-API-XRPose--a42b32179b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRViewerPose) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrviewerpose/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrviewerpose/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRViewerPose`

## Reference text

*[secure context required]*

The WebXR Device API interface **`XRViewerPose`** represents the pose (the position and orientation) of a viewer's point of view on the scene. Each `XRViewerPose` can have multiple views to represent, for example, the slight separation between the left and right eye.

This view can represent anything from the point-of-view of a user's XR headset to the viewpoint represented by a player's movement of an avatar using mouse and keyboard, presented on the screen, to a virtual camera capturing the scene for a spectator.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRViewerPose)

## Instance properties

_In addition to the properties inherited from [XRPose](Web-API-XRPose--a42b32179b.md), `XRViewerPose` includes the following:_

- [views](Web-API-XRViewerPose-views--53b9958a27.md) *[read-only]*
  - : An array of [XRView](Web-API-XRView--69bbf910d9.md) objects, one for each viewpoint on the scene which is needed to represent the scene to the user. A typical headset provides a viewer pose with two views whose [eye](Web-API-XRView-eye--b3e24842d0.md) property is either `left` or `right`, indicating which eye that view represents. Taken together, these views can reproduce the 3D effect when displayed on the XR device.

## Usage notes

The `XRViewerPose` object is used to describe the state of a viewer of a WebXR scene as it's tracked by the user's XR hardware. The viewer may be the virtual representation of the user, or it may represent another device or interface which may serve as the source of a position and orientation that make up a view upon the scene. For example, every player in a MMORPG might have an instance of `XRViewerPose` to provide a way to calculate what they can see; if the game provides a mechanism that tells the player if another player sees them, or that they see another player, this information becomes crucial.

An `XRViewerPose` is always obtained and referenced relative to an existing [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md). This ensures that positions and orientations are reported using the expected relative coordinate system.

To render a scene using the `XRViewerPose` representing the user's head, one would iterate over the views in the [views](Web-API-XRViewerPose-views--53b9958a27.md) array, rendering them one after another. By calling [viewport()](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) on the WebGL context, specifying the `XRView` as input, you can get the viewport to use when rendering in order to draw the frame for that eye into the correct part of the drawing surface.

Also, when rendering the scene for spectators or other players in a multiplayer game, the [transform](Web-API-XRPose-transform--9600a2d4b6.md) of the `XRViewerPose` can be used to determine both placement and facing direction of the other players in the game, so that they can be drawn in the correct place with the correct facing.

The viewer's pose for the animation frame represented by [XRFrame](Web-API-XRFrame--5189242084.md) can be obtained by calling the frame's [getViewerPose()](Web-API-XRFrame-getViewerPose--df6a05107d.md) method, specifying the reference space in which the origin's position should be computed. The returned `XRViewerPose` tells you where the viewer is and what direction they're facing at the time at which the frame takes place.

## Examples

In this example—part of the code to render an [XRFrame](Web-API-XRFrame--5189242084.md),
`getViewerPose()` is called to get an `XRViewerPose` using the
same reference space the code is using as its base reference space. If a valid pose is
returned, the frame is rendered by clearing the backbuffer and then rendering each of
the views in the pose; these are most likely the views for the left and right eyes.

```js
const pose = frame.getViewerPose(xrReferenceSpace);

if (pose) {
  const glLayer = xrSession.renderState.baseLayer;

  gl.bindFrameBuffer(gl.FRAMEBUFFER, glLayer.framebuffer);
  gl.clearColor(0, 0, 0, 1);
  gl.clearDepth(1);
  gl.clear(gl.COLOR_BUFFER_BIT, gl.DEPTH_BUFFER_BIT);

  for (const view of pose.views) {
    const viewport = glLayer.getViewport(view);
    gl.viewport(viewport.x, viewport.y, viewport.width, viewport.height);

    /* render the scene for the eye view.eye */
  }
}
```

Passing each `view` to [getViewport()](Web-API-XRWebGLLayer-getViewport--d88b51099c.md) returns the WebGL viewport to apply in order to cause the rendered
output to be positioned correctly in the framebuffer for rendering to the corresponding eye on the output device.

This code is derived from [Drawing a frame](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) in our "Movement and motion" WebXR example.
You can see more context and see much more on that page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRViewerPose)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRViewerPose)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Movement, orientation, and motion](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md)
- [XRPose](Web-API-XRPose--a42b32179b.md) and [XRView](Web-API-XRView--69bbf910d9.md)
