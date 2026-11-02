---
title: MDN — URL
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URL
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c77f67571e695035151b36e7e52770852e166388d49443b04d116e1d5a99c533
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 628
---

# MDN — URL

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [URL: URL() constructor](Web-API-URL-URL--35028ff790.md) · [URL: canParse() static method](Web-API-URL-canParse_static--2558059be1.md) · [URL: createObjectURL() static method](Web-API-URL-createObjectURL_static--a6930fe5f6.md) · [URL: origin property](Web-API-URL-origin--416bc30485.md) · [URL: parse() static method](Web-API-URL-parse_static--45c2ae4603.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URL) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.URL`

## Reference text

*[worker availability: see upstream page]*

The **`URL`** interface is used to parse, construct, normalize, and encode [URLs](https://developer.mozilla.org/en-US/docs/Glossary/URL). It works by providing properties which allow you to easily read and modify the components of a URL.

You normally create a new `URL` object by specifying the URL as a string when calling its constructor, or by providing a relative URL and a base URL. You can then easily read the parsed components of the URL or make changes to the URL.

## Constructor

- [URL()](Web-API-URL-URL--35028ff790.md)
  - : Creates and returns a `URL` object from a URL string and optional base URL string.
    Throws if the passed arguments don't define a valid URL.

## Instance properties

- [hash](https://developer.mozilla.org/en-US/docs/Web/API/URL/hash)
  - : A string containing a `'#'` followed by the fragment identifier of the URL.
- [host](https://developer.mozilla.org/en-US/docs/Web/API/URL/host)
  - : A string containing the domain (that is the _hostname_) followed by (if a port was specified) a `':'` and the _port_ of the URL.
- [hostname](https://developer.mozilla.org/en-US/docs/Web/API/URL/hostname)
  - : A string containing the domain of the URL.
- [href](https://developer.mozilla.org/en-US/docs/Web/API/URL/href)
  - : A [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) that returns a string containing the whole URL.
- [origin](Web-API-URL-origin--416bc30485.md) *[read-only]*
  - : Returns a string containing the origin of the URL, that is its scheme, its domain and its port.
- [password](https://developer.mozilla.org/en-US/docs/Web/API/URL/password)
  - : A string containing the password specified before the domain name.
- [pathname](Web-API-URL-pathname--dde869973e.md)
  - : A string containing an initial `'/'` followed by the path of the URL, not including the query string or fragment.
- [port](https://developer.mozilla.org/en-US/docs/Web/API/URL/port)
  - : A string containing the port number of the URL.
- [protocol](https://developer.mozilla.org/en-US/docs/Web/API/URL/protocol)
  - : A string containing the protocol scheme of the URL, including the final `':'`.
- [search](Web-API-URL-search--df33e1060c.md)
  - : A string indicating the URL's parameter string; if any parameters are provided, this string includes all of them, beginning with the leading `?` character.
- [searchParams](https://developer.mozilla.org/en-US/docs/Web/API/URL/searchParams) *[read-only]*
  - : A [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) object which can be used to access the individual query parameters found in `search`.
- [username](https://developer.mozilla.org/en-US/docs/Web/API/URL/username)
  - : A string containing the username specified before the domain name.

## Static methods

- [canParse()](Web-API-URL-canParse_static--2558059be1.md)
  - : Returns a boolean indicating whether or not a URL defined from a URL string and optional base URL string is parsable and valid.
- [createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md)
  - : Returns a string containing a unique blob URL, that is a URL with `blob:` as its scheme, followed by an opaque string uniquely identifying the object in the browser.
- [parse()](Web-API-URL-parse_static--45c2ae4603.md)
  - : Creates and returns a `URL` object from a URL string and optional base URL string, or returns `null` if the passed parameters define an invalid `URL`.
- [revokeObjectURL()](Web-API-URL-revokeObjectURL_static--6f84ed1d23.md)
  - : Revokes an object URL previously created using [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md).

## Instance methods

- [toString()](https://developer.mozilla.org/en-US/docs/Web/API/URL/toString)
  - : Returns a string containing the whole URL. It is a synonym for [URL.href](https://developer.mozilla.org/en-US/docs/Web/API/URL/href), though it can't be used to modify the value.
- [toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/URL/toJSON)
  - : Returns a string representing the `URL` object, which is the same value as [URL.toString()](https://developer.mozilla.org/en-US/docs/Web/API/URL/toString). Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Usage notes

The constructor takes a `url` parameter, and an optional `base` parameter to use as a base if the `url` parameter is a relative URL.

Note that in the case below "dogs" is the filename segment (because it has no trailing slash), and the relative URL "cats" is interpreted relative to the _directory_ part of the base URL, which is `http://www.example.com/animals/`. See [Resolving relative references to a URL](Web-API-URL_API-Resolving_relative_references--4fe8b668fb.md) for more information.

```js
const url = new URL("cats", "http://www.example.com/animals/dogs");
console.log(url.hostname); // "www.example.com"
console.log(url.pathname); // "/animals/cats"
```

The constructor will raise an exception if the URL cannot be parsed to a valid URL.
You can either call the above code in a [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) block or use the [canParse()](Web-API-URL-canParse_static--2558059be1.md) static method to first check the URL is valid:

```js
if (URL.canParse("cats", "http://www.example.com/animals/dogs")) {
  const url = new URL("cats", "http://www.example.com/animals/dogs");
  console.log(url.hostname); // "www.example.com"
  console.log(url.pathname); // "/animals/cats"
} else {
  console.log("Invalid URL");
}
```

URL properties can be set to construct the URL:

```js
url.hash = "tabby";
console.log(url.href); // "http://www.example.com/animals/cats#tabby"
```

URLs are encoded according to the rules found in [RFC 3986](https://www.rfc-editor.org/rfc/rfc3986.html). For instance:

```js
url.pathname = "démonstration.html";
console.log(url.href); // "http://www.example.com/d%C3%A9monstration.html"
```

The [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) interface can be used to build and manipulate the URL query string.

To get the search params from the current window's URL, you can do this:

```js
// https://some.site/?id=123
const parsedUrl = new URL(window.location.href);
console.log(parsedUrl.searchParams.get("id")); // "123"
```

The [toString()](https://developer.mozilla.org/en-US/docs/Web/API/URL/toString) method of `URL` just returns the value of the [href](https://developer.mozilla.org/en-US/docs/Web/API/URL/href) property, so the constructor can be used to normalize and encode a URL directly.

```js
const response = await fetch(
  new URL("http://www.example.com/démonstration.html"),
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL)

## See also

- [Polyfill of `URL` in `core-js`](https://github.com/zloirock/core-js#url-and-urlsearchparams)
- [URL API](Web-API-URL_API--ee55cc3d9a.md)
- [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md)
- [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md).
