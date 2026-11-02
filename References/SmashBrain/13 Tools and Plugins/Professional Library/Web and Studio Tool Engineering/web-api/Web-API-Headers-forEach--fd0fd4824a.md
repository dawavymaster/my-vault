---
title: 'MDN — Headers: forEach() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Headers/forEach
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 11287a05a7097256c394d82bb3ef08ea5195b133dfae5ca855b3f80fe1933f1d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — Headers: forEach() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Headers](Web-API-Headers--e883701e06.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) · [Map.prototype.forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map-forEach--35fd6a8e60.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Headers/forEach) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/foreach/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/foreach/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Headers.forEach`

## Reference text

*[worker availability: see upstream page]*

The **`Headers.forEach()`** method executes a callback function once per each key/value pair in the [`Headers`](Web-API-Headers--e883701e06.md) object.

## Syntax

```js-nolint
forEach(callbackFn)
forEach(callbackFn, thisArg)
```

### Parameters

- `callbackFn`
  - : Function to execute for each entry in the map. It takes the following arguments:
    - `value`
      - : Value of the currently visited header entry.
    - `key`
      - : Name of the currently visited header entry.
    - `object`
      - : The Headers object being iterated.
- `thisArg` *[optional]*
  - : Value to use as `this` when executing `callback`.

### Return value

[undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

## Description

The `Headers.forEach()` method executes the provided callback once for each key of the Headers which actually exist. It is not invoked for keys which have been deleted. However, it is executed for keys which are present but have the value undefined.

## Examples

### Printing the contents of Headers object

The following code logs a line for each key/value in the `myHeaders` object.

```js
// Create a new test Headers object
const myHeaders = new Headers();
myHeaders.append("Content-Type", "application/json");
myHeaders.append("Cookie", "This is a demo cookie");
myHeaders.append("compression", "gzip");

// Display the key/value pairs
myHeaders.forEach((value, key) => {
  console.log(`${key} ==> ${value}`);
});
```

The result is:

```plain
compression ==> gzip
content-type ==> application/json
cookie ==> This is a demo cookie
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers/forEach)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers/forEach)

## See also

- [`Map.prototype.forEach()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map-forEach--35fd6a8e60.md)
- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
