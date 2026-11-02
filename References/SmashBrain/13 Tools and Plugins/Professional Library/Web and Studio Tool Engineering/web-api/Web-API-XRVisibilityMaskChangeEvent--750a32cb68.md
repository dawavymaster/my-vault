---
title: MDN — XRVisibilityMaskChangeEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9889cd7e822933223e805140e4625d0391e1653c1ac6ab279cff4b1829381ff9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 291
upstream_status:
- experimental
---

# MDN — XRVisibilityMaskChangeEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRView](Web-API-XRView--69bbf910d9.md) · [XRViewerPose: views property](Web-API-XRViewerPose-views--53b9958a27.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrvisibilitymaskchangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrvisibilitymaskchangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRVisibilityMaskChangeEvent`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent)

The **`XRVisibilityMaskChangeEvent`** of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) describes the portion of an [XRView](Web-API-XRView--69bbf910d9.md) visible to the user after the view has changed, for example by specifying the eye that the view is relevant to, and the vertices of a visibility mask that defines the visible part of the view. This enables performance improvements by allowing the browser to draw only the visible part of the updated view.

An `XRVisibilityMaskChangeEvent` object is made available as the event object of a [visibilitymaskchange](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/visibilitymaskchange_event) event, fired each time the portion of the view displayed to the user changes to provide new information to update the view.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent)

## Constructor

- [XRVisibilityMaskChangeEvent()](Web-API-XRVisibilityMaskChangeEvent-XRVisibilityMaskChangeEvent--1d2e1448f8.md) *[experimental]*
  - : Creates and returns a new `XRVisibilityMaskChangeEvent` object.

## Instance properties

_In addition to properties inherited from its parent interface, [Event](Web-API-Event--dafe6b375e.md), `XRVisibilityMaskChangeEvent` provides the following:_

- [eye](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/eye) *[read-only]* *[experimental]*
  - : The eye the mask applies to.
- [index](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/index) *[read-only]* *[experimental]*
  - : The index of the current [XRView](Web-API-XRView--69bbf910d9.md) in the [XRViewerPose.views](Web-API-XRViewerPose-views--53b9958a27.md) array.
- [indices](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/indices) *[read-only]* *[experimental]*
  - : Specifies the index position of each coordinate pair (not individual array index) inside the [`vertices`](Web-API-XRVisibilityMaskChangeEvent-vertices--69f660f4e8.md) array that define the triangles used to draw the currently visible part of the scene displayed in the [XRView](Web-API-XRView--69bbf910d9.md).
- [session](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/session) *[read-only]* *[experimental]*
  - : The [XRSession](Web-API-XRSession--dbffcc4638.md) to which the event belongs.
- [vertices](Web-API-XRVisibilityMaskChangeEvent-vertices--69f660f4e8.md) *[read-only]* *[experimental]*
  - : An array representing the set of possible coordinate values that may be used in a visibility mask. If this array is empty, the whole region of the `XRView` will be drawn.

## Instance methods

_While `XRSessionEvent` defines no methods, it inherits methods from its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Examples

### Three.js example

This snippet shows how `visibilitymaskchange` might be used to draw only the visible portion of the `XRView` in a Three.js application. The new view must be drawn using the [XRView.projectionMatrix](https://developer.mozilla.org/en-US/docs/Web/API/XRView/projectionMatrix) of the relevant `XRView` and a default [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md).

```js
session.addEventListener("visibilitymaskchange", onVisibilityMaskChange);

function onVisibilityMaskChange(event) {
  const geometry = new BufferGeometry();
  geometry.setIndex(new BufferAttribute(event.indices, 1));
  const vertices = new Float32Array((event.vertices.length / 2) * 3);
  let x = 0,
    y = 0;
  while (x < event.vertices.length) {
    vertices[y++] = event.vertices[x++];
    vertices[y++] = event.vertices[x++];
    vertices[y++] = -1;
  }

  geometry.setAttribute("position", new BufferAttribute(vertices, 3));

  const mask = event.eye === "left" ? leftEyeMask : rightEyeMask;
  const matrix = cameras[event.eye === "left" ? 0 : 1].projectionMatrix;
  mask.geometry = geometry;
  mask.material = new ShaderMaterial({
    vertexShader: _visibility_mask_vertex,
    fragmentShader: _visibility_mask_fragment,
    uniforms: {
      clipMatrix: { value: matrix },
    },
  });

  maskScene = new Scene();
  maskScene.add(leftEyeMask);
  maskScene.add(rightEyeMask);
}
```

The code snippet is taken from [this fork of WebXRManager.js](https://github.com/cabanier/three.js/blob/78a3227d95fc29e001d8cd139504c643987430c5/src/renderers/webxr/WebXRManager.js).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent)
