---
title: 'MDN — Headers: set() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Headers/set
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7fcb02fa6dffe6296e20ca790f9764abe0e824555a8af60fe6a62d6c290dccde
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
---

# MDN — Headers: set() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Forbidden request header](../glossary/Glossary-Forbidden_request_header--cdc8dec4b4.md) · [Headers](Web-API-Headers--e883701e06.md) · [Headers: append() method](Web-API-Headers-append--fb9724ae87.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Headers/set) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/set/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/headers/set/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Headers.set`

## Reference text

*[worker availability: see upstream page]*

The **`set()`** method of the [Headers](Web-API-Headers--e883701e06.md) interface
sets a new value for an existing header inside a `Headers` object, or adds
the header if it does not already exist.

The difference between `set()` and [Headers.append](Web-API-Headers-append--fb9724ae87.md) is that if
the specified header already exists and accepts multiple values, `set()`
overwrites the existing value with the new one, whereas [Headers.append](Web-API-Headers-append--fb9724ae87.md)
appends the new value to the end of the set of values.

For security reasons, some headers can only be controlled by the user agent. These
headers include the [forbidden request headers](../glossary/Glossary-Forbidden_request_header--cdc8dec4b4.md)
and [forbidden response header names](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden_response_header_name).

## Syntax

```js-nolint
set(name, value)
```

### Parameters

- `name`
  - : The name of the HTTP header you want to set to a new value. If the given name is not
    the name of an HTTP header, this method throws a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- `value`
  - : The new value you want to set.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

Creating an empty `Headers` object is simple:

```js
const myHeaders = new Headers(); // Currently empty
```

You could add a header to this using [Headers.append](Web-API-Headers-append--fb9724ae87.md), then set a new
value for this header using `set()`:

```js
myHeaders.append("Content-Type", "image/jpeg");
myHeaders.set("Content-Type", "text/html");
```

If the specified header does not already exist, `set()` will create it and
set its value to the specified value. If the specified header does already exist and
does accept multiple values, `set()` will overwrite the existing value with
the new one:

```js
myHeaders.set("Accept-Encoding", "deflate");
myHeaders.set("Accept-Encoding", "gzip");
myHeaders.get("Accept-Encoding"); // Returns 'gzip'
```

You'd need [Headers.append](Web-API-Headers-append--fb9724ae87.md) to append the new value onto the values, not
overwrite it.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers/set)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Headers/set)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
