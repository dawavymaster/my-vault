---
title: 'MDN — GPUCanvasContext: configure() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext/configure
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a1c1012a01b24c46d9a15aca81b1dafb0bbabcdd70587cb3785b3b46c6d70f31
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 648
---

# MDN — GPUCanvasContext: configure() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPUCommandEncoder: copyTextureToBuffer() method](Web-API-GPUCommandEncoder-copyTextureToBuffer--bc2365e822.md) · [GPUCommandEncoder: copyTextureToTexture() method](Web-API-GPUCommandEncoder-copyTextureToTexture--a79ce8990b.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroup() method](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext/configure) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucanvascontext/configure/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucanvascontext/configure/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUCanvasContext.configure`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`configure()`** method of the
[GPUCanvasContext](https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext) interface configures the context to use for rendering with a given [GPUDevice](Web-API-GPUDevice--6523c7f14a.md). When called the canvas will initially be cleared to transparent black.

## Syntax

```js-nolint
configure(configuration)
```

### Parameters

- `configuration`
  - : An object containing the following properties:
    - `alphaMode` *[optional]*
      - : An enumerated value that specifies the effect that alpha values will have on the content of textures returned by [getCurrentTexture()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext/getCurrentTexture) when read, displayed, or used as an image source. Possible values are:
        - `opaque`: Alpha values are ignored — if a texture is not already opaque, the alpha channel is cleared to 1.0 when it is used as an image source or displayed to the screen. This is the default value.
        - `premultiplied`: Color values are premultiplied by their alpha value. For example, 100% red at 50% alpha is `[0.5, 0, 0, 0.5]`.
    - `colorSpace` *[optional]*
      - : The color space that values written into textures returned by `getCurrentTexture()` should be displayed with. Possible values are `srgb` (the default) and `display-p3`.
    - `device`
      - : The [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) that the rendering information for the context will come from.
    - `format`
      - : The format that textures returned by `getCurrentTexture()` will have. This can be `bgra8unorm`, `rgba8unorm`, or `rgba16float`. The optimal canvas texture format for the current system can be returned by [GPU.getPreferredCanvasFormat()](https://developer.mozilla.org/en-US/docs/Web/API/GPU/getPreferredCanvasFormat). Using this is recommended — if you don't use the preferred format when configuring the canvas context, you may incur additional overhead, such as additional texture copies, depending on the platform.

    - `toneMapping` *[optional]*
      - : An object specifying parameters that define the tone mapping for the context — how the content of associated textures are to be displayed. This allows WebGPU to draw colors brighter than `white` (`#FFFFFF`). Possible properties are:
        - `mode` *[optional]*
          - : An enumerated value specifying the tone mapping mode for the canvas. Possible values include:
            - `standard`
              - : The default value. Restricts rendered content to the Standard Dynamic Range (SDR) of the display. This mode is accomplished by clamping all color values in the color space of the screen to the `[0, 1]` interval.
            - `extended`
              - : Allows content to be rendered in the full High Dynamic Range (HDR) of the display, where available. HDR mode allows a wider range of colors and brightness levels to be displayed, with more precise instructions as to what color should be displayed in each case. This mode matches `"standard"` in the `[0, 1]` range of the screen. Clamping or projection is done to the extended dynamic range of the screen but not `[0, 1]`.

    - `usage` *[optional]*
      - : [Bitwise flags](https://developer.mozilla.org/en-US/docs/Glossary/Bitwise%20flags) specifying the allowed usage for textures returned by `getCurrentTexture()`. Possible values are:
        - `GPUTextureUsage.COPY_SRC`: The texture can be used as the source of a copy operation, for example the source argument of a [GPUCommandEncoder.copyTextureToBuffer()](Web-API-GPUCommandEncoder-copyTextureToBuffer--bc2365e822.md) call.
        - `GPUTextureUsage.COPY_DST`: The texture can be used as the destination of a copy/write operation, for example the destination argument of a [GPUCommandEncoder.copyTextureToTexture()](Web-API-GPUCommandEncoder-copyTextureToTexture--a79ce8990b.md) call.
        - `GPUTextureUsage.RENDER_ATTACHMENT`: The texture can be used as a color attachment in a render pass, for example in a color attachment view in a [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) call. `GPUTextureUsage.RENDER_ATTACHMENT` is the default `usage`, but note that it is not automatically included if a different value is explicitly set; in such cases you need to include it in addition.
        - `GPUTextureUsage.TEXTURE_BINDING`: The texture can be bound for use as a sampled texture in a shader, for example in a bind group entry in a [GPUDevice.createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) call.
        - `GPUTextureUsage.STORAGE_BINDING`: The texture can be bound for use as a storage texture in a shader, for example in a bind group entry in a [GPUDevice.createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) call.

        Note that multiple possible usages can be specified using the [bitwise OR operator](../web-javascript/Web-JavaScript-Reference-Operators-Bitwise_OR--712870fc22.md). For example, `usage: GPUTextureUsage.COPY_SRC | GPUTextureUsage.RENDER_ATTACHMENT`.

    - `viewFormats` *[optional]*
      - : An array of formats that views created from textures returned by `getCurrentTexture()` may use. See [Texture Formats](https://gpuweb.github.io/gpuweb/#texture-formats) for all the possible values.

### Return value

None (`undefined`).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `usage` includes the `TRANSIENT_ATTACHMENT` bit.

## Examples

### Basic usage

```js
const canvas = document.querySelector("#gpuCanvas");
const context = canvas.getContext("webgpu");

context.configure({
  device,
  format: navigator.gpu.getPreferredCanvasFormat(),
  alphaMode: "premultiplied",
});
```

### HDR `toneMapping` demos

See the [Particles (HDR)](https://webgpu.github.io/webgpu-samples/?sample=particles) sample and [HDR support](https://ccameron-chromium.github.io/webgpu-hdr/example.html) test.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext/configure)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext/configure)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
