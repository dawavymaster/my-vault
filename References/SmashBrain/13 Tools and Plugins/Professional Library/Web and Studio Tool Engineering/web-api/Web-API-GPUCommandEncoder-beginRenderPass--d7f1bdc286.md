---
title: 'MDN — GPUCommandEncoder: beginRenderPass() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/beginRenderPass
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f6fc796b5943c8a3889ec92d55f47e6d0f2a8b46ca185854805503e8ba04d9b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1571
---

# MDN — GPUCommandEncoder: beginRenderPass() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/beginRenderPass) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/beginrenderpass/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/beginrenderpass/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUCommandEncoder.beginRenderPass`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`beginRenderPass()`** method of the
[GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) interface starts encoding a render pass, returning a [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) that can be used to control rendering.

## Syntax

```js-nolint
beginRenderPass(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `colorAttachments`
      - : An array of objects (see [Color attachment object structure](#color_attachment_object_structure)) defining the color attachments that will be output to when executing this render pass.
    - `depthStencilAttachment` *[optional]*
      - : An object (see [Depth/stencil attachment object structure](#depthstencil_attachment_object_structure)) defining the depth/stencil attachment that will be output to and tested against when executing this render pass.
    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `maxDrawCount` *[optional]*
      - : A number indicating the maximum number of draw calls that will be done in the render pass. This is used by some implementations to size work injected before the render pass. You should keep the default value — 50000000 — unless you know that more draw calls will be done.
    - `occlusionQuerySet` *[optional]*
      - : The [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) that will store the occlusion query results for this pass.
    - `timestampWrites` *[optional]*
      - : An array of objects defining where and when timestamp query values will be written for this pass. These objects have the following properties:
        - `querySet`
          - : A [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) of type `"timestamp"` that the timestamp query results will be written to.
        - `beginningOfPassWriteIndex`
          - : A number specifying the query index in `querySet` where the timestamp at the beginning of the render pass will be written. This is optional - if not defined, no timestamp will be written for the beginning of the pass.
        - `endOfPassWriteIndex`
          - : A number specifying the query index in `querySet` where the timestamp at the end of the render pass will be written. This is optional - if not defined, no timestamp will be written for the end of the pass.

        > [!NOTE]
        > The `timestamp-query` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) needs to be enabled to use timestamp queries. Timestamp query values are written in nanoseconds, but how the value is determined is implementation-defined.

### Color attachment object structure

Color attachment objects can have the following properties:

- `clearValue` *[optional]*
  - : A color value to clear the `view` texture to, prior to executing the render pass. This value is ignored if `loadOp` is not set to `"clear"`. `clearValue` takes an array or object representing the four color components `r`, `g`, `b`, and `a` as decimals.

    For example, you can pass an array like `[0.0, 0.5, 1.0, 1.0]`, or its equivalent object `{ r: 0.0, g: 0.5, b: 1.0, a: 1.0 }`.

    If `clearValue` is omitted, it defaults to `{ r: 0, g: 0, b: 0, a: 0 }`.

- `depthSlice` *[optional]*
  - : A number representing the index of the 3D depth slice that will be output to for this color attachment, in the case of a 3D [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView) `view`. When specified, this allows WebGPU to render directly to slices of 3D textures within render passes.

- `loadOp`
  - : An enumerated value indicating the load operation to perform on `view` prior to executing the render pass. Possible values are:
    - `"clear"`: Loads the `clearValue` for this attachment into the render pass.
    - `"load"`: Loads the existing value for this attachment into the render pass.

    > [!NOTE]
    > It is recommended to always use `"clear"` in cases where the initial value doesn't matter, as it will give better performance on some devices such as mobiles.

- `storeOp`
  - : An enumerated value indicating the store operation to perform on `view` after executing the render pass. Possible values are:
    - `"discard"`: Discards the resulting value of the render pass for this attachment.
    - `"store"`: Stores the resulting value of the render pass for this attachment.
- `resolveTarget` *[optional]*
  - : An object representing the texture subresource that will receive the resolved output for this color attachment if `view` is multisampled. This can be one of the following:
    - [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView)
    - [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md): Can be used in place of a `GPUTextureView`, provided a default view is desired. When used in this context, `GPUTexture` is equivalent to a `GPUTextureView` object created using a [GPUTexture.createView()](Web-API-GPUTexture-createView--b9de29d915.md) call with no argument specified.
- `view`
  - : An object representing the texture subresource that will be output to for this color attachment. This can be one of the following:
    - [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView)
    - [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md): Can be used in place of a `GPUTextureView`, provided a default view is desired. When used in this context, `GPUTexture` is equivalent to a `GPUTextureView` object created using a [GPUTexture.createView()](Web-API-GPUTexture-createView--b9de29d915.md) call with no argument specified.

    > [!NOTE]
    > Each color or depth/stencil attachment must be a unique texture subresource, and texture subresources used as attachments cannot be used inside the render pass.

### Depth/stencil attachment object structure

The `depthStencilAttachment` object can have the following properties:

- `depthClearValue` *[optional]*
  - : A number indicating the value to clear `view`'s depth component prior to executing the render pass. This is ignored if `depthLoadOp` is not set to `"clear"`.

    The value must be between 0.0 and 1.0, inclusive.

- `depthLoadOp` *[optional]*
  - : An enumerated value indicating the load operation to perform on `view`'s depth component prior to executing the render pass. Possible values are:
    - `"clear"`: Loads the `clearValue` for this attachment into the render pass.
    - `"load"`: Loads the existing value for this attachment into the render pass.

    > [!NOTE]
    > It is recommended to always use `"clear"` in cases where the initial value doesn't matter, as it will give better performance on some devices such as mobiles.

- `depthReadOnly` *[optional]*
  - : A boolean. Setting the value to `true` causes the depth component of `view` to be read-only. If `depthReadOnly` is omitted, it defaults to `false`.
- `depthStoreOp` *[optional]*
  - : An enumerated value indicating the store operation to perform on `view`'s depth component after executing the render pass. Possible values are:
    - `"discard"`: Discards the resulting value of the render pass for this attachment.
    - `"store"`: Stores the resulting value of the render pass for this attachment.
- `stencilClearValue` *[optional]*
  - : A number indicating the value to clear `view`'s stencil component to prior to executing the render pass. This is ignored if `stencilLoadOp` is not set to `"clear"`.

    If `stencilClearValue` is omitted, it defaults to 0.

- `stencilLoadOp` *[optional]*
  - : An enumerated value indicating the load operation to perform on `view`'s stencil component prior to executing the render pass. Possible values are:
    - `"clear"`: Loads the `clearValue` for this attachment into the render pass.
    - `"load"`: Loads the existing value for this attachment into the render pass.

    > [!NOTE]
    > It is recommended to always use `"clear"` in cases where the initial value doesn't matter, as it will give better performance on some devices such as mobiles.

- `stencilReadOnly` *[optional]*
  - : A boolean. Setting the value to `true` causes the stencil component of `view` to be read-only. If `stencilReadOnly` is omitted, it defaults to `false`.
- `stencilStoreOp` *[optional]*
  - : An enumerated value indicating the store operation to perform on `view`'s stencil component after executing the render pass. Possible values are:
    - `"discard"`: Discards the resulting value of the render pass for this attachment.
    - `"store"`: Stores the resulting value of the render pass for this attachment.
- `view`
  - : An object representing the texture subresource that will be output to and read from for this depth/stencil attachment. This can be one of the following:
    - [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView)
    - [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md): Can be used in place of a `GPUTextureView`, provided a default view is desired. When used in this context, `GPUTexture` is equivalent to a `GPUTextureView` object created using a [GPUTexture.createView()](Web-API-GPUTexture-createView--b9de29d915.md) call with no argument specified.

### Return value

A [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) object instance.

### Validation

The following criteria must be met when calling **`beginRenderPass()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) is returned.

General:

- `colorAttachments.length` is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxColorAttachments` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- If `colorAttachments` contains only `null` values, `depthStencilAttachment` is provided.
- All `view`s in `colorAttachments` and `depthStencilAttachment` have equal [GPUTexture.sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) values and render extents ([GPUTexture.height](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/height), [GPUTexture.width](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/width), and [GPUTexture.depthOrArrayLayers](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/depthOrArrayLayers)).
- If `occlusionQuerySet` is set, the referenced [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) has a `type` of `"occlusion"`.

For color attachment objects

- The `view` is renderable, and the `view`'s format (i.e., specified in the descriptor of the originating [GPUTexture.createView()](Web-API-GPUTexture-createView--b9de29d915.md) call) is a color renderable format.
- If `resolveTarget` is provided:
  - The `view`'s originating [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md)'s [sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) is greater than 1.
  - The `resolveTarget`'s originating [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md)'s [sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) is 1.
  - `resolveTarget` is renderable.
  - The sizes of the subresources that `view` and `resolveTarget` provide a view of match.
  - `view`'s and `resolveTarget`'s formats match.
- [Color attachments bytes per sample](https://gpuweb.github.io/gpuweb/#abstract-opdef-validating-gpurenderpassdescriptors-color-attachment-bytes-per-sample) is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxColorAttachmentBytesPerSample` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- If the [`usage`](Web-API-GPUTexture-createView--b9de29d915.md) of the `GPUTexture.createView()` operation that created the associated view includes the `TRANSIENT_ATTACHMENT` bit:
  - `loadOp` is `"clear"`.
  - `storeOp` is `"discard"`.

For depth/stencil attachment objects:

- The `view` is renderable, and its format is a [depth-or-stencil](https://gpuweb.github.io/gpuweb/#depth-or-stencil-format) format.
- If `depthLoadOp` is set to `"clear"`, a valid `depthClearValue` is provided.
- If `view`'s format is a combined depth-or-stencil format, `depthReadOnly` matches `stencilReadOnly`.
- If `view`'s format has a depth aspect, and `depthReadOnly` is `false`, `depthLoadOp` and `depthStoreOp` are provided.
- If `view`'s format has a depth aspect, and `depthReadOnly` is `true`, `depthLoadOp` and `depthStoreOp` are not provided.
- If `view`'s format has a stencil aspect, and `stencilReadOnly` is `false`, `stencilLoadOp` and `stencilStoreOp` are provided.
- If `view`'s format has a stencil aspect, and `stencilReadOnly` is `true`, `stencilLoadOp` and `stencilStoreOp` are not provided.
- If the [`usage`](Web-API-GPUTexture-createView--b9de29d915.md) of the `GPUTexture.createView()` operation that created the associated view includes the `TRANSIENT_ATTACHMENT` bit:
  - If `view`'s format has a depth aspect:
    - `depthLoadOp` is `"clear"`.
    - `depthStoreOp` is `"discard"`.
  - If `view`'s format has a stencil aspect:
    - `stencilLoadOp` is `"clear"`.
    - `stencilStoreOp` is `"discard"`.

For timestamp queries:

- The `timestamp-query` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) is enabled in the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md).

## Examples

In our [basic render demo](https://mdn.github.io/dom-examples/webgpu-render-demo/), a number of commands are recorded via a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md). These commands originate from the [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) created via `beginRenderPass()` :

```js
// …

// Create GPUCommandEncoder
const commandEncoder = device.createCommandEncoder();

// Create GPURenderPassDescriptor to tell WebGPU which texture to draw into, then initiate render pass

const renderPassDescriptor = {
  colorAttachments: [
    {
      clearValue: clearColor,
      loadOp: "clear",
      storeOp: "store",
      view: context.getCurrentTexture().createView(),
    },
  ],
};

const passEncoder = commandEncoder.beginRenderPass(renderPassDescriptor);

// Draw a triangle

passEncoder.setPipeline(renderPipeline);
passEncoder.setVertexBuffer(0, vertexBuffer);
passEncoder.draw(3);

// End the render pass

passEncoder.end();

device.queue.submit([commandEncoder.finish()]);

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/beginRenderPass)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/beginRenderPass)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
