---
title: 'MDN — URLPattern: port property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/port
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f36ae84ce65ee00ce6616697830f3880e69375eb585d26f4ebdaf0f73edbad42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — URLPattern: port property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [URLPattern](Web-API-URLPattern--92e0ae5ff2.md) · [URLPattern: URLPattern() constructor](Web-API-URLPattern-URLPattern--96253b7c4d.md) · [URL Pattern API](Web-API-URL_Pattern_API--3c748c76df.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/port) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/urlpattern/port/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/urlpattern/port/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.URLPattern.port`

## Reference text

*[worker availability: see upstream page]*

The **`port`** read-only property of the [URLPattern](Web-API-URLPattern--92e0ae5ff2.md) interface is a string containing the [pattern](Web-API-URL_Pattern_API--3c748c76df.md) used to match the port part of a URL.

This is the [normalized value](Web-API-URL_Pattern_API--3c748c76df.md) of the port pattern passed to the [constructor](Web-API-URLPattern-URLPattern--96253b7c4d.md), or an [inherited value from a `baseURL`](Web-API-URLPattern-URLPattern--96253b7c4d.md) passed to the constructor, or the default value (`"*"`), which matches any port.

Note that it may also be set implicitly to the empty string (`""`) if the pattern is specified using an [`url` or `baseURL` string and the port is not explicitly set](Web-API-URLPattern-URLPattern--96253b7c4d.md).
This empty string matches against URLs that use the default port (`443`).

## Value

A string.

## Examples

### Basic usage

The following example creates a [URLPattern](Web-API-URLPattern--92e0ae5ff2.md) object with `(80|443|8080)` for the `port` part and logs the property.
This pattern matches any URL that has the port `80`, `443`, or `8080`.

```js
const pattern = new URLPattern({ port: "(80|443|8080)" });
console.log(pattern.port); // "(80|443|8080)"
console.log(pattern.test("http://example.com:8080/")); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/port)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/port)
