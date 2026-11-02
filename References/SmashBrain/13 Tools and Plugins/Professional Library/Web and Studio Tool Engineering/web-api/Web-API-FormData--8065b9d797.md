---
title: MDN — FormData
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FormData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4aada6e092161546c027bd7ac0a4a9f77e92d81222ae3d7e15223a0e294964a8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — FormData

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FormData: FormData() constructor](Web-API-FormData-FormData--d6f850a92d.md) · [FormData: append() method](Web-API-FormData-append--d9f080dcad.md) · [FormData: set() method](Web-API-FormData-set--07f47a7be3.md) · [Navigator: sendBeacon() method](Web-API-Navigator-sendBeacon--f0f9338245.md) · [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FormData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/formdata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/formdata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FormData`

## Reference text

*[worker availability: see upstream page]*

The **`FormData`** interface provides a way to construct a set of key/value pairs representing form fields and their values, which can be sent using the [fetch()](Web-API-Window-fetch--920006feb5.md), [XMLHttpRequest.send()](Web-API-XMLHttpRequest-send--52f4080449.md) or [navigator.sendBeacon()](Web-API-Navigator-sendBeacon--f0f9338245.md) methods. It uses the same format a form would use if the encoding type were set to `"multipart/form-data"`.

You can also pass it directly to the [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) constructor if you want to generate query parameters in the way a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) would do if it were using simple `GET` submission.

An object implementing `FormData` can directly be used in a [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) structure, instead of [entries()](https://developer.mozilla.org/en-US/docs/Web/API/FormData/entries): `for (const p of myFormData)` is equivalent to `for (const p of myFormData.entries())`.

## Constructor

- [FormData()](Web-API-FormData-FormData--d6f850a92d.md)
  - : Creates a new `FormData` object.

## Instance methods

- [FormData.append()](Web-API-FormData-append--d9f080dcad.md)
  - : Appends a new value onto an existing key inside a `FormData` object, or adds the key if it does not already exist.
- [FormData.delete()](https://developer.mozilla.org/en-US/docs/Web/API/FormData/delete)
  - : Deletes a key/value pair from a `FormData` object.
- [FormData.entries()](https://developer.mozilla.org/en-US/docs/Web/API/FormData/entries)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) that iterates through all key/value pairs contained in the `FormData`.
- [FormData.get()](https://developer.mozilla.org/en-US/docs/Web/API/FormData/get)
  - : Returns the first value associated with a given key from within a `FormData` object.
- [FormData.getAll()](https://developer.mozilla.org/en-US/docs/Web/API/FormData/getAll)
  - : Returns an array of all the values associated with a given key from within a `FormData`.
- [FormData.has()](https://developer.mozilla.org/en-US/docs/Web/API/FormData/has)
  - : Returns whether a `FormData` object contains a certain key.
- [FormData.keys()](https://developer.mozilla.org/en-US/docs/Web/API/FormData/keys)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) iterates through all keys of the key/value pairs contained in the `FormData`.
- [FormData.set()](Web-API-FormData-set--07f47a7be3.md)
  - : Sets a new value for an existing key inside a `FormData` object, or adds the key/value if it does not already exist.
- [FormData.values()](https://developer.mozilla.org/en-US/docs/Web/API/FormData/values)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) that iterates through all values contained in the `FormData`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormData)

## See also

- [Using FormData objects](Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md)
- [Form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
