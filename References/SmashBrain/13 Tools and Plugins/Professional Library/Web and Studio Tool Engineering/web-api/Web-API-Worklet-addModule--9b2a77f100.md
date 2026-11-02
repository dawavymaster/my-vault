---
title: 'MDN — Worklet: addModule() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Worklet/addModule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ce8b21ab05878e12949469fa4dbead4e8aee20cfab78a7d1982c06a293fcf32e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — Worklet: addModule() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Request: credentials property](Web-API-Request-credentials--6a56f4f003.md) · [Worklet](Web-API-Worklet--769d95ef3b.md) · [`paint()` CSS function](../web-css/Web-CSS-Reference-Values-image-paint--806f96f3d8.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Worklet/addModule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/worklet/addmodule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/worklet/addmodule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Worklet.addModule`

## Reference text

*[secure context required]*

The **`addModule()`** method of the
[Worklet](Web-API-Worklet--769d95ef3b.md) interface loads the module in the given JavaScript file and
adds it to the current `Worklet`.

## Syntax

```js-nolint
addModule(moduleURL)
addModule(moduleURL, options)
```

### Parameters

- `moduleURL`
  - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) containing the URL of a JavaScript file with the module to
    add.
- `options` *[optional]*
  - : An object with any of the following options:
    - `credentials`
      - : A [Request.credentials](Web-API-Request-credentials--6a56f4f003.md) value that
        indicates whether to send credentials (e.g., cookies and HTTP authentication)
        when loading the module. Can be one of `"omit"`,
        `"same-origin"`, or `"include"`. Defaults to
        `"same-origin"`. See also [Request.credentials](Web-API-Request-credentials--6a56f4f003.md).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves once the module from the given URL has been
added. The promise doesn't return any value.

### Exceptions

If `addModule()` fails, it rejects the promise, delivering one of the
following errors to the rejection handler.

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The specified script is invalid or could not be loaded.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The specified `moduleURL` is invalid.

## Examples

### AudioWorklet example

```js
const audioCtx = new AudioContext();
const audioWorklet = audioCtx.audioWorklet;
audioWorklet.addModule("modules/bypassFilter.js", {
  credentials: "omit",
});
```

### PaintWorklet example

```js
CSS.paintWorklet.addModule(
  "https://mdn.github.io/houdini-examples/cssPaint/intro/worklets/hilite.js",
);
```

Once the script has been added to the [paint worklet](https://developer.mozilla.org/en-US/docs/Web/API/CSS/paintWorklet_static), the CSS [paint()](../web-css/Web-CSS-Reference-Values-image-paint--806f96f3d8.md) function
can be used to include the image created by the worklet:

```css
@supports (background-image: paint(id)) {
  h1 {
    background-image: paint(hollow-highlights, filled, 3px);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Worklet/addModule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Worklet/addModule)
