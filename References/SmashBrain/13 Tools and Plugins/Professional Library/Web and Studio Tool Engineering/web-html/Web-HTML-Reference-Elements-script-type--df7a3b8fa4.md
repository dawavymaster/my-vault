---
title: MDN — `<script type>` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39e1c6f2e39d1dff8d3fba5b47e0ef19746e609d0f8a609eafa1eddf3d02cdd2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 363
---

# MDN — `<script type>` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<script>` HTML script element](Web-HTML-Reference-Elements-script--95b9671d49.md) · [`<script type="importmap">` HTML attribute value](Web-HTML-Reference-Elements-script-type-importmap--2aed43c83e.md) · [`<script type="speculationrules">` HTML attribute value](Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md) · [Media types (MIME types)](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/script/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/script/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.elements.script.type`

## Reference text

The **`type`** attribute of the [`<script>`](Web-HTML-Reference-Elements-script--95b9671d49.md) element indicates the _type_ of script represented by the element: a classic script, an import map, a JavaScript module, speculation rules, or a data block.

## Value

The value of this attribute indicates the type of data represented by the script, and will be one of the following:

- **Attribute is not set (default), an empty string, or a JavaScript MIME type**
  - : Indicates that the script is a "classic script", containing JavaScript code.
    Authors are encouraged to omit the attribute if the script refers to JavaScript code rather than specify a MIME type.
    JavaScript MIME types are [listed in the IANA media types specification](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md).
- [`importmap`](Web-HTML-Reference-Elements-script-type-importmap--2aed43c83e.md)
  - : This value indicates that the body of the element contains an import map.
    The import map is a JSON object that developers can use to control how the browser resolves module specifiers when importing [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md).
- `module`
  - : This value causes the code to be treated as a JavaScript module.
    The processing of the script contents is deferred.
    The `charset` and `defer` attributes have no effect.
    For information on using `module`, see our [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) guide.
    Unlike classic scripts, module scripts require the use of the CORS protocol for cross-origin fetching.
- [`speculationrules`](Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md) *[experimental]*
  - : This value indicates that the body of the element contains speculation rules.
    Speculation rules take the form of a JSON object that determine what resources should be prefetched or prerendered by the browser. This is part of the [Speculation Rules API](https://developer.mozilla.org/en-US/docs/Web/API/Speculation%20Rules%20API).
- **Any other value**
  - : The embedded content is treated as a data block, and won't be processed by the browser.
    Developers must use a valid MIME type that is not a JavaScript MIME type to denote data blocks.
    All of the other attributes will be ignored, including the `src` attribute.

> [!NOTE]
> In earlier browsers, the type identified the scripting language of the embedded or imported (via the `src` attribute) code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type)
