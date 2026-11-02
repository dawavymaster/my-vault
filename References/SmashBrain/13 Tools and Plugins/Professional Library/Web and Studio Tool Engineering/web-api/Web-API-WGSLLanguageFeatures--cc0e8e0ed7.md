---
title: MDN — WGSLLanguageFeatures
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WGSLLanguageFeatures
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f5edd2133a6661a0f854f8eda5ec5ee6edd4ab553b6cecdc41d94419a1d7f9a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 926
---

# MDN — WGSLLanguageFeatures

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroupLayout() method](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [Set](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WGSLLanguageFeatures) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wgsllanguagefeatures/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/wgsllanguagefeatures/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WGSLLanguageFeatures`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`WGSLLanguageFeatures`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) is a [setlike](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) object that reports the [WGSL language extensions](https://gpuweb.github.io/gpuweb/wgsl/#language-extension) supported by the WebGPU implementation.

The `WGSLLanguageFeatures` object is accessed via the [GPU.wgslLanguageFeatures](https://developer.mozilla.org/en-US/docs/Web/API/GPU/wgslLanguageFeatures) property.

> [!NOTE]
> Not all WGSL language extensions are available to WebGPU in all browsers that support the API. We recommend you thoroughly test any extensions you choose to use.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WGSLLanguageFeatures)

## Available features

The following WGSL language extensions are defined at [WGSL language extensions](https://gpuweb.github.io/gpuweb/wgsl/#language-extension) in the WGSL specification. Bear in mind that the exact set of features available will vary across implementations and physical devices, and may change over time.

- `linear_indexing`
  - : Provides the following built-in values to facilitate manual index calculation from 3D coordinates, improving WGSL code readability and eliminating common repetitive calculations in the process.
    - `global_invocation_index`: The current invocation's linear position within the total compute shader grid. A `u32` input value calculated based on the `global_invocation_id`, `workgroup_size`, and `num_workgroups`.
    - `workgroup_index`: The linear position of the current workgroup within the overall compute shader grid. A `u32` input value where all invocations within the same workgroup share the same index.

    See [WGSL linear_indexing extension](https://developer.chrome.com/blog/new-in-webgpu-147-148#wgsl_linear_indexing_extension) for further details and an example.

- `packed_4x8_integer_dot_product`
  - : Allows **DP4a** (Dot Product of 4 Elements and Accumulate) GPU instructions to be used via your WGSL code. These efficiently perform 8-bit integer dot products to accelerate computation, saving memory and network bandwidth and improving performance compared with the equivalent `f32` versions. They are commonly used in machine learning models in inferencing, within AI frameworks.

    Specifically, when `packed_4x8_integer_dot_product` is available, WGSL code can use:
    - 32-bit integer scalars packing 4-component vectors of 8-bit integers to be used as inputs to dot product instructions (via the `dot4U8Packed()` and `dot4I8Packed()` built-in functions).
    - Packing and unpacking instructions with packed 4-component vectors of 8-bit integers (via built-in functions such as `pack4xI8()` and `pack4xI8Clamp()`).

- `pointer_composite_access`
  - : Enables WGSL shader code to access components of complex data types using the same dot (`.`) syntax whether you're working directly with the data or with a pointer to it.

    When `pointer_composite_access` is available:
    - If `foo` is a pointer: `foo.bar` is available as a more convenient way to write `(*foo).bar`. The asterisk (`*`) would normally be needed to turn the pointer into a "reference" that can be dereferenced, but now both pointers and references are almost interchangeable.
    - If `foo` is not a pointer: The dot (`.`) operator works exactly as you're used to for directly accessing members.
    - if `pa` is a pointer that stores the starting address of an array, then `pa[i]` gives you direct access to the memory location where the `i`th element of that array is stored.

    See [Syntax sugar for dereferencing composites in WGSL](https://developer.chrome.com/blog/new-in-webgpu-123#syntax_sugar_for_dereferencing_composites_in_wgsl) for further details and an example.

- `readonly_and_readwrite_storage_textures`
  - : When available, allows the `"read-only"` and `"read-write"` [`storageTexture.access`](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md) values to be set when specifying storage texture bind group entry types in a bind group layout. These enable WGSL code to read storage textures, and read/write storage textures, respectively.

- `subgroup_id`
  - : When available, the [`subgroup_id`](https://gpuweb.github.io/gpuweb/wgsl/#built-in-values-subgroup_id) and [`num_subgroups`](https://gpuweb.github.io/gpuweb/wgsl/#built-in-values-num_subgroups) WGSL built-in values are usable in compute shaders. These improve the process of scheduling work across subgroups, by indexing memory to avoid overlapping memory accesses. See [WGSL subgroup_id extension](https://developer.chrome.com/blog/new-in-webgpu-144#wgsl_subgroup_id_extension) for more details.
    > [!NOTE]
    > For the `subgroup_id` WGSL feature to be usable, the [`subgroups`](https://gpuweb.github.io/gpuweb/wgsl/#extension-subgroups) extension needs to be enabled in the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) (see [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md)).

- `subgroup_uniformity`
  - : When available, changes the scope of the uniformity analysis for the subgroup and quad built-in functions to the subgroup level (instead of the workgroup level). This feature allows subgroup functionality to be considered uniform in more cases, improving usability for developers and reducing the need to disable uniformity checks altogether. A practical implication is that more values are considered subgroup-uniform, such as the [`subgroup_id`](https://gpuweb.github.io/gpuweb/wgsl/#built-in-values-subgroup_id) built-in value. See [WGSL subgroup_uniformity extension](https://developer.chrome.com/blog/new-in-webgpu-145#wgsl_subgroup_uniformity_extension) for more details.

- `texture_and_sampler_let`
  - : When available, allows WGSL shaders to store texture and sampler objects in `let` declarations.

- `uniform_buffer_standard_layout`
  - : When available, uniform buffers use the same [memory layout constraints](https://gpuweb.github.io/gpuweb/wgsl/#address-space-layout-constraints) as storage buffers, which makes it easier to share data structures across both kinds of buffers. This means uniform buffers are no longer required to have 16-byte alignment on array elements, or to pad nested structure offsets to a multiple of 16 bytes.

    See [WGSL uniform_buffer_standard_layout extension](https://developer.chrome.com/blog/new-in-webgpu-144#wgsl_uniform_buffer_standard_layout_extension) for more details.

- `unrestricted_pointer_parameters`
  - : Loosens restrictions on pointers being passed to WGSL functions. When available, the following are allowed:
    - Parameter pointers to storage, uniform, and workgroup address spaces being passed to user-declared functions.
    - Pointers to structure members and array elements being passed to user-declared functions.

      See [Pointers As Function Parameters](https://google.github.io/tour-of-wgsl/types/pointers/passing_pointers/) for more details.

## Instance properties

The following property is available to all read-only [setlike](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) objects:

- [size](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/size)
  - : Returns the number of values in the set.

## Instance methods

The following methods are available to all read-only [setlike](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) objects:

- [has()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/has)
  - : Returns a boolean asserting whether or not an element with the given value is present in the set.
- [values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/values)
  - : Returns a new iterator object that yields **values** for each element in the set in insertion order.
- [keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/keys)
  - : An alias for [values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/values).
- [entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/entries)
  - : Returns a new iterator object that contains **an array of `[value, value]`** for each element in the set in insertion order.
- [forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/forEach)
  - : Calls the provided callback function once for each value present in the set in insertion order.

## Examples

### Check whether an extension is available

```js
if (
  navigator.gpu.wgslLanguageFeatures.has(
    "readonly_and_readwrite_storage_textures",
  )
) {
  console.log("Read-only and read-write storage textures are available");
}
```

### Return set size and iterate through values

```js
const wgslFeatures = navigator.gpu.wgslLanguageFeatures;

// Return the size of the set
console.log(wgslFeatures.size);

// Iterate through all the set values using values()
const valueIterator = wgslFeatures.values();
for (const value of valueIterator) {
  console.log(value);
}

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WGSLLanguageFeatures)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WGSLLanguageFeatures)

## See also

- [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
