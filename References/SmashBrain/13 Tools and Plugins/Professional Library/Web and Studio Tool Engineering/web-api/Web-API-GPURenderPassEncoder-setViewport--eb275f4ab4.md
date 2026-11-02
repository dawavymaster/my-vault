---
title: 'MDN — GPURenderPassEncoder: setViewport() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setViewport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d9e4d91d2167761566fc2a069b15b756db96abcf408795319f553d505d61c59d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 311
---

# MDN — GPURenderPassEncoder: setViewport() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) · [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setViewport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderpassencoder/setviewport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderpassencoder/setviewport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPURenderPassEncoder.setViewport`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`setViewport()`** method of the
[GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) interface sets the viewport used during the rasterization stage to linearly map from normalized device coordinates to viewport coordinates.

## Syntax

```js-nolint
setViewport(x, y, width, height, minDepth, maxDepth)
```

### Parameters

- `x`
  - : A number representing the minimum X value of the viewport, in pixels.
- `y`
  - : A number representing the minimum Y value of the viewport, in pixels.
- `width`
  - : A number representing the width of the viewport, in pixels.
- `height`
  - : A number representing the height of the viewport, in pixels.
- `minDepth`
  - : A number representing the minimum depth value of the viewport.
- `maxDepth`
  - : A number representing the maximum depth value of the viewport.

> [!NOTE]
> If a `setViewport()` call is not made, the default values are `(0, 0, attachment width, attachment height, 0, 1)` for each render pass.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`setViewport()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) becomes invalid:

- `x`, `y`, `width`, and `height` are all greater than or equal to 0.
- `x` + `width` is less than or equal to the width of the render pass's render attachments (see note below).
- `y` + `height` is less than or equal to the height of the render pass's render attachments (see note below).
- `minDepth` and `maxDepth` are both inside the range 0.0–1.0 inclusive.
- `minDepth` is less than `maxDepth`.

> [!NOTE]
> See the color and depth/stencil attachments specified in the descriptor of [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md); the width and height are based on that of the [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) that their `view`s originate from.

## Examples

### Basic snippet

In a typical canvas render, the following could be used to halve the width and height of the rendered graphics:

```js
passEncoder.setViewport(0, 0, canvas.width / 2, canvas.height / 2, 0, 1);
```

### In context

In the WebGPU Samples [reversedZ example](https://webgpu.github.io/webgpu-samples/samples/reversedZ/), `setViewport` is used several times to set the viewport for the different render passes. Study the example code listing for the full context.

For example:

```js
// …

colorPass.setViewport(
  (canvas.width * m) / 2,
  0,
  canvas.width / 2,
  canvas.height,
  0,
  1,
);

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setViewport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setViewport)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
