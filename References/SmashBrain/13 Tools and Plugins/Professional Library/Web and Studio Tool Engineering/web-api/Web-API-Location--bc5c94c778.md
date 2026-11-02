---
title: MDN — Location
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Location
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b4d6d30a2fe71a9928ce375916ac9cb4fd891ab40592bce0ad81d9dd2453d19b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 356
---

# MDN — Location

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMStringList](Web-API-DOMStringList--fe69e93b80.md) · [Document](Web-API-Document--50ea3a2869.md) · [History](Web-API-History--03b1b9a6f2.md) · [Location: ancestorOrigins property](Web-API-Location-ancestorOrigins--bb39671a4d.md) · [Location: assign() method](Web-API-Location-assign--ef262455f5.md) · [URL](Web-API-URL--0c7990c7b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Location) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/location/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/location/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Location`

## Reference text

The **`Location`** interface represents the location (URL) of the object it is linked to. Changes done on it are reflected on the object it relates to. Both the [Document](Web-API-Document--50ea3a2869.md) and [Window](Web-API-Window--0813be973f.md) interface have such a linked `Location`, accessible via [Document.location](https://developer.mozilla.org/en-US/docs/Web/API/Document/location) and [Window.location](Web-API-Window-location--ecdb89d87d.md) respectively.

## Location anatomy

Hover over the URL segments below to highlight their meaning:

```html hidden
<span id="href" title="href"
  ><span id="origin" title="origin"
    ><span id="protocol" title="protocol">https:</span>//<span
      id="host"
      title="host"
      ><span id="hostname" title="hostname">example.org</span>:<span
        id="port"
        title="port"
        >8080</span
      ></span
    ></span
  ><span id="pathname" title="pathname">/foo/bar</span
  ><span id="search" title="search">?q=baz</span
  ><span id="hash" title="hash">#bang</span></span
>
```

```css hidden
html {
  display: table;
  width: 100%;
}

body {
  display: table-cell;
  text-align: center;
  vertical-align: middle;
  font-family: "Georgia";
  font-size: 200%;
  line-height: 1em;
  white-space: nowrap;
}

[title] {
  position: relative;
  display: inline-block;
  box-sizing: border-box;
  line-height: 2em;
  cursor: pointer;
  color: gray;
}

[title]::before {
  content: attr(title);
  font-family: monospace;
  position: absolute;
  top: 100%;
  width: 100%;
  left: 50%;
  margin-left: -50%;
  font-size: 50%;
  line-height: 1.5;
  background: black;
}

[title]:hover::before,
:target::before {
  background: black;
  color: yellow;
}

[title] [title]::before {
  margin-top: 1.5em;
}

[title] [title] [title]::before {
  margin-top: 3em;
}

[title] [title] [title] [title]::before {
  margin-top: 4.5em;
}

[title]:hover,
:target {
  position: relative;
  z-index: 1;
  outline: 50em solid rgb(255 255 255 / 80%);
}
```

```js hidden
document.body.addEventListener("click", (event) => {
  event.preventDefault();

  window.location.hash = event.target.hasAttribute("id")
    ? `#${event.target.getAttribute("id")}`
    : "";
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Location)

## Instance properties

- [Location.ancestorOrigins](Web-API-Location-ancestorOrigins--bb39671a4d.md) *[read-only]*
  - : A static [DOMStringList](Web-API-DOMStringList--fe69e93b80.md) containing, in reverse order, the origins of all ancestor browsing contexts of the document associated with the given `Location` object.
- [Location.href](https://developer.mozilla.org/en-US/docs/Web/API/Location/href)
  - : A [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) that returns a string containing the entire URL. If changed, the associated document navigates to the new page. It can be set from a different origin than the associated document.
- [Location.protocol](https://developer.mozilla.org/en-US/docs/Web/API/Location/protocol)
  - : A string containing the protocol scheme of the URL, including the final `':'`.
- [Location.host](https://developer.mozilla.org/en-US/docs/Web/API/Location/host)
  - : A string containing the host, that is the _hostname_, a `':'`, and the _port_ of the URL.
- [Location.hostname](https://developer.mozilla.org/en-US/docs/Web/API/Location/hostname)
  - : A string containing the domain of the URL.
- [Location.port](https://developer.mozilla.org/en-US/docs/Web/API/Location/port)
  - : A string containing the port number of the URL.
- [Location.pathname](https://developer.mozilla.org/en-US/docs/Web/API/Location/pathname)
  - : A string containing an initial `'/'` followed by the path of the URL, not including the query string or fragment.
- [Location.search](https://developer.mozilla.org/en-US/docs/Web/API/Location/search)
  - : A string containing a `'?'` followed by the parameters or "query string" of the URL. Modern browsers provide [`URLSearchParams`](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/get) and [`URL.searchParams`](https://developer.mozilla.org/en-US/docs/Web/API/URL/searchParams) to make it easy to parse out the parameters from the query string.
- [Location.hash](https://developer.mozilla.org/en-US/docs/Web/API/Location/hash)
  - : A string containing a `'#'` followed by the fragment identifier of the URL.
- [Location.origin](https://developer.mozilla.org/en-US/docs/Web/API/Location/origin) *[read-only]*
  - : Returns a string containing the canonical form of the origin of the specific location.

## Instance methods

- [Location.assign()](Web-API-Location-assign--ef262455f5.md)
  - : Loads the resource at the URL provided in parameter.
- [Location.reload()](https://developer.mozilla.org/en-US/docs/Web/API/Location/reload)
  - : Reloads the current URL, like the Refresh button.
- [Location.replace()](https://developer.mozilla.org/en-US/docs/Web/API/Location/replace)
  - : Replaces the current resource with the one at the provided URL (redirects to the provided URL). The difference from the `assign()` method and setting the `href` property is that after using `replace()` the current page will not be saved in session [History](Web-API-History--03b1b9a6f2.md), meaning the user won't be able to use the _back_ button to navigate to it.
- [Location.toString()](https://developer.mozilla.org/en-US/docs/Web/API/Location/toString)
  - : Returns a string containing the whole URL. It is a synonym for [Location.href](https://developer.mozilla.org/en-US/docs/Web/API/Location/href), though it can't be used to modify the value.

## Examples

```js
// location: https://developer.mozilla.org:8080/en-US/search?q=URL#search-results-close-container
const loc = document.location;
console.log(loc.href); // https://developer.mozilla.org:8080/en-US/search?q=URL#search-results-close-container
console.log(loc.protocol); // https:
console.log(loc.host); // developer.mozilla.org:8080
console.log(loc.hostname); // developer.mozilla.org
console.log(loc.port); // 8080
console.log(loc.pathname); // /en-US/search
console.log(loc.search); // ?q=URL
console.log(loc.hash); // #search-results-close-container
console.log(loc.origin); // https://developer.mozilla.org:8080

location.assign("http://another.site"); // load another page
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Location)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Location)

## See also

- Two `Location` properties: [Window.location](Web-API-Window-location--ecdb89d87d.md) and [Document.location](https://developer.mozilla.org/en-US/docs/Web/API/Document/location).
- URL manipulation interfaces: [URL](Web-API-URL--0c7990c7b3.md) and [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md).
