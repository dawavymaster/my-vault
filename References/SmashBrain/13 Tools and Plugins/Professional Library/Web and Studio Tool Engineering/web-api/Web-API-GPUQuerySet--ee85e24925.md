---
title: MDN — GPUQuerySet
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUQuerySet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ab1be1e8dcaec1352636204443e6a48bfbaf19223d2f0684deb8484f9eeaef61
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
---

# MDN — GPUQuerySet

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder: beginComputePass() method](Web-API-GPUCommandEncoder-beginComputePass--37b61bc65e.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPUDevice: createQuerySet() method](Web-API-GPUDevice-createQuerySet--50b3a8db11.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUQuerySet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueryset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueryset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUQuerySet`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUQuerySet`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) is used to record the results of queries on passes, such as occlusion or timestamp queries.

- Occlusion queries are available on render passes to query whether any fragment samples pass all the per-fragment tests for a set of drawing commands (including scissor, sample mask, alpha to coverage, stencil, and depth tests). To run an occlusion query, an appropriate `GPUQuerySet` must be provided as the value of the `occlusionQuerySet` descriptor property when invoking [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) to run a render pass.

- Timestamp queries allow applications to write timestamps to a `GPUQuerySet`. To run a timestamp query, appropriate `GPUQuerySet`s must be provided inside the value of the `timestampWrites` descriptor property when invoking [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) to run a render pass, or [GPUCommandEncoder.beginComputePass()](Web-API-GPUCommandEncoder-beginComputePass--37b61bc65e.md) to run a compute pass.

> [!NOTE]
> The `timestamp-query` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) needs to be enabled to use timestamp queries.

A `GPUQuerySet` object instance is created using the [GPUDevice.createQuerySet()](Web-API-GPUDevice-createQuerySet--50b3a8db11.md) method.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQuerySet)

## Instance properties

- [count](https://developer.mozilla.org/en-US/docs/Web/API/GPUQuerySet/count) *[read-only]*
  - : A number specifying the number of queries managed by the `GPUQuerySet`.
- [label](https://developer.mozilla.org/en-US/docs/Web/API/GPUQuerySet/label)
  - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/GPUQuerySet/type) *[read-only]*
  - : An enumerated value specifying the type of queries managed by the `GPUQuerySet`.

## Instance methods

- [destroy()](https://developer.mozilla.org/en-US/docs/Web/API/GPUQuerySet/destroy)
  - : Destroys the `GPUQuerySet`.

## Examples

The following snippet creates a `GPUQuerySet` that holds 32 occlusion query results, and then returns the `type` and `count`:

```js
const querySet = device.createQuerySet({
  type: "occlusion",
  count: 32,
});

console.log(querySet.count); // 32
console.log(querySet.type); // "occlusion"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQuerySet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQuerySet)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
