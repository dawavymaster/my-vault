---
title: MDN — URL API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URL_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 97464b13d90fb848e300ede10680b85888c8543ed5c6e1a18434def42727e965
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 554
---

# MDN — URL API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [URL](Web-API-URL--0c7990c7b3.md) · [URL: pathname property](Web-API-URL-pathname--dde869973e.md) · [URL: search property](Web-API-URL-search--df33e1060c.md) · [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) · [`<url>` CSS type](../web-css/Web-CSS-Reference-Values-url_value--400b4d5840.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URL_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.URL', 'api.URLSearchParams']`
- spec-urls: `https://url.spec.whatwg.org/#api`

## Reference text

[MDN DefaultAPISidebar — URL API](https://developer.mozilla.org/en-US/docs/Web/API/URL_API) *[worker availability: see upstream page]*

The URL API is a component of the URL standard, which defines what constitutes a valid [Uniform Resource Locator](https://developer.mozilla.org/en-US/docs/Glossary/URL) and the API that accesses and manipulates URLs. The URL standard also defines concepts such as domains, hosts, and IP addresses, and also attempts to describe in a standard way the legacy `application/x-www-form-urlencoded` [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) used to submit web forms' contents as a set of key/value pairs.

## Concepts and usage

The majority of the URL standard is taken up by the [definition of a URL](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) and how it is structured and parsed. Also covered are definitions of various terms related to addressing of computers on a network, and the algorithms for parsing IP addresses and DOM addresses are specified. More interesting to most developers is the API itself.

### Accessing URL components

Creating an [URL](Web-API-URL--0c7990c7b3.md) object for a given URL parses the URL and provides quick access to its constituent parts through its properties.

```js
let addr = new URL("https://developer.mozilla.org/en-US/docs/Web/API/URL_API");
let host = addr.host;
let path = addr.pathname;
```

The snippet above creates a `URL` object for the article you're reading right now, then fetches the [host](https://developer.mozilla.org/en-US/docs/Web/API/URL/host) and [pathname](Web-API-URL-pathname--dde869973e.md) properties. In this case, those strings are `developer.mozilla.org` and `/en-US/docs/Web/API/URL_API`, respectively.

### Changing the URL

Most of the properties of `URL` are settable; you can write new values to them to alter the URL represented by the object. For example, to create a URL and set its username:

```js
let myUsername = "some-guy";
let addr = new URL("https://example.com/login");
addr.username = myUsername;
```

Setting the value of [username](https://developer.mozilla.org/en-US/docs/Web/API/URL/username) not only sets that property's value, but it updates the overall URL. After executing the code snippet above, the value returned by [href](https://developer.mozilla.org/en-US/docs/Web/API/URL/href) is `https://some-guy@example.com/login`. This is true for any of the writable properties.

### Queries

The [search](Web-API-URL-search--df33e1060c.md) property on a `URL` contains the query string portion of the URL. For example, if the URL is `https://example.com/login?user=some-guy&page=news`, then the value of the `search` property is `?user=some-guy&page=news`. You can also look up the values of individual parameters with the [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) object's [get()](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/get) method:

```js
let addr = new URL("https://example.com/login?user=some-guy&page=news");
try {
  loginUser(addr.searchParams.get("user"));
  gotoPage(addr.searchParams.get("page"));
} catch (err) {
  showErrorMessage(err);
}
```

For example, in the above snippet, the username and target page are taken from the query and passed to appropriate functions that are used by the site's code to log in and route the user to their desired destination within the site.

Other functions within `URLSearchParams` let you change the value of keys, add and delete keys and their values, and even sort the list of parameters.

## Interfaces

The URL API is a simple one, with only a couple of interfaces to its name:

- [URL](Web-API-URL--0c7990c7b3.md)
  - : Can be used to parse, construct, normalize, and encode [URLs](https://developer.mozilla.org/en-US/docs/Glossary/URL).
- [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md)
  - : Defines utility methods to work with the query string of a URL.

## Examples

### Parsing URL parameters using the URL API

You could process URL parameters by parsing a URL as a string, splitting it on certain characters or using regular expressions, but it's much easier to create a new `URL` object for this. The example below gets the document URL from [`document.location.href`](https://developer.mozilla.org/en-US/docs/Web/API/Document/location), sorts the parameters using [URLSearchParams.sort()](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/sort), then extracts the keys using `URLSearchParams.keys`.

For each key in the document URL, we add rows to a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element, one for each key found in the parameters, with the first column containing the key's name, and the second column containing the value:

```js
const table = document.querySelector(".param-table");

const url = new URL(document.location.href);
url.searchParams.sort();
const keys = url.searchParams.keys();

for (let key of keys) {
  let val = url.searchParams.get(key);
  let row = document.createElement("tr");
  let cell = document.createElement("td");
  cell.innerText = key;
  row.appendChild(cell);
  cell = document.createElement("td");
  cell.innerText = val;
  row.appendChild(cell);
  table.appendChild(row);
}
```

You can try a [live version of this example](https://mdn.github.io/dom-examples/url-params/) and [view the full source code on GitHub](https://github.com/mdn/dom-examples/tree/main/url-params).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL_API)

## See also

- [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch%20API)
- CSS [&lt;url&gt;](../web-css/Web-CSS-Reference-Values-url_value--400b4d5840.md) type
- [encodeURI()](../web-javascript/Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md)
- [encodeURIComponent()](../web-javascript/Web-JavaScript-Reference-Global_Objects-encodeURIComponent--7baa4d1656.md)
