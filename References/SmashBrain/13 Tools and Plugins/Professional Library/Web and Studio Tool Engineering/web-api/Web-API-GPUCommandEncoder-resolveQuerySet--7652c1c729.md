---
title: 'MDN — GPUCommandEncoder: resolveQuerySet() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/resolveQuerySet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 790983df3c8886bf9235bc5a58b4efb02382d7ee911acd426832eef2a0b084c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — GPUCommandEncoder: resolveQuerySet() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/resolveQuerySet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/resolvequeryset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/resolvequeryset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUCommandEncoder.resolveQuerySet`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`resolveQuerySet()`** method of the
[GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) interface encodes a command that resolves a [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md), copying the results into a specified [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).

## Syntax

```js-nolint
resolveQuerySet(querySet, firstQuery, queryCount, destination, destinationOffset)
```

### Parameters

- `querySet`
  - : A [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) object representing the query set to be resolved.
- `firstQuery`
  - : The index number of the first query value to be copied over to the buffer.
- `queryCount`
  - : The number of queries to be copied over to the buffer, starting from `firstQuery`.
- `destination`
  - : A [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) representing the buffer to copy the query values to.
- `destinationOffset`
  - : A number representing the offset, in bytes, from the start of the buffer to start writing the query values at.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`resolveQuerySet()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) becomes invalid:

- The `destination.buffer`'s [GPUBuffer.usage](Web-API-GPUBuffer-usage--6c1680c097.md) includes the `GPUBufferUsage.QUERY_RESOLVE` flag.
- `firstQuery` is smaller than the number of queries in `querySet`.
- `firstQuery` + `queryCount` is smaller than or equal to the number of queries in `querySet`.
- `destinationOffset` is a multiple of 256.
- `destinationOffset` + 8 × `queryCount` is less than or equal to `destination.size`.

## Examples

```js
// …

const queryBuffer = device.createBuffer({
  size: 1024,
  usage: GPUBufferUsage.QUERY_RESOLVE,
});

const querySet = device.createQuerySet({
  type: "timestamp",
  count: 32,
});

// …

const commandEncoder = device.createCommandEncoder();

// Write timestamps to querySet
commandEncoder.writeTimestamp(querySet, 0);
// …
commandEncoder.writeTimestamp(querySet, 1);
// etc.

// …

commandEncoder.resolveQuerySet(
  querySet,
  0, // First query to write
  16, // Number of queries to count
  queryBuffer,
  0, // Buffer offset
);

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/resolveQuerySet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/resolveQuerySet)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
