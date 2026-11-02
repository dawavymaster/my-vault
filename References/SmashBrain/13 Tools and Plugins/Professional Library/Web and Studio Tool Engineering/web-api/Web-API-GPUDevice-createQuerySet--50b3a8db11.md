---
title: 'MDN — GPUDevice: createQuerySet() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createQuerySet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3a835ccc0a12ed4e5ab9706e9d0177d15679116ac0719dd52f3714a361a26209
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — GPUDevice: createQuerySet() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder: beginComputePass() method](Web-API-GPUCommandEncoder-beginComputePass--37b61bc65e.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createQuerySet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createqueryset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createqueryset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createQuerySet`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createQuerySet()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface creates a [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) that can be used to record the results of queries on passes, such as occlusion or timestamp queries.

## Syntax

```js-nolint
createQuerySet(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `count`
      - : A number specifying the number of queries to be managed by the resulting [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md).
    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `type`
      - : An enumerated value specifying the type of queries to be managed by the resulting [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md). Possible values are:
        - `"occlusion"`
          - : Occlusion queries are available on render passes to query the number of fragment samples that pass all the per-fragment tests for a set of drawing commands (including scissor, sample mask, alpha to coverage, stencil, and depth tests). To run an occlusion query, an appropriate [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) must be provided as the value of the `occlusionQuerySet` descriptor property when invoking [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) to run a render pass.
        - `"timestamp"`
          - : Timestamp queries allow applications to write timestamps to a [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md). To run a timestamp query, appropriate [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md)s must be provided inside the value of the `timestampWrites` descriptor property when invoking [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) to run a render pass, or [GPUCommandEncoder.beginComputePass()](Web-API-GPUCommandEncoder-beginComputePass--37b61bc65e.md) to run a compute pass. Alternatively, you can run a single timestamp query at any time by invoking [GPUCommandEncoder.writeTimeStamp()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/writeTimeStamp) with an appropriate [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) as a parameter.

            > [!NOTE]
            > The `timestamp-query` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) needs to be enabled to use timestamp queries.

### Return value

A [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) object instance.

### Validation

The following criteria must be met when calling **`createQuerySet()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) object is returned:

- `count` is less than or equal to 4096.

## Examples

The following snippet creates a [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) that holds 32 occlusion query results:

```js
const querySet = device.createQuerySet({
  type: "occlusion",
  count: 32,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createQuerySet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createQuerySet)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
