---
title: 'MDN — GPUDevice: importExternalTexture() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/importExternalTexture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a71c2aced80e3deb720b527da7574bb67cb345259c3735e67ab520e5a2e8514d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
---

# MDN — GPUDevice: importExternalTexture() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroup() method](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/importExternalTexture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/importexternaltexture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/importexternaltexture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.importExternalTexture`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`importExternalTexture()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface takes an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) or a [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) object as an input and returns a [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture) wrapper object containing a snapshot of the video that can be used as a frame in GPU rendering operations.

## Syntax

```js-nolint
importExternalTexture(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `colorSpace` *[optional]*
      - : An enumerated value specifying the color space to use for the video frame. Possible values are `"srgb"` and `"display-p3"`. If omitted, `colorSpace` defaults to `"srgb"`.
    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `source`
      - : The [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) or [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) source of the video snapshot.

### Return value

A [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture) object instance.

Note that the moment when the [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture) object expires (is destroyed) depends on what its source is:

- [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture) objects with an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) source expire as soon as they are used (for example in a bind group).
- [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture) objects with a [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) source expire only when the `VideoFrame` is closed, for example via a [VideoFrame.close()](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/close) call.

### Validation

The following criteria must be met when calling **`importExternalTexture()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture) object is returned:

- The video snapshot is usable (e.g., the video source is loaded properly, and doesn't have a width or height of 0).

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the video source data is cross-origin.

## Examples

In the WebGPU samples [Video Uploading sample](https://webgpu.github.io/webgpu-samples/samples/videoUploading/), an `importExternalTexture()` call is used as the value of a bind group entry `resource`, specified when creating a [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) via a [GPUDevice.createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) call:

```js
// …

const uniformBindGroup = device.createBindGroup({
  layout: pipeline.getBindGroupLayout(0),
  entries: [
    {
      binding: 1,
      resource: sampler,
    },
    {
      binding: 2,
      resource: device.importExternalTexture({
        source: video,
      }),
    },
  ],
});

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/importExternalTexture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/importExternalTexture)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
