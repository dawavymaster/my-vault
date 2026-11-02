---
title: 'MDN — URLSearchParams: has() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/has
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5c10e48b92ebadcf459227f496ef149a9c5edff993aa793ca2b9fed11b3a7fc1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
---

# MDN — URLSearchParams: has() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/has) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/urlsearchparams/has/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/urlsearchparams/has/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.URLSearchParams.has`

## Reference text

*[worker availability: see upstream page]*

The **`has()`** method of the [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) interface returns a boolean value that indicates whether the specified parameter is in the search parameters.

A parameter name and optional value are used to match parameters.
If only a parameter name is specified, then the method will return `true` if any parameters in the query string match the name, and `false` otherwise.
If both a parameter name and value are specified, then the method will return `true` if a parameter matches both the name and value.

## Syntax

```js-nolint
has(name)
has(name, value)
```

### Parameters

- `name`
  - : The name of the parameter to match.
- `value`
  - : The value of the parameter, along with the given name, to match.

### Return value

A boolean value.

## Examples

### Check for parameter with specified name

This example shows how to check if the query string has any parameters with a particular name.

```js
const url = new URL("https://example.com?foo=1&bar=2&foo=3");
const params = new URLSearchParams(url.search);

// has() returns true if the parameter is in the query string
console.log(`bar?:\t${params.has("bar")}`);
console.log(`bark?:\t${params.has("bark")}`);
console.log(`foo?:\t${params.has("foo")}`);
```

The log below shows whether the parameters `bar`, `bark`, and `foo`, are present in the query string.

```plain
bar?:  true
bark?: false
foo?:  true
```

### Check for parameter with specified name and value

This example shows how to check whether the query string has a parameter that matches both a particular name and value.

```js
const url = new URL("https://example.com?foo=1&bar=2&foo=3");
const params = new URLSearchParams(url.search);

// has() returns true if a parameter with the matching name and value is in the query string
console.log(`bar=1?:\t${params.has("bar", "1")}`);
console.log(`bar=2?:\t${params.has("bar", "2")}`);
console.log(`foo=4?:\t${params.has("foo", "4")}`);
```

Only the second value above should be `true`, as only the parameter name `bar` with value `2` is matched.

```plain
bar=1?: false
bar=2?: true
foo=4?: false
```

If your browser does not support the `value` option the method will match on the name, and all the results should be `true`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/has)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/has)

## See also

- [Polyfill of `URLSearchParams` in `core-js`](https://github.com/zloirock/core-js#url-and-urlsearchparams)
