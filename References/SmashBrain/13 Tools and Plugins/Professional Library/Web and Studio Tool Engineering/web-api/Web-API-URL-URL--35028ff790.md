---
title: 'MDN — URL: URL() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URL/URL
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6b6d6bc1aa270605f0294bc3492187257b86143499d391521e1d38b495703c60
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 338
---

# MDN — URL: URL() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md) · [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) · [URL](Web-API-URL--0c7990c7b3.md) · [URL: parse() static method](Web-API-URL-parse_static--45c2ae4603.md) · [Resolving relative references to a URL](Web-API-URL_API-Resolving_relative_references--4fe8b668fb.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URL/URL) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/url/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/url/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.URL.URL`

## Reference text

*[worker availability: see upstream page]*

The **`URL()`** constructor returns a newly created [URL](Web-API-URL--0c7990c7b3.md) object representing the URL defined by the parameters.

If the given base URL or the resulting URL are not valid URLs, the JavaScript [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) exception is thrown.

## Syntax

```js-nolint
new URL(url)
new URL(url, base)
```

### Parameters

- `url`
  - : A string or any other object with a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) that represents an absolute URL or a relative reference to a base URL.
    If `url` is a relative reference, `base` is required, and is used to resolve the final URL.
    If `url` is an absolute URL, a given `base` will not be used to create the resulting URL.
- `base` *[optional]*
  - : A string representing the base URL to use in cases where `url` is a relative reference.
    If not specified, it defaults to `undefined`.

    When a `base` is specified, the resolved URL is not simply a concatenation of `url` and `base`.
    Relative references to the parent and current directory are resolved relative to the current directory of the `base` URL, which includes path segments up until the last forward-slash, but not any after.
    Relative references to the root are resolved relative to the base origin.
    For more information see [Resolving relative references to a URL](Web-API-URL_API-Resolving_relative_references--4fe8b668fb.md).

> [!NOTE]
> The `url` and `base` arguments will each be stringified from whatever value you pass, such as an [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md) or [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) element, just like with other Web APIs that accept a string.
> In particular, you can use an existing [URL](Web-API-URL--0c7990c7b3.md) object for either argument, and it will be stringified from the object's [href](https://developer.mozilla.org/en-US/docs/Web/API/URL/href) property.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : `url` (in the case of absolute URLs) or `base` + `url` (in the case of relative references) is not a valid URL.

## Examples

Here are some examples of using the constructor.

> [!NOTE]
> [Resolving relative references to a URL](Web-API-URL_API-Resolving_relative_references--4fe8b668fb.md) provides additional examples demonstrating how different `url` and `base` values are resolved to a final absolute URL.

```js
// Base URLs:
let baseUrl = "https://developer.mozilla.org";

let a = new URL("/", baseUrl);
// => 'https://developer.mozilla.org/'

let b = new URL(baseUrl);
// => 'https://developer.mozilla.org/'

new URL("en-US/docs", b);
// => 'https://developer.mozilla.org/en-US/docs'

let d = new URL("/en-US/docs", b);
// => 'https://developer.mozilla.org/en-US/docs'

new URL("/en-US/docs", d);
// => 'https://developer.mozilla.org/en-US/docs'

new URL("/en-US/docs", a);
// => 'https://developer.mozilla.org/en-US/docs'

new URL("/en-US/docs", "https://developer.mozilla.org/fr-FR/toto");
// => 'https://developer.mozilla.org/en-US/docs'
```

Here are some examples of invalid URLs:

```js
new URL("/en-US/docs", "");
// Raises a TypeError exception as '' is not a valid URL

new URL("/en-US/docs");
// Raises a TypeError exception as '/en-US/docs' is not a valid URL

// Other cases:

new URL("http://www.example.com");
// => 'http://www.example.com/'

new URL("http://www.example.com", B);
// => 'http://www.example.com/'

new URL("", "https://example.com/?query=1");
// => 'https://example.com/?query=1' (Edge before 79 removes query arguments)

new URL("/a", "https://example.com/?query=1");
// => 'https://example.com/a' (see relative URLs)

new URL("//foo.example", "https://example.com");
// => 'https://foo.example/' (see relative URLs)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL/URL)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL/URL)

## See also

- [URL.parse()](Web-API-URL-parse_static--45c2ae4603.md), a non-throwing alternative to this constructor
- [Polyfill of `URL` in `core-js`](https://github.com/zloirock/core-js#url-and-urlsearchparams)
- The interface it belongs to: [URL](Web-API-URL--0c7990c7b3.md).
