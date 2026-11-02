---
title: 'MDN — Node: baseURI property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/baseURI
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b1398d72fce61de70014d9f978250130bf80268220cd6e305822548f5397e66
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — Node: baseURI property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Node](Web-API-Node--b814dc1657.md) · [Window: location property](Web-API-Window-location--ecdb89d87d.md) · [`<base>` HTML document base URL element](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/baseURI) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/baseuri/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/baseuri/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Node.baseURI`

## Reference text

The read-only **`baseURI`** property of the [Node](Web-API-Node--b814dc1657.md) interface
returns the absolute base URL of the document containing the node.

The base URL is used to resolve relative URLs when the browser needs to obtain an absolute URL, for example when processing the HTML [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element's `src` attribute or the `xlink:href` *[deprecated]* or `href` attributes in SVG.

Although this property is read-only, its value is determined by an algorithm each time
the property is accessed, and may change if the conditions changed.

The base URL is determined as follows:

1. By default, the base URL is the location of the document (as determined by [window.location](Web-API-Window-location--ecdb89d87d.md)).
2. If it is an HTML Document and there is a [Base](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md) element in the document,
   the `href` value of the _first_ `Base` element with such an attribute is used instead.

## Value

A string representing the base URL of the [Node](Web-API-Node--b814dc1657.md).

## Examples

### Without \<base>

```html
<output>Not calculated</output>
```

```js
const output = document.querySelector("output");
output.value = output.baseURI;
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/baseURI)

### With \<base>

```html
<base href="https://developer.mozilla.org/modified_base_uri/" />
<output>Not calculated</output>
```

```js
const output = document.querySelector("output");
output.value = output.baseURI;
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/baseURI)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/baseURI)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/baseURI)

## See also

- [base](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md) element.
