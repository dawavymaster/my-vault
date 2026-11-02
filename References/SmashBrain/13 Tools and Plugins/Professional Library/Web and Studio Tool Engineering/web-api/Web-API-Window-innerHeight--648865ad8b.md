---
title: 'MDN — Window: innerHeight property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/innerHeight
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9d083de19966cec5e9c07df89a8a11f1b2957c543f79580fcf131f7afa29474a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — Window: innerHeight property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](Web-API-Window--0813be973f.md) · [Window: innerWidth property](Web-API-Window-innerWidth--e08abb038f.md) · [Window: resizeBy() method](Web-API-Window-resizeBy--8a9c08d0e7.md) · [`<html>` HTML document root element](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerHeight) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/innerheight/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/innerheight/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Window.innerHeight`

## Reference text

The read-only **`innerHeight`** property of the
[Window](Web-API-Window--0813be973f.md) interface returns the interior height of the window in pixels,
including the height of the horizontal scroll bar, if present.

The value of `innerHeight` is taken from the height of the window's
[layout viewport](https://developer.mozilla.org/en-US/docs/Glossary/layout%20viewport). The width can be obtained using the
[innerWidth](Web-API-Window-innerWidth--e08abb038f.md) property.

## Value

An integer value indicating the window's layout viewport height in pixels. The property
is read only and has no default value.

To change the height of the window, call one of its resize methods, such as
[resizeTo()](https://developer.mozilla.org/en-US/docs/Web/API/Window/resizeTo) or [resizeBy()](Web-API-Window-resizeBy--8a9c08d0e7.md).

## Usage notes

To obtain the height of the window minus its horizontal scroll bar and any borders, use
the root [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element's [clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientHeight) property instead.

Both `innerHeight` and `innerWidth` are available on any window
or any object that behaves like a window, such as a tab or frame.

## Examples

### Assuming a frameset

```js
console.log(window.innerHeight); // or

console.log(self.innerHeight);
// will log the height of the frame viewport within the frameset

console.log(parent.innerHeight);
// will log the height of the viewport of the closest frameset

console.log(top.innerHeight);
// will log the height of the viewport of the outermost frameset
```

To change the size of a window, see [window.resizeBy()](Web-API-Window-resizeBy--8a9c08d0e7.md) and
[window.resizeTo()](https://developer.mozilla.org/en-US/docs/Web/API/window/resizeTo).

To get the outer height of a window, i.e., the height of the whole browser window, see
[window.outerHeight](https://developer.mozilla.org/en-US/docs/Web/API/window/outerHeight).

### Graphical example

The following figure shows the difference between `outerHeight` and
`innerHeight`.

[Source image: innerHeight vs. outerHeight illustration](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerHeight/firefoxinnervsouterheight2.png)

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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerHeight)

You can also [MDN LiveSampleLink — Demo](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerHeight).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerHeight)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/innerHeight)

## See also

- [window.innerWidth](Web-API-Window-innerWidth--e08abb038f.md)
- [window.outerHeight](https://developer.mozilla.org/en-US/docs/Web/API/window/outerHeight)
- [window.outerWidth](https://developer.mozilla.org/en-US/docs/Web/API/window/outerWidth)
