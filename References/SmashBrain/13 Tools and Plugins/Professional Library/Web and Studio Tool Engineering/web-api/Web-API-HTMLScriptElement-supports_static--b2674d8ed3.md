---
title: 'MDN — HTMLScriptElement: supports() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/supports_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4772a7e5e79375d3c985485a5b56f02be568347d693749cfc52fcdc932828825
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
---

# MDN — HTMLScriptElement: supports() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) · [Speculation Rules API](Web-API-Speculation_Rules_API--f372be217e.md) · [Worker: Worker() constructor](Web-API-Worker-Worker--4ec6c69720.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [`<script type="importmap">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-script-type-importmap--2aed43c83e.md) · [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/supports_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/supports_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/supports_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.HTMLScriptElement.supports_static`

## Reference text

The **`supports()`** static method of the [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) interface provides a simple and consistent method to feature-detect what types of scripts are supported by the user agent.

The method is expected to return `true` for classic and module scripts, which are supported by most modern browsers.

## Syntax

```js-nolint
HTMLScriptElement.supports(type)
```

### Parameters

- `type`
  - : A string literal that indicates the type of script for which support is to be checked.
    Supported values are case sensitive, and include:
    - `"classic"`
      - : Test if _classic scripts_ are supported.
        "Classic" scripts are the normal/traditional JavaScript files that predate module scripts.
    - `"module"`
      - : Test if [module scripts](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) are supported.
    - `"importmap"`
      - : Test if [import maps](../web-html/Web-HTML-Reference-Elements-script-type-importmap--2aed43c83e.md) are supported.
    - `"speculationrules"`
      - : Test if [speculation rules](Web-API-Speculation_Rules_API--f372be217e.md) are supported and enabled.

    Any other value will cause the method to return `false`.

### Return value

Returns `true` if the indicated script type is supported and `false` otherwise.

## Examples

The code below shows how to check if `HTMLScriptElement.supports()` is defined, and if so, to use it to test whether particular types of scripts are supported.

```js
const log = document.getElementById("log");

function checkSupport(type) {
  const result = HTMLScriptElement.supports(type) ? "true" : "false";
  log.textContent += `HTMLScriptElement.supports('${type}') is ${result}\n`;
}

if (typeof HTMLScriptElement.supports === "undefined") {
  log.textContent = "HTMLScriptElement.supports() method is not supported";
} else {
  // Check if various script types are supported
  checkSupport("module");
  checkSupport("classic");
  checkSupport("importmap");
  checkSupport("speculationrules");
  // Any other value will cause the method to return false
  checkSupport("anything else");
}
```

```html hidden
<textarea id="log" rows="6" cols="80"></textarea>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/supports_static)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/supports_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/supports_static)

## See also

- [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md)
- [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)
- [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md)
- [Worker](Web-API-Worker-Worker--4ec6c69720.md) constructor
