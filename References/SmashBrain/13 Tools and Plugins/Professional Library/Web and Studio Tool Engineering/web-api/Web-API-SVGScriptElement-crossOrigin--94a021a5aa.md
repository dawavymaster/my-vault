---
title: 'MDN — SVGScriptElement: crossOrigin property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement/crossOrigin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 914784b75975e2e7f179c72ddebb07ea7a74c5dc13c908cab937d83763880dc5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — SVGScriptElement: crossOrigin property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [HTMLLinkElement: crossOrigin property](Web-API-HTMLLinkElement-crossOrigin--324111324c.md) · [HTMLMediaElement: crossOrigin property](Web-API-HTMLMediaElement-crossOrigin--ad21c3d74f.md) · [HTMLScriptElement: crossOrigin property](Web-API-HTMLScriptElement-crossOrigin--0e449a8ec8.md) · [Request: credentials property](Web-API-Request-credentials--6a56f4f003.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement/crossOrigin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgscriptelement/crossorigin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgscriptelement/crossorigin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGScriptElement.crossOrigin`

## Reference text

The **`crossOrigin`** property of the [SVGScriptElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement) interface reflects the [Cross-Origin Resource Sharing](../glossary/Glossary-CORS--da176def7b.md) settings for the `<script>` element. For classic scripts from other [origins](../glossary/Glossary-Origin--63ebd9f4a6.md), this controls whether full error information will be exposed. For module scripts, it controls the script itself and any scripts it imports. See [CORS settings attributes](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for details.

## Value

A string containing a keyword specifying the CORS mode to use when fetching the resource. Possible values are:

- `anonymous` or an empty string (`""`)
  - : Requests sent by the [SVGScriptElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement) will use the `cors` [Request.mode](Web-API-Request-mode--ccf8750b05.md) and the `same-origin` [Request.credentials](Web-API-Request-credentials--6a56f4f003.md) mode. This means that CORS is enabled and credentials are sent _if_ the resource is fetched from the same origin from which the document was loaded.
- `use-credentials`
  - : Requests sent by the [SVGScriptElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement) will use the `cors` [Request.mode](Web-API-Request-mode--ccf8750b05.md) and the `include` [Request.credentials](Web-API-Request-credentials--6a56f4f003.md) mode. All resources requested by the element will use CORS, regardless of which domain the fetch is from.

If the `crossOrigin` property is specified with any other value, it is the same as specifying it as `anonymous`.

If the `crossOrigin` property is not specified, the resource is fetched without CORS (equivalent to using the `no-cors` [Request.mode](Web-API-Request-mode--ccf8750b05.md) and the `same-origin` [Request.credentials](Web-API-Request-credentials--6a56f4f003.md) mode).

## Examples

### Accessing the `crossOrigin` property

```html
<svg xmlns="http://www.w3.org/2000/svg" width="400" height="200">
  <script
    id="myScript"
    href="https://example.com/script.js"
    crossorigin="anonymous"></script>
</svg>
```

```js
const scriptElement = document.getElementById("myScript");
console.log(scriptElement.crossOrigin); // Output: "anonymous"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement/crossOrigin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement/crossOrigin)

## See also

- [HTMLScriptElement.crossOrigin](Web-API-HTMLScriptElement-crossOrigin--0e449a8ec8.md)
- [HTMLImageElement.crossOrigin](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/crossOrigin)
- [HTMLLinkElement.crossOrigin](Web-API-HTMLLinkElement-crossOrigin--324111324c.md)
- [HTMLMediaElement.crossOrigin](Web-API-HTMLMediaElement-crossOrigin--ad21c3d74f.md)
