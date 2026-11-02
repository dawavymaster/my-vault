---
title: 'MDN — GPUPipelineError: GPUPipelineError() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineError/GPUPipelineError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b28d343979f1885cf3348f2920f78e4e959bded23d6b127997613bf10426567
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — GPUPipelineError: GPUPipelineError() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice: createComputePipelineAsync() method](Web-API-GPUDevice-createComputePipelineAsync--c542666749.md) · [GPUDevice: createRenderPipelineAsync() method](Web-API-GPUDevice-createRenderPipelineAsync--07db2991cf.md) · [GPUInternalError](Web-API-GPUInternalError--04e7851e99.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineError/GPUPipelineError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpupipelineerror/gpupipelineerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpupipelineerror/gpupipelineerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.GPUPipelineError.GPUPipelineError`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUPipelineError()`** constructor creates a new
[GPUPipelineError](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md) object instance.

## Syntax

```js-nolint
new GPUPipelineError(message, options)
```

### Parameters

- `message` *[optional]*
  - : A string providing a human-readable message that explains why the error occurred. If not specified, `message` defaults to an empty string (`""`).
- `options`
  - : An object, which can contain the following properties:
    - `reason`
      - : An enumerated value that defines the reason the pipeline creation failed in a machine-readable way. The value can be one of:
        - `"internal"`: Pipeline creation failed because of an internal error (see [GPUInternalError](Web-API-GPUInternalError--04e7851e99.md) for more information about these kinds of error).
        - `"validation"`: Pipeline creation failed because of a validation error (see [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) for more information about these kinds of error).

## Examples

A developer would not manually use the constructor to create a `GPUPipelineError` object. The user agent uses this constructor to create an appropriate object when a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by a [GPUDevice.createComputePipelineAsync()](Web-API-GPUDevice-createComputePipelineAsync--c542666749.md) or [GPUDevice.createRenderPipelineAsync()](Web-API-GPUDevice-createRenderPipelineAsync--07db2991cf.md) call rejects, signaling a pipeline failure.

See the main [`GPUPipelineError`](https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineError#examples) page for an example involving a `GPUPipelineError` object instance.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineError/GPUPipelineError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineError/GPUPipelineError)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
- [WebGPU Error Handling best practices](https://toji.dev/webgpu-best-practices/error-handling)
