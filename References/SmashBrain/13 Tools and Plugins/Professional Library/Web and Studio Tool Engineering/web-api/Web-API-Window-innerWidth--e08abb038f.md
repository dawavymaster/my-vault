---
title: 'MDN — Window: innerWidth property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/innerWidth
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e12f9bd1ba7d87992c428c3af3c142c63405d24233832fcabbb8b8088f2a83bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — Window: innerWidth property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](Web-API-Window--0813be973f.md) · [Window: innerHeight property](Web-API-Window-innerHeight--648865ad8b.md) · [Window: resizeBy() method](Web-API-Window-resizeBy--8a9c08d0e7.md) · [`<html>` HTML document root element](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerWidth) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/innerwidth/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/innerwidth/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Window.innerWidth`

## Reference text

The read-only [Window](Web-API-Window--0813be973f.md) property **`innerWidth`** returns the interior width of the window in pixels (that is, the width of the window's [layout viewport](https://developer.mozilla.org/en-US/docs/Glossary/layout%20viewport)). That includes the width of the vertical scroll bar, if one is present.

Similarly, the interior height of the window (that is, the height of the layout viewport) can be obtained using the [innerHeight](Web-API-Window-innerHeight--648865ad8b.md) property. That measurement also accounts for the height of the horizontal scroll bar, if it is visible.

## Value

An integer value indicating the width of the window's layout viewport in pixels. This
property is read-only, and has no default value.

To change the window's width, use one of the [Window](Web-API-Window--0813be973f.md) methods for resizing
windows, such as [resizeBy()](Web-API-Window-resizeBy--8a9c08d0e7.md) or
[resizeTo()](https://developer.mozilla.org/en-US/docs/Web/API/Window/resizeTo).

## Usage notes

If you need to obtain the width of the window minus the scrollbar and borders, use the
root [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element's [clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth)
property instead.

The `innerWidth` property is available on any window or object that behaves
like a window, such as a frame or tab.

## Examples

```js
// This will log the width of the viewport
console.log(window.innerWidth);

// This will log the width of the frame viewport within a frameset
console.log(self.innerWidth);

// This will log the width of the viewport of the closest frameset
console.log(parent.innerWidth);

// This will log the width of the viewport of the outermost frameset
console.log(top.innerWidth);
```

## Demo

### HTML

```html
<p>Resize the browser window to fire the <code>resize</code> event.</p>
<p>Window height: <span id="height"></span></p>
<p>Window width: <span id="width"></span></p>
```

### JavaScript

```js
const heightOutput = document.querySelector("#height");
const widthOutput = document.querySelector("#width");

function updateSize() {
  heightOutput.textContent = window.innerHeight;
  widthOutput.textContent = window.innerWidth;
}

updateSize();
window.addEventListener("resize", updateSize);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerWidth)

You can also [MDN LiveSampleLink — Demo](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerWidth).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerWidth)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerWidth)

## See also

- [window.outerWidth](https://developer.mozilla.org/en-US/docs/Web/API/window/outerWidth)
- [window.innerHeight](Web-API-Window-innerHeight--648865ad8b.md)
- [window.outerHeight](https://developer.mozilla.org/en-US/docs/Web/API/window/outerHeight)
