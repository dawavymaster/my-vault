---
title: 'MDN — Window: moveTo() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/moveTo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eded734ef5e803ac9ffe7c0ea63c58f579a4bb4910cf991e55ed18f26cd8a26e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — Window: moveTo() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](Web-API-Window--0813be973f.md) · [Window: moveBy() method](Web-API-Window-moveBy--8a8fab66b5.md) · [Window: open() method](Web-API-Window-open--d2ca9b46c1.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/moveTo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/moveto/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/moveto/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.moveTo`

## Reference text

The **`moveTo()`** method of the [Window](Web-API-Window--0813be973f.md)
interface moves the current window to the specified coordinates.

> [!NOTE]
> This function moves the window to an absolute location. In
> contrast, [window.moveBy()](Web-API-Window-moveBy--8a8fab66b5.md) moves the window relative to its current
> location.

## Syntax

```js-nolint
moveTo(x, y)
```

### Parameters

- `x`
  - : The horizontal coordinate to be moved to.
- `y`
  - : The vertical coordinate to be moved to.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

This example moves the window to the top-left corner of the screen.

```js
function origin() {
  window.moveTo(0, 0);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/moveTo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/moveTo)

As of Firefox 7, websites can no longer move a browser window [in the following cases](https://bugzil.la/565541#c24):

1. You can't move a window or tab that wasn't created by [Window.open()](Web-API-Window-open--d2ca9b46c1.md).
2. You can't move a window or tab when it's in a window with more than one tab.

> [!NOTE]
> This function might not move the window synchronously.
> In some environments (like Wayland, or mobile) it might not move the window
> at all. Currently there's no way to listen to a move event, see
> [CSS Working Group issue #7693](https://github.com/w3c/csswg-drafts/issues/7693).

## See also

- [Window.moveBy()](Web-API-Window-moveBy--8a8fab66b5.md)
