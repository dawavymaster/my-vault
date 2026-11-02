---
title: 'MDN — Window: moveBy() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/moveBy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 704c3fae1a5743b90e8febd5983ab29929a92ca8957c21c7c8de072acfa5e21d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — Window: moveBy() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](Web-API-Window--0813be973f.md) · [Window: moveTo() method](Web-API-Window-moveTo--66ecb34814.md) · [Window: open() method](Web-API-Window-open--d2ca9b46c1.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/moveBy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/moveby/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/moveby/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.moveBy`

## Reference text

The **`moveBy()`** method of the [Window](Web-API-Window--0813be973f.md)
interface moves the current window by a specified amount.

> [!NOTE]
> This function moves the window relative to its current
> location. In contrast, [window.moveTo()](Web-API-Window-moveTo--66ecb34814.md) moves the window to an absolute
> location.

## Syntax

```js-nolint
moveBy(deltaX, deltaY)
```

### Parameters

- `deltaX`
  - : The number of pixels to move the window horizontally.
    Positive values are to the right, while negative values are to the left.
- `deltaY`
  - : The number of pixels to move the window vertically. Positive
    values are down, while negative values are up.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

This example moves the window 10 pixels to the right and 10 pixels up.

```js
function budge() {
  moveBy(10, -10);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/moveBy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/moveBy)

As of Firefox 7, websites can no longer move a browser window [in the following cases](https://bugzil.la/565541#c24):

1. You can't move a window or tab that wasn't created by [Window.open()](Web-API-Window-open--d2ca9b46c1.md).
2. You can't move a window or tab when it's in a window with more than one tab.

> [!NOTE]
> This function might not move the window synchronously.
> In some environments (like Wayland, or mobile) it might not move the window
> at all. Currently there's no way to listen to a move event, see
> [CSS Working Group issue #7693](https://github.com/w3c/csswg-drafts/issues/7693).

## See also

- [Window.moveTo()](Web-API-Window-moveTo--66ecb34814.md)
