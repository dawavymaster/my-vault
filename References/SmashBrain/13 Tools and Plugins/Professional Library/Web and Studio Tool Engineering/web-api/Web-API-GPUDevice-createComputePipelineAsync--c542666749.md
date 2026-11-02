---
title: 'MDN — GPUDevice: createComputePipelineAsync() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createComputePipelineAsync
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9958f582bf8dc031ab7f260fa243a6ff5b1504f7bc9911d3e61549335de4c63f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 300
---

# MDN — GPUDevice: createComputePipelineAsync() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroupLayout() method](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md) · [GPUDevice: createComputePipeline() method](Web-API-GPUDevice-createComputePipeline--717c9a8efd.md) · [GPUDevice: createPipelineLayout() method](Web-API-GPUDevice-createPipelineLayout--32d0147181.md) · [GPUPipelineError: GPUPipelineError() constructor](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createComputePipelineAsync) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createcomputepipelineasync/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createcomputepipelineasync/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createComputePipelineAsync`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createComputePipelineAsync()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline), which can control the compute shader stage and be used in a [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md), once the pipeline can be used without any stalling.

> [!NOTE]
> It is generally preferable to use this method over [GPUDevice.createComputePipeline()](Web-API-GPUDevice-createComputePipeline--717c9a8efd.md) whenever possible, as it prevents blocking of GPU operation execution on pipeline compilation.

## Syntax

```js-nolint
createComputePipelineAsync(descriptor)
```

### Parameters

- `descriptor`
  - : See the descriptor definition for the [`GPUDevice.createComputePipeline()`](Web-API-GPUDevice-createComputePipeline--717c9a8efd.md) method.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline) object instance when the created pipeline is ready to be used without additional delay.

### Validation

If pipeline creation fails and the resulting pipeline becomes invalid as a result, the returned promise rejects with a [GPUPipelineError](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md):

- If this is due to an internal error, the [GPUPipelineError](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md) will have a `reason` of `"internal"`.
- If this is due to a validation error, the [GPUPipelineError](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md) will have a `reason` of `"validation"`.

A validation error can occur if any of the following are false:

- The workgroup storage size used by the `module` referenced inside the `compute` property is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxComputeWorkgroupStorageSize` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- The `module` uses a number of compute invocations per workgroup less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxComputeInvocationsPerWorkgroup` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- The `module`'s workgroup size is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s corresponding `maxComputeWorkgroupSizeX`, `maxComputeWorkgroupSizeY`, or `maxComputeWorkgroupSizeZ` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- If the `entryPoint` property is omitted, the shader code contains a single compute shader entry point function for the browser to use as the default entry point.

## Examples

> [!NOTE]
> The [WebGPU samples](https://webgpu.github.io/webgpu-samples/) feature many more examples.

### Basic example

The following example shows a process of:

- Creating a bind group layout with [GPUDevice.createBindGroupLayout()](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md).
- Feeding the `bindGroupLayout` into [GPUDevice.createPipelineLayout()](Web-API-GPUDevice-createPipelineLayout--32d0147181.md) to create a [GPUPipelineLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineLayout).
- Using that value immediately in a `createComputePipelineAsync()` call to create a [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline).

```js
async function init() {
  // …

  const bindGroupLayout = device.createBindGroupLayout({
    entries: [
      {
        binding: 0,
        visibility: GPUShaderStage.COMPUTE,
        buffer: {
          type: "storage",
        },
      },
    ],
  });

  const computePipeline = await device.createComputePipelineAsync({
    layout: device.createPipelineLayout({
      bindGroupLayouts: [bindGroupLayout],
    }),
    compute: {
      module: shaderModule,
      entryPoint: "main",
    },
  });

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createComputePipelineAsync)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createComputePipelineAsync)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
