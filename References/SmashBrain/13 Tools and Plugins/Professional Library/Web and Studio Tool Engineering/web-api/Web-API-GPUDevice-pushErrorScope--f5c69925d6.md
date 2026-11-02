---
title: 'MDN — GPUDevice: pushErrorScope() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/pushErrorScope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd1fd2296b90e559eb4d8b0dc140ed9351a56a7c0df1af2a0fd36c1e2b98164f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — GPUDevice: pushErrorScope() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUInternalError](Web-API-GPUInternalError--04e7851e99.md) · [GPUOutOfMemoryError](Web-API-GPUOutOfMemoryError--b6abbf3c81.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/pushErrorScope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/pusherrorscope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/pusherrorscope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.pushErrorScope`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`pushErrorScope()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface pushes a new GPU error scope onto the device's error scope stack, allowing you to capture errors of a particular type.

Once you are done capturing errors, you can end capture by invoking [GPUDevice.popErrorScope()](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/popErrorScope). This pops the scope from the stack and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object describing the first error captured in the scope, or `null` if no errors were captured.

## Syntax

```js-nolint
pushErrorScope(filter)
```

### Parameters

- `filter`
  - : An enumerated value that specifies what type of error will be caught in this particular error scope. Possible values are:
    - `"internal"`
      - : The error scope will catch a [GPUInternalError](Web-API-GPUInternalError--04e7851e99.md).
    - `"out-of-memory"`
      - : The error scope will catch a [GPUOutOfMemoryError](Web-API-GPUOutOfMemoryError--b6abbf3c81.md).
    - `"validation"`
      - : The error scope will catch a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The following example uses an error scope to capture a suspected validation error, logging it to the console.

```js
device.pushErrorScope("validation");

let sampler = device.createSampler({
  maxAnisotropy: 0, // Invalid, maxAnisotropy must be at least 1.
});

device.popErrorScope().then((error) => {
  if (error) {
    sampler = null;
    console.error(`An error occurred while creating sampler: ${error.message}`);
  }
});
```

See [WebGPU Error Handling best practices](https://toji.dev/webgpu-best-practices/error-handling) for a lot more examples and information.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/pushErrorScope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/pushErrorScope)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
