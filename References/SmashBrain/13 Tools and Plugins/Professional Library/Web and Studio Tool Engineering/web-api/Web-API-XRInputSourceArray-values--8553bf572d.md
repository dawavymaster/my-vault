---
title: 'MDN — XRInputSourceArray: values() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0b5b337754a562aadfbb28eeaf8db95c55989eef99dbe56a591017200b4e04fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
upstream_status:
- experimental
---

# MDN — XRInputSourceArray: values() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) · [XRInputSourceArray: keys() method](Web-API-XRInputSourceArray-keys--29ceecb0d1.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRInputSourceArray.values`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/values)

The [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md)
method **`values()`** returns a [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md)
[`iterator`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
that can walk over the list of [XRInputSource](Web-API-XRInputSource--1995d92932.md) objects contained in the
array, from first to last.

## Syntax

```js-nolint
values()
```

### Parameters

None.

### Return value

A
JavaScript [`iterator`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) that
can be used to walk through the list of [XRInputSource](Web-API-XRInputSource--1995d92932.md) objects in the
array, starting with the first entry (at index 0) and proceeding straight through the
list.

## Examples

This example snippet walks through each input and calls the
function `checkInput()` with each returned value.

```js
for (const source of xrSession.inputSources.values()) {
  checkInput(source);
}
```

Here,
[`for...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md)
is used to iterate over the array's contents. Each pass through the loop,
`source` is the next [XRInputSource](Web-API-XRInputSource--1995d92932.md) in the list. The loop exits
once every input has been delivered to `checkInput()`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/values)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/values)

## See also

- [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md)
- The [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) method [keys()](Web-API-XRInputSourceArray-keys--29ceecb0d1.md)
- The
  [`Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) method `values()`
- [XRInputSource](Web-API-XRInputSource--1995d92932.md)
