---
title: 'MDN — XRInputSourceArray: keys() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/keys
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 70755d5a7adf0699a218a1217b51cbfde6d37b895f6f9435cba27d3e9b9f416a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
upstream_status:
- experimental
---

# MDN — XRInputSourceArray: keys() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) · [XRInputSourceArray: values() method](Web-API-XRInputSourceArray-values--8553bf572d.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/keys) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/keys/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/keys/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRInputSourceArray.keys`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/keys)

The **`keys()`** method in the
[XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) interface returns a [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md)
[`iterator`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
which can then be used to iterate over the keys used to reference each item in the array
of input sources.

## Syntax

```js-nolint
keys()
```

### Parameters

None.

### Return value

A
JavaScript [`iterator`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) that
can be used to walk through the keys for each entry in the list of input sources. The
values returned by the iterator are the indexes of each entry in the list; that is, the
numbers 0, 1, 2, and so forth through the index of the last item in the list.

## Examples

This example snippet gets the list of inputs for a session and tries to handle each
type of input device it supports using.

```js
for (const inputIdx of xrSession.inputSources.keys()) {
  /* the keys are the indexes into the list of inputs */
  checkInput(xrSession.inputSources[inputIdx]);
}
```

Here,
[`for...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md)
is used to iterate over each of the keys. For each key, the input is retrieved using the
index with array notation: `xrSession.inputSources[inputIdx]`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/keys)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/keys)

## See also

- [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md)
- The [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) method [values()](Web-API-XRInputSourceArray-values--8553bf572d.md)
- The [`Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) method `keys()`
- [XRInputSource](Web-API-XRInputSource--1995d92932.md)
