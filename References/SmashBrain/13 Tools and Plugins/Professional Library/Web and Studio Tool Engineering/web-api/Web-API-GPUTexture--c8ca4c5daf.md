---
title: MDN — GPUTexture
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d7ad75a4673544056f222637008bb7817e0ea89379d999e2d888e876adefb689
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — GPUTexture

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice: createTexture() method](Web-API-GPUDevice-createTexture--3b462893a9.md) · [GPUQueue: copyExternalImageToTexture() method](Web-API-GPUQueue-copyExternalImageToTexture--423aa5b3e9.md) · [GPUTexture: createView() method](Web-API-GPUTexture-createView--b9de29d915.md) · [GPUTexture: usage property](Web-API-GPUTexture-usage--cf399094dd.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gputexture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gputexture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUTexture`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUTexture`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) represents a container used to store 1D, 2D, or 3D arrays of data, such as images, to use in GPU rendering operations.

A `GPUTexture` object instance is created using the [GPUDevice.createTexture()](Web-API-GPUDevice-createTexture--3b462893a9.md) method.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture)

## Instance properties

- [depthOrArrayLayers](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/depthOrArrayLayers) *[read-only]*
  - : A number representing the depth or layer count of the `GPUTexture` (pixels, or number of layers).
- [dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) *[read-only]*
  - : An enumerated value representing the dimension of the set of texels for each `GPUTexture` subresource.
- [format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format) *[read-only]*
  - : An enumerated value representing the format of the `GPUTexture`. See the [Texture formats](https://gpuweb.github.io/gpuweb/#enumdef-gputextureformat) section of the specification for all the possible values. Also see [Tier 1 and Tier 2 texture formats](Web-API-GPUDevice-createTexture--3b462893a9.md).
- [height](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/height) *[read-only]*
  - : A number representing the height of the `GPUTexture` in pixels.
- [label](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/label)
  - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
- [mipLevelCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/mipLevelCount) *[read-only]*
  - : A number representing the number of mip levels of the `GPUTexture`.
- [sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) *[read-only]*
  - : A number representing the sample count of the `GPUTexture`.
- [usage](Web-API-GPUTexture-usage--cf399094dd.md) *[read-only]*
  - : The [bitwise flags](https://developer.mozilla.org/en-US/docs/Glossary/bitwise%20flags) representing the allowed usages of the `GPUTexture`.
- [width](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/width) *[read-only]*
  - : A number representing the width of the `GPUTexture` in pixels.

## Instance methods

- [createView()](Web-API-GPUTexture-createView--b9de29d915.md)
  - : Creates a [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView) representing a specific view of the `GPUTexture`.
- [destroy()](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/destroy)
  - : Destroys the `GPUTexture`.

## Examples

In the WebGPU samples [Textured Cube sample](https://webgpu.github.io/webgpu-samples/samples/texturedCube/), a texture to use on the faces of a cube is created by:

- Loading the image into an [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) and creating an image bitmap using [createImageBitmap()](Web-API-Window-createImageBitmap--1065e2af18.md).
- Creating a new `GPUTexture` using `createTexture()`.
- Copying the image bitmap into the texture using [GPUQueue.copyExternalImageToTexture()](Web-API-GPUQueue-copyExternalImageToTexture--423aa5b3e9.md).

```js
// …
let cubeTexture;
{
  const img = document.createElement("img");

  img.src = new URL(
    "../../../assets/img/Di-3d.png",
    import.meta.url,
  ).toString();

  await img.decode();

  const imageBitmap = await createImageBitmap(img);

  cubeTexture = device.createTexture({
    size: [imageBitmap.width, imageBitmap.height, 1],
    format: "rgba8unorm",
    usage:
      GPUTextureUsage.TEXTURE_BINDING |
      GPUTextureUsage.COPY_DST |
      GPUTextureUsage.RENDER_ATTACHMENT,
  });

  device.queue.copyExternalImageToTexture(
    { source: imageBitmap },
    { texture: cubeTexture },
    [imageBitmap.width, imageBitmap.height],
  );
}
// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
