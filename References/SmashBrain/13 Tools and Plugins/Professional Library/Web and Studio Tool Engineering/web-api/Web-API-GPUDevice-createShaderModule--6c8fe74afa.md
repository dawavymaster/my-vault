---
title: 'MDN — GPUDevice: createShaderModule() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createShaderModule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 393956d3a6e8385ae6778836f020445d511fa4755b2689a1af9bd06dbb77be2f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 337
---

# MDN — GPUDevice: createShaderModule() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createComputePipeline() method](Web-API-GPUDevice-createComputePipeline--717c9a8efd.md) · [GPUDevice: createRenderPipeline() method](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createShaderModule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createshadermodule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createshadermodule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createShaderModule`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createShaderModule()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface creates a [GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule) from a string of [WGSL](https://gpuweb.github.io/gpuweb/wgsl/) source code.

## Syntax

```js-nolint
createShaderModule(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `code`
      - : A string representing the WGSL source code for the shader module.
    - `hints` *[optional]*
      - : A sequence of record types, with the structure `("string", compilationHint)`. These behave like [ordered maps](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md). In each case, the `"string"` is a key used to identify or select the record, and the `compilationHint` is either a [GPUPipelineLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineLayout) object instance or an enumerated value of `"auto"`.

        The point of `hints` is to provide information about the pipeline layout as early as possible to improve performance. The idea is to maximize the amount of compilation that can be done once by `createShaderModule()`, rather than multiple times in multiple calls to [GPUDevice.createComputePipeline()](Web-API-GPUDevice-createComputePipeline--717c9a8efd.md) and [GPUDevice.createRenderPipeline()](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md).

        > [!NOTE]
        > Different implementations may handle `hints` in different ways, including possibly ignoring them entirely. Providing hints does not guarantee improved shader compilation performance on all browsers/systems.

    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `sourceMap` *[optional]*
      - : A source map definition to provide developer tool integration such as source-language debugging. WGSL names (identifiers) in source maps should follow the rules defined in [WGSL identifier comparison](https://gpuweb.github.io/gpuweb/wgsl/#identifier-comparison). If defined, the source map may be interpreted as a [source-map-v3 format](https://tc39.es/ecma426/).

        > [!NOTE]
        > Different implementations may handle `sourceMap`s in different ways, including possibly ignoring them entirely.

### Return value

A [GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule) object instance.

### Validation

The following criteria must be met when calling **`createShaderModule()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule) object is returned:

- If your shader's WGSL code uses the half-precision floating-point type [`f16`](https://gpuweb.github.io/gpuweb/wgsl/#extension-f16), it includes `enable f16;` at the top, and the associated [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) is created with the `shader-f16` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) enabled.

## Examples

In our [basic render demo](https://mdn.github.io/dom-examples/webgpu-render-demo/), our shader module is created using the following code:

```js
const shaders = `
struct VertexOut {
  @builtin(position) position : vec4f,
  @location(0) color : vec4f
}

@vertex
fn vertex_main(@location(0) position: vec4f,
               @location(1) color: vec4f) -> VertexOut
{
  var output : VertexOut;
  output.position = position;
  output.color = color;
  return output;
}

@fragment
fn fragment_main(fragData: VertexOut) -> @location(0) vec4f
{
  return fragData.color;
}
`;

async function init() {
  if (!navigator.gpu) {
    throw Error("WebGPU not supported.");
  }

  const adapter = await navigator.gpu.requestAdapter();
  if (!adapter) {
    throw Error("Couldn't request WebGPU adapter.");
  }

  const device = await adapter.requestDevice();

  // …
  // later on

  const shaderModule = device.createShaderModule({
    code: shaders,
  });

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createShaderModule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createShaderModule)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
- The [WebGPU Shading Language specification](https://gpuweb.github.io/gpuweb/wgsl/)
