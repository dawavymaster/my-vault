---
title: 'MDN — GPUCompilationMessage: linePos property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUCompilationMessage/linePos
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bdf0de873356ade847c3caf27e59948eff5a39f333124e241e32dec3e6bdd212
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — GPUCompilationMessage: linePos property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [GPUCompilationMessage](Web-API-GPUCompilationMessage--66a30c722a.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCompilationMessage/linePos) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucompilationmessage/linepos/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucompilationmessage/linepos/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.GPUCompilationMessage.linePos`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`linePos`** read-only property of the
[GPUCompilationMessage](Web-API-GPUCompilationMessage--66a30c722a.md) interface is a number representing the position in the code line that the message corresponds to. This could be an exact point, or the start of the relevant substring.

## Value

A number.

To be precise, `linePos` is the number of [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md) from the beginning of the line to the exact point or start of the relevant substring that the message corresponds to.

Note that:

- If the message corresponds to a substring, `linePos` refers to the first UTF-16 code unit of the substring.
- If the message does not correspond to a specific code position (perhaps it refers to the whole of the shader code), `linePos` will be 0.
- Values are one-based — a value of 1 refers to the first code unit of the line.

## Examples

```js
const shaderModule = device.createShaderModule({
  code: shaders,
});

const shaderInfo = await shaderModule.getCompilationInfo();
const firstMessage = shaderInfo.messages[0];
console.log(firstMessage.linePos);
```

See the main [`GPUCompilationInfo` page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCompilationInfo#examples) for a more detailed example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCompilationMessage/linePos)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCompilationMessage/linePos)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
