---
title: 'MDN — XRMediaBinding: createCylinderLayer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createCylinderLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6b85cc1918300ec7a4d424a996de262646aac4c8f35b9f6e1867ab9f7a05c376
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 371
upstream_status:
- experimental
---

# MDN — XRMediaBinding: createCylinderLayer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) · [XRSession: updateRenderState() method](Web-API-XRSession-updateRenderState--ef80f775a5.md) · [XRSpace](Web-API-XRSpace--ea67420025.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createCylinderLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrmediabinding/createcylinderlayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrmediabinding/createcylinderlayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRMediaBinding.createCylinderLayer`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createCylinderLayer)

The **`createCylinderLayer()`** method of the [XRMediaBinding](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding) interface returns an [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) object which is a layer that takes up a curved rectangular space in the virtual environment.

## Syntax

```js-nolint
createCylinderLayer(video, options)
```

### Parameters

- `video`
  - : An [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) to display.
- `options`
  - : An object to configure the [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md). The object can have the following properties and `space` is required:
    - `aspectRatio` *[optional]*
      - : A number indicating the ratio of the visible cylinder section. It is the ratio of the width of the visible section of the cylinder divided by its height. The width is calculated by multiplying the `radius` with the `centralAngle`.
    - `centralAngle` *[optional]*
      - : A number indicating the angle in radians of the visible section of the cylinder. Default value: `0.78539` (π / 4).
    - `invertStereo` *[optional]*
      - : A boolean specifying if the natural location of each view in the video should be inverted. By default `false`.
    - `layout` *[optional]*
      - : A string indicating the layout of the video. Possible values:
        - `default`
          - : The layer accommodates all views of the session.
        - `mono`
          - : A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated and presented to both eyes.
        - `stereo`
          - : The user agent decides how it allocates the [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) (one or two) and the layout (top/bottom or left/right). It is recommended to use the `texture-array` texture type for `stereo` layouts.
        - `stereo-left-right`
          - : A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated. Left eye gets the left area of the texture, right eye the right. This layout is designed to minimize draw calls for content that is already in stereo (for example stereo videos or images).
        - `stereo-top-bottom`
          - : A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated. Left eye gets the top area of the texture, right eye the bottom. This layout is designed to minimize draw calls for content that is already in stereo (for example stereo videos or images).
            The default value is `mono`.
    - `radius` *[optional]*
      - : A number indicating the radius of the cylinder. Default value `2.0`.
    - `space` **Required**
      - : An [XRSpace](Web-API-XRSpace--ea67420025.md) object defining the layer's spatial relationship with the user's physical environment.
    - `transform` *[optional]*
      - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object defining the offset and orientation relative to `space`.

### Return value

An [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) object.

## Examples

### Creating an `XRCylinderLayer` to display a video

Create an [XRMediaBinding](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding) and use an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) that is passed into `createCylinderLayer()`. Configure the quad layer using the options listed above and present the layer to the XR device by adding it to the `layers` render state in [XRSession.updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md).

```js
function onXRSessionStarted(xrSession) {
  const xrMediaBinding = new XRMediaBinding(xrSession);
  const video = document.createElement("video");
  video.src = "just-fascination.mp4";

  const videoLayer = xrMediaBinding.createCylinderLayer(video, {
    space: xrReferenceSpace,
  });

  xrSession.updateRenderState({
    layers: [videoLayer],
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createCylinderLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createCylinderLayer)

## See also

- [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md)
