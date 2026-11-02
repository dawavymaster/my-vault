---
title: 'MDN — GPURenderBundleEncoder: setBindGroup() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setBindGroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ac40d5975c189dc17185495b3ab9a1f7cb4a385f615ccefa269349835e25aae6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 380
---

# MDN — GPURenderBundleEncoder: setBindGroup() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroupLayout() method](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md) · [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) · [GPURenderPassEncoder: setBindGroup() method](Web-API-GPURenderPassEncoder-setBindGroup--dd3663991c.md) · [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setBindGroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/setbindgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/setbindgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPURenderBundleEncoder.setBindGroup`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`setBindGroup()`** method of the
[GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) interface sets the [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) to use for subsequent render bundle commands, for a given index.

> [!NOTE]
> This method is functionally identical to its equivalent on [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) — [setBindGroup()](Web-API-GPURenderPassEncoder-setBindGroup--dd3663991c.md).

## Syntax

```js-nolint
setBindGroup(index, bindGroup)
setBindGroup(index, bindGroup, dynamicOffsets)
setBindGroup(index, bindGroup, dynamicOffsets, dynamicOffsetsStart,
             dynamicOffsetsLength)
```

### Parameters

- `index`
  - : The index to set the bind group at. This matches the `n` index value of the corresponding [`@group(n)`](https://gpuweb.github.io/gpuweb/wgsl/#attribute-group) attribute in the shader code ([GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule)) used in the related pipeline.
- `bindGroup`
  - : The [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) to use for subsequent render bundle commands, or `null`, in which case any previously-set bind group in the given slot is unset.
- `dynamicOffsets` *[optional]*
  - : A value specifying the offset, in bytes, for each entry in `bindGroup` with `hasDynamicOffset: true` set (i.e., in the descriptor of the [GPUDevice.createBindGroupLayout()](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md) call that created the [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) object that the `bindGroup` is based on). This value can be:
    - An array of numbers specifying the different offsets.
    - A [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) containing numbers specifying the offsets.

If a [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) value is specified for `dynamicOffsets`, both of the following parameters are also required:

- `dynamicOffsetsStart`
  - : A number specifying the offset, in array elements, into `dynamicOffsetsData`, where the dynamic offset data begins.
- `dynamicOffsetsLength`
  - : A number specifying the number of dynamic offset values to be read from in `dynamicOffsetsData`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

For `setBindGroup()` calls that use a [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) value for `dynamicOffsets`, the call will throw with a [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) if:

- `dynamicOffsetsStart` is less than 0.
- `dynamicOffsetsStart` + `dynamicOffsetsLength` is greater than `dynamicOffsets.length`.

### Validation

The following criteria must be met when calling **`setBindGroup()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) becomes invalid:

- `index` is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxBindGroups` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- `dynamicOffsets.length` is the same as the number of entries in `bindGroup` with `hasDynamicOffset: true` set.
- For `bindGroup` entries where the bound `buffer`'s `type` is `"uniform"` (see [GPUDevice.createBindGroupLayout()](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md)), each number in `dynamicOffsets` is a multiple of the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `minUniformBufferOffsetAlignment` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- For `bindGroup` entries where the bound `buffer`'s `type` is `"storage"` or `"read-only-storage"` (see [GPUDevice.createBindGroupLayout()](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md)), each number in `dynamicOffsets` is a multiple of the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `minStorageBufferOffsetAlignment` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- For each `bindGroup` entry, the bound `buffer`'s `offset`, plus the corresponding layout entry's `minBindingSize`, plus the corresponding dynamic offset specified in `dynamicOffsets`, is less than or equal to the bound `buffer`'s `size`.

## Examples

### Set bind group

```js
function recordRenderPass(passEncoder) {
  if (settings.dynamicOffsets) {
    passEncoder.setPipeline(dynamicPipeline);
  } else {
    passEncoder.setPipeline(pipeline);
  }
  passEncoder.setVertexBuffer(0, vertexBuffer);
  passEncoder.setBindGroup(0, timeBindGroup);
  const dynamicOffsets = [0];
  for (let i = 0; i < numTriangles; ++i) {
    if (settings.dynamicOffsets) {
      dynamicOffsets[0] = i * alignedUniformBytes;
      passEncoder.setBindGroup(1, dynamicBindGroup, dynamicOffsets);
    } else {
      passEncoder.setBindGroup(1, bindGroups[i]);
    }
    passEncoder.draw(3, 1, 0, 0);
  }
}
```

The above snippet is taken from the WebGPU Samples [Animometer example](https://webgpu.github.io/webgpu-samples/samples/animometer/).

### Unset bind group

```js
// Set bind group in slot 0
passEncoder.setBindGroup(0, timeBindGroup);

// Later, unset bind group in slot 0
passEncoder.setBindGroup(0, null);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setBindGroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setBindGroup)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
