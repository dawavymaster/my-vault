---
title: 'MDN — XRView: transform property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRView/transform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4c55b69d91f1e87d19d8fd738f4319dcd88266f6e5eaaed1ea4a8228c1fdc971
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 483
upstream_status:
- experimental
---

# MDN — XRView: transform property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: viewport() method](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRFrame: getViewerPose() method](Web-API-XRFrame-getViewerPose--df6a05107d.md) · [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) · [XRRigidTransform: inverse property](Web-API-XRRigidTransform-inverse--fac33e34ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRView/transform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrview/transform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrview/transform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRView.transform`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRView/transform)*[secure context required]*

The read-only **`transform`** property of the
[XRView](Web-API-XRView--69bbf910d9.md) interface is an [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object which
provides the position and orientation of the viewpoint relative to the
[XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) specified when the
[XRFrame.getViewerPose()](Web-API-XRFrame-getViewerPose--df6a05107d.md) method was called to obtain the view object.

With the `transform`, you can then position the view as a camera within the
3D scene. If you instead need the more traditional view matrix, you can get using
`view.transform.inverse.matrix`; this gets the underlying
[matrix](Web-API-XRRigidTransform-matrix--e0c7f38821.md) of the transform's
[inverse](Web-API-XRRigidTransform-inverse--fac33e34ee.md).

## Value

A [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object specifying the position and orientation of the
viewpoint represented by the `XRView`.

## Examples

For each view making up the presented scene, the view's `transform`
represents the position and orientation of the viewer or camera relative to the
reference space's origin. You can then use the inverse of this matrix to transform the
objects in your scene to adjust their placement and orientation to simulate the viewer's
movement through space.

In this example, we see an outline of a code fragment used while rendering an
[XRFrame](Web-API-XRFrame--5189242084.md), which makes use of the view transform to place objects in the
world during rendering.

```js
const modelViewMatrix = mat4.create();
const normalMatrix = mat4.create();

for (const view of pose.views) {
  const viewport = glLayer.getViewport(view);
  gl.viewport(viewport.x, viewport.y, viewport.width, viewport.height);

  for (const obj of world.objects) {
    mat4.multiply(modelViewMatrix, view.transform.inverse.matrix, obj.matrix);
    mat4.invert(normalMatrix, modelViewMatrix);
    mat4.transpose(normalMatrix, normalMatrix);

    obj.render(modelViewMatrix, normalMatrix);
  }
}
```

Two matrices are created outside the rendering loop; this avoids repeatedly allocating
and deallocating the matrices, and generally reduces overhead by reusing the same matrix
for each object rendered.

Then we iterate over each [XRView](Web-API-XRView--69bbf910d9.md) found in the
[XRViewerPose](Web-API-XRViewerPose--271fc75230.md)'s list of [views](Web-API-XRViewerPose-views--53b9958a27.md). There
will usually be two: one for the left eye and one for the right, but there may be only
one if in monoscopic mode. Currently, WebXR doesn't support more than two views per
pose, although room has been left to extend the specification to support that in the
future with some additions to the API.

For each view, we obtain its viewport and pass that to WebGL using
[gl.viewport()](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md). For the left eye, this
will be the left half of the canvas, while the right eye will use the right half.

Then we iterate over each object that makes up the scene. Each object's model view
matrix is computed by multiplying its own matrix which describes the object's own
position and orientation by the additional position and orientation adjustments needed
to match the camera's movement. To convert the "camera focused" transform matrix into an
"object focused" transform, we use the transform's inverse, thus taking the matrix
returned by [view.transform.inverse.matrix](Web-API-XRRigidTransform-matrix--e0c7f38821.md). The
resulting model view matrix will apply all the transforms needed to move and rotate the
object based on the relative positions of the object and the camera. This will simulate
the movement of the camera even though we're actually moving the object.

We then compute the normals for the model view matrix by inverting it, then transposing
it.

Finally, we call the object's `render()` routine, passing along the
`modelViewMatrix` and `normalMatrix` so the renderer can place and
light the object properly.

> [!NOTE]
> This example is derived from a larger example…
> **<<<--- finish and add link --->>>**

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRView/transform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRView/transform)
