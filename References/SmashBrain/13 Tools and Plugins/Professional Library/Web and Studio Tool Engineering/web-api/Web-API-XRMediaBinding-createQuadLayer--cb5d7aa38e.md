---
title: 'MDN — XRMediaBinding: createQuadLayer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createQuadLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2f9d9bcc01554efefe0bea5817b1771a8602d2f4b23943ab2ef78173e1126c31
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 315
upstream_status:
- experimental
---

# MDN — XRMediaBinding: createQuadLayer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) · [XRSession: updateRenderState() method](Web-API-XRSession-updateRenderState--ef80f775a5.md) · [XRSpace](Web-API-XRSpace--ea67420025.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createQuadLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrmediabinding/createquadlayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrmediabinding/createquadlayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRMediaBinding.createQuadLayer`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createQuadLayer)

The **`createQuadLayer()`** method of the [XRMediaBinding](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding) interface returns an [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md) object which is a layer that takes up a flat rectangular space in the virtual environment.

## Syntax

```js-nolint
createQuadLayer(video, options)
```

### Parameters

- `video`
  - : An [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) to display.
- `options`
  - : An object to configure the [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md). The object can have the following properties and `space` is required:
    - `height` *[optional]*
      - : A number specifying the height of the layer.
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
    - `space` **Required**
      - : An [XRSpace](Web-API-XRSpace--ea67420025.md) object defining the layer's spatial relationship with the user's physical environment.
    - `transform` *[optional]*
      - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object defining the offset and orientation relative to `space`.
    - `width` *[optional]*
      - : A number specifying the width of the layer.

### Return value

An [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md) object.

## Examples

### Creating an `XRQuadLayer` to display a video

Create an [XRMediaBinding](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding) and use an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) that is passed into `createQuadLayer()`. Configure the quad layer using the options listed above and present the layer to the XR device by adding it to the `layers` render state in [XRSession.updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md).

```js
function onXRSessionStarted(xrSession) {
  const xrMediaBinding = new XRMediaBinding(xrSession);
  const video = document.createElement("video");
  video.src = "just-fascination.mp4";

  const videoLayer = xrMediaBinding.createQuadLayer(video, {
    space: xrReferenceSpace,
  });

  xrSession.updateRenderState({
    layers: [videoLayer],
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createQuadLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRMediaBinding/createQuadLayer)

## See also

- [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md)
