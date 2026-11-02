---
title: MDN — Bitwise flags
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Bitwise_flags
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5dcb29ac3821468ae28b698b3aa3fdce090031cad0ba2c76cf781c71e14ec9b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
---

# MDN — Bitwise flags

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](../web-api/Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: usage property](../web-api/Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUDevice: createBuffer() method](../web-api/Web-API-GPUDevice-createBuffer--014d069a8f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Bitwise_flags) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/bitwise_flags/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/bitwise_flags/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Bitwise flags** are sets of variables, usually simple number values, which can be used to enable or disable specific usages or features of a method or other code structure. They can do this quickly and efficiently because they operate at the bit level. Related flags in the same group are generally given complementary values representing different bit positions in a single value (e.g., hexadecimal), so that multiple flag settings can be represented by a single value.

For example, in the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API), a [GPUBuffer](../web-api/Web-API-GPUBuffer--a36108a734.md) object instance is created using the [GPUDevice.createBuffer()](../web-api/Web-API-GPUDevice-createBuffer--014d069a8f.md) method. When invoking this method, you define a `usage` property in the descriptor containing one or more flags that enable different allowed usages of that buffer.

```js
const descriptor = {
  usage: GPUBufferUsage.COPY_SRC | GPUBufferUsage.MAP_WRITE,
};
```

These values are defined inside the same namespace, and each one has a hexadecimal value:

| Usage flag                     | Hexadecimal representation | Decimal equivalent |
| ------------------------------ | -------------------------- | ------------------ |
| `GPUBufferUsage.MAP_READ`      | 0x0001                     | 1                  |
| `GPUBufferUsage.MAP_WRITE`     | 0x0002                     | 2                  |
| `GPUBufferUsage.COPY_SRC`      | 0x0004                     | 4                  |
| `GPUBufferUsage.COPY_DST`      | 0x0008                     | 8                  |
| `GPUBufferUsage.INDEX`         | 0x0010                     | 16                 |
| `GPUBufferUsage.VERTEX`        | 0x0020                     | 32                 |
| `GPUBufferUsage.UNIFORM`       | 0x0040                     | 64                 |
| `GPUBufferUsage.STORAGE`       | 0x0080                     | 128                |
| `GPUBufferUsage.INDIRECT`      | 0x0100                     | 256                |
| `GPUBufferUsage.QUERY_RESOLVE` | 0x0200                     | 512                |

When you query the [GPUBuffer.usage](../web-api/Web-API-GPUBuffer-usage--6c1680c097.md) property, you get a single decimal number returned, which is the sum of the different decimal values for the different usage flags. Returning to the above example, querying `GPUBuffer.usage` for the `GPUBuffer` created with the usage specified earlier would return the following:

- `GPUBufferUsage.COPY_SRC`'s decimal equivalent, 4
- Add `GPUBufferUsage.MAP_WRITE`'s decimal equivalent, 2
- Equals 6.

Because of the values chosen for the different flags, each combination of values is unique, so the program can tell at a glance which flags are set from a single value. In addition, you can easily test which flags are set in the combined value using the bitwise and operator:

```js
if (buffer.usage & GPUBufferUsage.MAP_WRITE) {
  // Buffer has MAP_WRITE usage
}
```

## See also

- [Bitwise Flags are Beautiful, and Here's Why](https://www.hendrik-erz.de/post/bitwise-flags-are-beautiful-and-heres-why)
- [Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) on Wikipedia
