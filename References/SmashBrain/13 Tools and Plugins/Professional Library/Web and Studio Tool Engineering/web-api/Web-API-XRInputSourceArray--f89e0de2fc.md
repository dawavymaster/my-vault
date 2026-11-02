---
title: MDN — XRInputSourceArray
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 717d540fe42761037b2c3b4030d88bc04dfc47b90c631bb921b80af1df323b83
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 263
upstream_status:
- experimental
---

# MDN — XRInputSourceArray

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSourceArray: entries() method](Web-API-XRInputSourceArray-entries--0c67b4aba7.md) · [XRInputSourceArray: forEach() method](Web-API-XRInputSourceArray-forEach--bdb6d0ae03.md) · [XRInputSourceArray: keys() method](Web-API-XRInputSourceArray-keys--29ceecb0d1.md) · [XRInputSourceArray: values() method](Web-API-XRInputSourceArray-values--8553bf572d.md) · [XRSession](Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRInputSourceArray`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray)

The interface **`XRInputSourceArray`** represents a _live_ list of WebXR input sources, and is used as the return value of the [XRSession](Web-API-XRSession--dbffcc4638.md) property [inputSources](Web-API-XRSession-inputSources--0c2ca91748.md). Each entry is an [XRInputSource](Web-API-XRInputSource--1995d92932.md) representing one input device connected to the WebXR system.

In addition to being able to access the input sources in the list using standard array notation (that is, with index numbers inside square brackets), methods are available to allow the use of iterators and the [forEach()](Web-API-XRInputSourceArray-forEach--bdb6d0ae03.md) method is also available.

## Instance properties

_The following properties are available on `XRInputSourceArray` objects._

- [length](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/length) *[read-only]* *[experimental]*
  - : The number of [XRInputSource](Web-API-XRInputSource--1995d92932.md) objects in the list.

## Instance methods

_The following methods are available on `XRInputSourceArray` objects. You may also use the features of the [`Symbol`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) type._

- [entries()](Web-API-XRInputSourceArray-entries--0c67b4aba7.md) *[experimental]*
  - : Returns an [`iterator`](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) you can use to walk the list of key/value pairs in the list. Each item returned is an array whose first value is the index and whose second value is the [XRInputSource](Web-API-XRInputSource--1995d92932.md) at that index.
- [forEach()](Web-API-XRInputSourceArray-forEach--bdb6d0ae03.md) *[experimental]*
  - : Iterates over each item in the list, in order from first to last.
- [keys()](Web-API-XRInputSourceArray-keys--29ceecb0d1.md) *[experimental]*
  - : A list of the keys corresponding to the entries in the input source list.
- [values()](Web-API-XRInputSourceArray-values--8553bf572d.md) *[experimental]*
  - : Returns an `iterator` you can use to go through all the values in the list. Each item is a single [XRInputSource](Web-API-XRInputSource--1995d92932.md) object.

In addition to these methods, you may use array notation to access items in the list by index For example, the snippet of code below calls a function `handleInput()`, passing into it the first item in the input source list, if the list isn't empty.

```js
let sources = xrSession.inputSources;
if (sources.length > 0) {
  handleInput(sources[0]);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray)
