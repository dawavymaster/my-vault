---
title: 'MDN — EyeDropper: open() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper/open
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 512014c9838da6fdbd4739d0987939acbb66086a56b10e65ff3a31cd427c0991
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
upstream_status:
- experimental
---

# MDN — EyeDropper: open() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper/open) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eyedropper/open/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eyedropper/open/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.EyeDropper.open`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper/open)

The **`EyeDropper.open()`** method starts the eyedropper mode, returning a promise which is fulfilled once the user has selected a color and exited the eyedropper mode.

## Syntax

```js-nolint
open()
open(options)
```

### Parameters

- `options` *[optional]*
  - : An options object to pass an [AbortSignal](Web-API-AbortSignal--c81bb27051.md) signal:
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md). The eyedropper mode will be aborted when the `AbortSignal`'s [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) method is called.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that eventually resolves when the user selects a pixel color from the screen.

The promise resolves to an object with the following property:

- `sRGBHex`
  - : A string representing the selected color, in hexadecimal sRGB format (`#aabbcc`).

### Exceptions

Exceptions are not thrown but returned when the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected.

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `open()` is not called via a [transient user activation](../glossary/Glossary-Transient_activation--246fe34a03.md).
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if another eye dropper has already opened.
- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the user aborts the selection by pressing the <kbd>Esc</kbd> key or if the selection is aborted by an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) being passed as an argument to `open()`.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the selection fails for other reasons.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper/open)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper/open)

## See also

- The [EyeDropper](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper) interface it belongs to.
