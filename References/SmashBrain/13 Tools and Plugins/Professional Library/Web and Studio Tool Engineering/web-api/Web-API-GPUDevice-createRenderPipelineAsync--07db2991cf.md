---
title: 'MDN — GPUDevice: createRenderPipelineAsync() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createRenderPipelineAsync
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 166c566bd7c64f1cf0db606543905523b9e8e34db6c5c26883d99e29daa0b677
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 454
---

# MDN — GPUDevice: createRenderPipelineAsync() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createRenderPipeline() method](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) · [GPUPipelineError: GPUPipelineError() constructor](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md) · [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createRenderPipelineAsync) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createrenderpipelineasync/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createrenderpipelineasync/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createRenderPipelineAsync`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createRenderPipelineAsync()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPURenderPipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPipeline), which can control the vertex and fragment shader stages and be used in a [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) or [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md), once the pipeline can be used without any stalling.

> [!NOTE]
> It is generally preferable to use this method over [GPUDevice.createRenderPipeline()](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) whenever possible, as it prevents blocking of GPU operation execution on pipeline compilation.

## Syntax

```js-nolint
createRenderPipelineAsync(descriptor)
```

### Parameters

- `descriptor`
  - : See the descriptor definition for the [`GPUDevice.createRenderPipeline()`](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) method.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPURenderPipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPipeline) object instance when the created pipeline is ready to be used without additional delay.

### Validation

If pipeline creation fails and the resulting pipeline becomes invalid as a result, the returned promise rejects with a [GPUPipelineError](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md):

- If this is due to an internal error, the [GPUPipelineError](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md) will have a `reason` of `"internal"`.
- If this is due to a validation error, the [GPUPipelineError](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md) will have a `reason` of `"validation"`.

A validation error can occur if any of the following are false:

- For `depthStencil` objects:
  - `format` is a [`depth-or-stencil`](https://gpuweb.github.io/gpuweb/#depth-or-stencil-format) format.
  - The [`depthBias`](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md), [`depthBiasClamp`](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md), and [`depthBiasSlopeScale`](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) properties are set to <code>0</code> for line and point topologies, i.e., if [`topology`](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) is set to `"line-list"`, `"line-strip"`, or `"point-list"`.
  - If `depthWriteEnabled` is `true` or `depthCompare` is not `"always"`, `format` has a depth component.
  - If `stencilFront` or `stencilBack`'s properties are not at their default values, `format` has a stencil component.
- For `fragment` objects:
  - `targets.length` is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxColorAttachments` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
  - For each `target`, `writeMask`'s numeric equivalent is less than 16.
  - If any of the used blend factor operations use the source alpha channel (for example `"src-alpha-saturated"`), the output has an alpha channel (that is, it must be a `vec4`).
  - If the `entryPoint` property is omitted, the shader code contains a single fragment shader entry point function for the browser to use as the default entry point.
- For `primitive` objects:
  - If the `unclippedDepth` property is used, the `depth-clip-control` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) is enabled.
- For `vertex` objects:
  - If the `entryPoint` property is omitted, the shader code contains a single vertex shader entry point function for the browser to use as the default entry point.

## Examples

> [!NOTE]
> The [WebGPU samples](https://webgpu.github.io/webgpu-samples/) feature many more examples.

### Basic example

The following example shows a basic example of the construction of a valid render pipeline descriptor object, which is then used to create a [GPURenderPipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPipeline) via a `createRenderPipelineAsync()` call.

```js
async function init() {
  // …

  const vertexBuffers = [
    {
      attributes: [
        {
          shaderLocation: 0, // position
          offset: 0,
          format: "float32x4",
        },
        {
          shaderLocation: 1, // color
          offset: 16,
          format: "float32x4",
        },
      ],
      arrayStride: 32,
      stepMode: "vertex",
    },
  ];

  const pipelineDescriptor = {
    vertex: {
      module: shaderModule,
      entryPoint: "vertex_main",
      buffers: vertexBuffers,
    },
    fragment: {
      module: shaderModule,
      entryPoint: "fragment_main",
      targets: [
        {
          format: navigator.gpu.getPreferredCanvasFormat(),
        },
      ],
    },
    primitive: {
      topology: "triangle-list",
    },
    layout: "auto",
  };

  const renderPipeline =
    await device.createRenderPipelineAsync(pipelineDescriptor);

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createRenderPipelineAsync)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createRenderPipelineAsync)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
