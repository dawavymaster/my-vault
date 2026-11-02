---
title: 'MDN — URL: parse() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URL/parse_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 777bb4c8c3811cd4ad72804d318802af28e18d29b05391f9ff9580c851b7b821
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 537
---

# MDN — URL: parse() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md) · [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) · [URL](Web-API-URL--0c7990c7b3.md) · [URL: URL() constructor](Web-API-URL-URL--35028ff790.md) · [URL: canParse() static method](Web-API-URL-canParse_static--2558059be1.md) · [Resolving relative references to a URL](Web-API-URL_API-Resolving_relative_references--4fe8b668fb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URL/parse_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/parse_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/parse_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.URL.parse_static`

## Reference text

*[worker availability: see upstream page]*

The **`URL.parse()`** static method of the [URL](Web-API-URL--0c7990c7b3.md) interface returns a newly created [URL](Web-API-URL--0c7990c7b3.md) object representing the URL defined by the parameters.

If the given base URL or the resulting URL are not parsable and valid URLs, `null` is returned.
This is an alternative to using the [URL()](Web-API-URL-URL--35028ff790.md) constructor to construct a `URL` within a [try...catch](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) block, or using [canParse()](Web-API-URL-canParse_static--2558059be1.md) to check the parameters and returning `null` if the method returns `false`.

## Syntax

```js-nolint
URL.parse(url)
URL.parse(url, base)
```

### Parameters

- `url`
  - : A string or any other object with a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) that represents an absolute URL or a relative reference to a URL.
    If `url` is a relative reference, `base` is required, and is used to resolve the final URL.
    If `url` is an absolute URL, a given `base` will not be used to create the resulting URL.
- `base` *[optional]*
  - : A string representing the base URL to use in cases where `url` is a relative URL.
    If not specified, it defaults to `undefined`.

    When you specify a `base` URL, the resolved URL is not simply a concatenation of `url` and `base`.
    Relative references to the parent and current directory are resolved are relative to the current directory of the `base` URL, which includes only path segments up until the last forward-slash, but not any after.
    Relative references to the root are resolved relative to the base origin.
    For more information see [Resolving relative references to a URL](Web-API-URL_API-Resolving_relative_references--4fe8b668fb.md).

> [!NOTE]
> The `url` and `base` arguments will each be stringified from whatever value you pass, such as an [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md) or [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) element, just like with other Web APIs that accept a string.
> In particular, you can use an existing [URL](Web-API-URL--0c7990c7b3.md) object for either argument, and it will be stringified from the object's [href](https://developer.mozilla.org/en-US/docs/Web/API/URL/href) property.

### Return value

A `URL` if the parameters can be resolved to a valid URL; `null` otherwise.

## Examples

[Resolving relative references to a URL](Web-API-URL_API-Resolving_relative_references--4fe8b668fb.md) and [`URL()` constructor](Web-API-URL-URL--35028ff790.md) provide additional examples demonstrating how different `url` and `base` values are resolved to a final absolute URL (though primarily using `URL()`).

### Using URL.parse()

This live example demonstrates how to use the `URL.parse()` static method for a few different absolute and relative reference values.

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 100px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.getElementById("log");
function log(text) {
  logElement.innerText += `${text}\n`;
}
```

First we check that the `URL.parse()` method is supported using the condition `"parse" in URL`.
If the method is supported we log the result of checking an absolute URL, a relative reference and a base URL, a relative reference with a more [complicated base URL](Web-API-URL_API-Resolving_relative_references--4fe8b668fb.md), a valid absolute URL with a valid base URL (which is not used), and an invalid base URL that results in the method returning `null`.

We also log the case when `URL.parse()` is not supported.

```js
if ("parse" in URL) {
  // Absolute URL
  let result = URL.parse("https://developer.mozilla.org/en-US/docs");
  log(`[1]: ${result.href}`);

  // Relative reference to a valid base URL
  result = URL.parse("en-US/docs", "https://developer.mozilla.org");
  log(`[2]: ${result.href}`);

  // Relative reference to a "complicated" valid base URL
  // (only the scheme and domain are used to resolve url)
  result = URL.parse(
    "/different/place",
    "https://developer.mozilla.org:443/some/path?id=4",
  );
  log(`[3]: ${result.href}`);

  // Absolute url argument (base URL ignored)
  result = URL.parse(
    "https://example.org/some/docs",
    "https://developer.mozilla.org",
  );
  log(`[4]: ${result.href}`);

  // Invalid base URL (missing colon)
  result = URL.parse("en-US/docs", "https//developer.mozilla.org");
  log(`[5]: ${result}`);
} else {
  log("URL.parse() not supported");
}
```

Last of all, the code below demonstrates that the arguments don't have to be strings, by passing an `URL` object for the `base` parameter.

```js
if ("parse" in URL) {
  // Relative reference with base URL supplied as a URL object
  result = URL.parse("/en-US/docs", new URL("https://developer.mozilla.org/"));
  log(`[6]: ${result.href}`);
}
```

The results of each of the checks are shown below.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL/parse_static)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL/parse_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL/parse_static)

## See also

- [`URL()` constructor](Web-API-URL-URL--35028ff790.md), which throws if the passed parameters define an invalid URL
- [A polyfill of `URL.parse()`](https://github.com/zloirock/core-js#url-and-urlsearchparams) is available in [`core-js`](https://github.com/zloirock/core-js)
