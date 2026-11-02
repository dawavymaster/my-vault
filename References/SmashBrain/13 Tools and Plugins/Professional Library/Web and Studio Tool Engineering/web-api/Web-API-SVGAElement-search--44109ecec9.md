---
title: 'MDN — SVGAElement: search property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/search
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 13df88b778765af586528c76beb1ba8a690c513d0ee2106b45dca8f17301205a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
upstream_status:
- experimental
---

# MDN — SVGAElement: search property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [SVGAElement](Web-API-SVGAElement--9570012226.md) · [URL: search property](Web-API-URL-search--df33e1060c.md) · [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) · [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [<a>](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/search) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgaelement/search/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgaelement/search/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGAElement.search`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/search)

The **`search`** property of the [SVGAElement](Web-API-SVGAElement--9570012226.md) interface represents the element's query string.
It is a `"?"` followed by the parameters of the SVG [a](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md) element's [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md). If the URL does not have any parameters, this property contains an empty string, `""`.

This property can be set to change the query string of the URL. When setting, a single `"?"` prefix is added to the provided value, if not already present, and setting it to `""` removes the query string. Setting it also rewrites the element's [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) attribute as a complete, absolute URL.

The query is [percent-encoded](../glossary/Glossary-Percent-encoding--d7022a533d.md) when setting but not percent-decoded when reading.

See [URL.search](Web-API-URL-search--df33e1060c.md) for more information.

## Value

A string.

## Examples

### Getting the search string from an SVG link

Given the following SVG:

```html live-sample___svgaelement-search
<svg viewBox="0 0 200 30" xmlns="http://www.w3.org/2000/svg">
  <a id="link" href="https://example.com/search?q=svg">
    <text x="0" y="20">Search for SVG</text>
  </a>
</svg>
```

```html hidden live-sample___svgaelement-search
<pre id="log"></pre>
```

```css hidden live-sample___svgaelement-search
svg {
  width: 200px;
  height: 30px;
}
svg a text {
  fill: blue;
  text-decoration: underline;
}
#log {
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden live-sample___svgaelement-search
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
}
```

We can read the query string of the link:

```js live-sample___svgaelement-search
const link = document.getElementById("link");

log(`search: "${link.search}"`); // search: "?q=svg"
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/search)

### Advanced parsing using URLSearchParams

Alternatively, [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) can be used to read individual parameters out of the query string:

```html live-sample___svgaelement-search-params
<svg viewBox="0 0 200 30" xmlns="http://www.w3.org/2000/svg">
  <a id="link" href="https://example.com/search?q=svg">
    <text x="0" y="20">Search for SVG</text>
  </a>
</svg>
```

```html hidden live-sample___svgaelement-search-params
<pre id="log"></pre>
```

```css hidden live-sample___svgaelement-search-params
svg {
  width: 200px;
  height: 30px;
}
svg a text {
  fill: blue;
  text-decoration: underline;
}
#log {
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden live-sample___svgaelement-search-params
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
}
```

```js live-sample___svgaelement-search-params
const link = document.getElementById("link");
const params = new URLSearchParams(link.search);

log(`q: "${params.get("q")}"`); // q: "svg"
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/search)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/search)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/search)

## See also

- SVG [a](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md) element
- [HTMLAnchorElement.search](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/search)
