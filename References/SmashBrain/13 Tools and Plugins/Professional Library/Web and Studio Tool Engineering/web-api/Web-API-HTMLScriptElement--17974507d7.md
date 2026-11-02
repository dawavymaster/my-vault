---
title: MDN — HTMLScriptElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6d2b51f3ea86c8781568abb00fbcd4dd51a8e28b328708a25a6bbd34c03d3aae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 973
---

# MDN — HTMLScriptElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [Document: DOMContentLoaded event](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [Element: outerHTML property](Web-API-Element-outerHTML--634aa33351.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLScriptElement`

## Reference text

HTML [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements expose the **`HTMLScriptElement`** interface, which provides special properties and methods for manipulating the behavior and execution of `<script>` elements (beyond the inherited [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface).

JavaScript files should be served with the `text/javascript` [MIME type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md), but browsers are lenient and block them only if the script is served with an image type (`image/*`), video type (`video/*`), audio type (`audio/*`), or `text/csv`. If the script is blocked, its element receives an [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event) event; otherwise, it receives a [load](Web-API-Window-load_event--2e859ee927.md) event.

> [!NOTE]
> When inserted using the [Document.write()](https://developer.mozilla.org/en-US/docs/Web/API/Document/write) method, [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements execute (typically synchronously), but when inserted using [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md) or [Element.outerHTML](Web-API-Element-outerHTML--634aa33351.md), they do not execute at all.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLScriptElement.attributionSrc](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/attributionSrc) *[secure context required]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Gets and sets the [`attributionsrc`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attribute on a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element programmatically, reflecting the value of that attribute. `attributionsrc` specifies that you want the browser to send an [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible) header along with the script resource request. On the server-side this is used to trigger sending an [Attribution-Reporting-Register-Source](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Source) or [Attribution-Reporting-Register-Trigger](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Trigger) header in the response, to register a JavaScript-based [attribution source](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API/Registering_sources#javascript-based_event_sources) or [attribution trigger](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API/Registering_triggers#javascript-based_attribution_triggers), respectively.
- [HTMLScriptElement.async](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/async)
  - : A boolean value that controls how the script should be executed. For classic scripts, if the `async` property is set to `true`, the external script will be fetched in parallel to parsing and evaluated as soon as it is available. For [module scripts](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md), if the `async` property is set to `true`, the script and all their dependencies will be fetched in parallel to parsing and evaluated as soon as they are available.
- [HTMLScriptElement.blocking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/blocking)
  - : A string indicating that certain operations should be blocked on the fetching of the script. It reflects the `blocking` attribute of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
- `HTMLScriptElement.charset` *[deprecated]*
  - : A string representing the character encoding of an external script. It reflects the [`charset`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attribute.
- [HTMLScriptElement.crossOrigin](Web-API-HTMLScriptElement-crossOrigin--0e449a8ec8.md)
  - : A string reflecting the [CORS setting](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for the script element. For classic scripts from other [origins](../glossary/Glossary-Origin--63ebd9f4a6.md), this controls if error information will be exposed.
- [HTMLScriptElement.defer](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/defer)
  - : A boolean value that controls how the script should be executed. For classic scripts, if the `defer` property is set to `true`, the external script will be executed after the document has been parsed, but before firing [DOMContentLoaded](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event. For [module scripts](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md), the `defer` property has no effect.
- `HTMLScriptElement.event` *[deprecated]*
  - : A string; an obsolete way of registering event handlers on elements in an HTML document.
- [HTMLScriptElement.fetchPriority](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/fetchPriority)
  - : An optional string representing a hint given to the browser on how it should prioritize fetching of an external script relative to other external scripts. If this value is provided, it must be one of the possible permitted values: `high` to fetch at a high priority, `low` to fetch at a low priority, or `auto` to indicate no preference (which is the default). It reflects the `fetchpriority` attribute of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
- [HTMLScriptElement.innerText](Web-API-HTMLScriptElement-innerText--16a9ef99a9.md)
  - : A property that represents the inline text content of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element as though it were rendered text.
    The property accepts either a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) object or a string.
- [HTMLScriptElement.integrity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/integrity)
  - : A string that contains inline metadata that a browser can use to verify that a fetched resource has been delivered without unexpected manipulation. It reflects the `integrity` attribute of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
- [HTMLScriptElement.noModule](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/noModule)
  - : A boolean value that if true, stops the script's execution in browsers that support [ES modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) — used to run fallback scripts in older browsers that do _not_ support JavaScript modules.
- [HTMLScriptElement.referrerPolicy](Web-API-HTMLScriptElement-referrerPolicy--12ed8c1352.md)
  - : A string that reflects the [`referrerPolicy`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) HTML attribute indicating which referrer to use when fetching the script, and fetches done by that script.
- [HTMLScriptElement.src](Web-API-HTMLScriptElement-src--99b43d4259.md)
  - : A [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) or string representing the URL of an external script; this can be used as an alternative to embedding a script directly within a document.
    It reflects the `src` attribute of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
- [HTMLScriptElement.text](Web-API-HTMLScriptElement-text--4af21fa022.md)
  - : A property that represents the inline text content of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
    The property accepts either a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) object or a string.
    It acts the same way as the [`textContent`](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md) property.
- [HTMLScriptElement.textContent](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md)
  - : A property that represents the inline text content of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
    The property is redefined from [Node](Web-API-Node-textContent--bc984df7ef.md) to support [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) as an input.
    On this element it behaves exactly like the [`text`](Web-API-HTMLScriptElement-text--4af21fa022.md) property.
- [HTMLScriptElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/type)
  - : A string representing the type of the script.
    It reflects the `type` attribute of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.

## Static methods

- [HTMLScriptElement.supports()](Web-API-HTMLScriptElement-supports_static--b2674d8ed3.md)
  - : Returns `true` if the browser supports scripts of the specified type and `false` otherwise.
    This method provides a simple and unified method for script-related feature detection.

## Instance methods

_No specific methods; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Events

_No specific events; inherits events from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Examples

### Dynamically importing scripts

Let's create a function that imports new scripts within a document creating a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) node _immediately before_ the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) that hosts the following code (through [document.currentScript](https://developer.mozilla.org/en-US/docs/Web/API/document/currentScript)).
These scripts will be **asynchronously** executed.
For more details, see the [`defer`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/defer) and [`async`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/async) properties.

```js
function loadError(oError) {
  throw new URIError(`The script ${oError.target.src} didn't load correctly.`);
}

function prefixScript(url, onloadFunction) {
  const newScript = document.createElement("script");
  newScript.onerror = loadError;
  if (onloadFunction) {
    newScript.onload = onloadFunction;
  }
  document.currentScript.parentNode.insertBefore(
    newScript,
    document.currentScript,
  );
  newScript.src = url;
}
```

This next function, instead of prepending the new scripts immediately before the [document.currentScript](https://developer.mozilla.org/en-US/docs/Web/API/document/currentScript) element, appends them as children of the [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) tag.

```js
function loadError(oError) {
  throw new URIError(`The script ${oError.target.src} didn't load correctly.`);
}

function affixScriptToHead(url, onloadFunction) {
  const newScript = document.createElement("script");
  newScript.onerror = loadError;
  if (onloadFunction) {
    newScript.onload = onloadFunction;
  }
  document.head.appendChild(newScript);
  newScript.src = url;
}
```

Sample usage:

```js
affixScriptToHead("myScript1.js");
affixScriptToHead("myScript2.js", () => {
  alert('The script "myScript2.js" has been correctly loaded.');
});
```

### Checking if a script type is supported

[HTMLScriptElement.supports()](Web-API-HTMLScriptElement-supports_static--b2674d8ed3.md) provides a unified mechanism for checking whether a browser supports particular types of scripts.

The example below shows how to check for module support, using the existence of the `noModule` attribute as a fallback.

```js
function checkModuleSupport() {
  if ("supports" in HTMLScriptElement) {
    return HTMLScriptElement.supports("module");
  }
  return "noModule" in document.createElement("script");
}
```

Classic scripts are assumed to be supported on all browsers.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement)

## See also

- HTML [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element
- HTML [noscript](../web-html/Web-HTML-Reference-Elements-noscript--18c4c531f6.md) element
- [document.currentScript](https://developer.mozilla.org/en-US/docs/Web/API/document/currentScript)
- [Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md) (code snippets similar to scripts but executed in [another global context](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md))
