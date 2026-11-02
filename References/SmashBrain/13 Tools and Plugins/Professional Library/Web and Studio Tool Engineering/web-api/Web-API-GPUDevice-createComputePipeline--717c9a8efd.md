---
title: 'MDN — GPUDevice: createComputePipeline() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createComputePipeline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39315b78e5c9033d4571209e240da061ef586b3269b1ec3d338ed6cbbc7e27be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 537
---

# MDN — GPUDevice: createComputePipeline() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroupLayout() method](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md) · [GPUDevice: createPipelineLayout() method](Web-API-GPUDevice-createPipelineLayout--32d0147181.md) · [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createComputePipeline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createcomputepipeline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createcomputepipeline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createComputePipeline`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createComputePipeline()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface creates a [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline) that can control the compute shader stage and be used in a [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md).

## Syntax

```js-nolint
createComputePipeline(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `compute`
      - : An object describing the compute shader entry point of the pipeline. This object can contain the following properties:
        - `constants` *[optional]*
          - : A sequence of record types, with the structure `(id, value)`, representing override values for [WGSL constants that can be overridden in the pipeline](https://gpuweb.github.io/gpuweb/#typedefdef-gpupipelineconstantvalue). These behave like [ordered maps](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md). In each case, the `id` is a key used to identify or select the record, and the `constant` is an enumerated value representing a WGSL.

            Depending on which constant you want to override, the `id` may take the form of the numeric ID of the constant, if one is specified, or otherwise the constant's identifier name.

            A code snippet providing override values for several overridable constants might look like this:

            ```js
            ({
              // …
              constants: {
                0: false,
                1200: 3.0,
                1300: 2.0,
                width: 20,
                depth: -1,
                height: 15,
              },
            });
            ```

        - `entryPoint` *[optional]*
          - : The name of the function in the `module` that this stage will use to perform its work. The corresponding shader function must have the `@compute` attribute to be identified as this entry point. See [Entry Point Declaration](https://gpuweb.github.io/gpuweb/wgsl/#entry-point-decl) for more information.

            You can omit the `entryPoint` property if your shader code contains a single function with the `@compute` attribute set — the browser will use this as the default entry point. If `entryPoint` is omitted and the browser cannot determine a default entry point, a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the resulting [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline) will be invalid.

        - `module`
          - : A [GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule) object containing the [WGSL](https://gpuweb.github.io/gpuweb/wgsl/) code that this programmable stage will execute.

    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `layout`
      - : Defines the layout (structure, purpose, and type) of all the GPU resources (buffers, textures, etc.) used during the execution of the pipeline. Possible values are:
        - A [GPUPipelineLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineLayout) object, created using [GPUDevice.createPipelineLayout()](Web-API-GPUDevice-createPipelineLayout--32d0147181.md), which allows the GPU to figure out how to run the pipeline most efficiently ahead of time.
        - A string of `"auto"`, which causes the pipeline to generate an implicit bind group layout based on any bindings defined in the shader code. If `"auto"` is used, the generated bind group layouts may only be used with the current pipeline.

### Return value

A [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline) object instance.

### Validation

The following criteria must be met when calling **`createComputePipeline()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline) object is returned:

- The workgroup storage size used by the `module` referenced inside the `compute` property is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxComputeWorkgroupStorageSize` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- The `module` uses a number of compute invocations per workgroup less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxComputeInvocationsPerWorkgroup` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- The `module`'s workgroup size is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s corresponding `maxComputeWorkgroupSizeX`, `maxComputeWorkgroupSizeY`, or `maxComputeWorkgroupSizeZ` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- If the `entryPoint` property is omitted, the shader code contains a single compute shader entry point function for the browser to use as the default entry point.

## Examples

> [!NOTE]
> The [WebGPU samples](https://webgpu.github.io/webgpu-samples/) feature many more examples.

### Basic example

Our [basic compute demo](https://mdn.github.io/dom-examples/webgpu-compute-demo/) shows a process of:

- Creating a bind group layout with [GPUDevice.createBindGroupLayout()](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md).
- Feeding the `bindGroupLayout` into [GPUDevice.createPipelineLayout()](Web-API-GPUDevice-createPipelineLayout--32d0147181.md) to create a [GPUPipelineLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineLayout).
- Using that value immediately in a `createComputePipeline()` call to create a [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline).

```js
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

const computePipeline = device.createComputePipeline({
  layout: device.createPipelineLayout({
    bindGroupLayouts: [bindGroupLayout],
  }),
  compute: {
    module: shaderModule,
    entryPoint: "main",
  },
});

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createComputePipeline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createComputePipeline)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
