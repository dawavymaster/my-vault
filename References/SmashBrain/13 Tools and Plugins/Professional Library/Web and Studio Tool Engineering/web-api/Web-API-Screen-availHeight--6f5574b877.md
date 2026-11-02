---
title: 'MDN — Screen: availHeight property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Screen/availHeight
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8735645daa5b8fbe463e6b71247274318704af0520e18fc379447d23abbafaf9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 393
---

# MDN — Screen: availHeight property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Screen](Web-API-Screen--917ff84eff.md) · [Window](Web-API-Window--0813be973f.md) · [Window: innerHeight property](Web-API-Window-innerHeight--648865ad8b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Screen/availHeight) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screen/availheight/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screen/availheight/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Screen.availHeight`

## Reference text

The read-only [Screen](Web-API-Screen--917ff84eff.md) interface's
**`availHeight`** property returns the height, in CSS pixels, of
the space available for Web content on the screen. Since [Screen](Web-API-Screen--917ff84eff.md) is
exposed on the [Window](Web-API-Window--0813be973f.md) interface's [window.screen](https://developer.mozilla.org/en-US/docs/Web/API/Window/screen)
property, you access `availHeight` using `window.screen.availHeight`.

You can similarly use [Screen.availWidth](https://developer.mozilla.org/en-US/docs/Web/API/Screen/availWidth) to get the number of pixels
which are horizontally available to the browser for its use.

## Value

A numeric value indicating the number of CSS pixels tall the screen's available space
is. This can be no larger than the value of [window.screen.height](https://developer.mozilla.org/en-US/docs/Web/API/Screen/height),
and will be less if the device or user agent reserves any
vertical space for itself.

For instance, on a Mac whose Dock is located at the bottom of screen (which is the default), the value of `availHeight` is approximately the value of `height` (the total height of the screen in CSS pixels) minus the heights of the Dock and menu bar, as seen in the diagram below. They only take up `availHeight` if they are always shown: if the page is fullscreened, or if the dock is configured to automatically hide and show, then they won't be counted in `availHeight`.

[Source image: Diagram showing how Screen.availHeight relates to Screen.height and the screen's contents](https://developer.mozilla.org/en-US/docs/Web/API/Screen/availHeight/availheight-diagram.svg)

## Examples

If your web application needs to open a new window, such as a tool palette which can
contain multiple panels, and wants to position it so that it occupies the entire
vertical space available, you can do so using code similar to what's seen here.

In the main window, when it's time to open the panels, code like the following is used.

```js
const paletteWindow = window.open(
  "panels.html",
  "Panels",
  "left=0, top=0, width=200",
);
```

The Panels window's HTML, in `panels.html`, has JavaScript code of its own,
which is executed as soon as the window is created. It doesn't even need to wait for any
particular event (or any event at all). That code handles resizing the window based on
the available space:

```js
window.outerHeight = window.screen.availHeight;
```

The result is something similar to the below. Note the Panels window filling all
available vertical space at the left of the screen.

[Source image: Screenshot of the example for Screen.availHeight](https://developer.mozilla.org/en-US/docs/Web/API/Screen/availHeight/screen-availheight.png)

On a Windows system, this would function similarly, by opening the window and sizing it
vertically so it uses all available vertical space, leaving room for the taskbar and any
other interface elements that reserve space.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Screen/availHeight)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Screen/availHeight)

## See also

- [Window](Web-API-Window--0813be973f.md)
- [Screen](Web-API-Screen--917ff84eff.md)
- [Screen.availWidth](https://developer.mozilla.org/en-US/docs/Web/API/Screen/availWidth)
- [Window.innerHeight](Web-API-Window-innerHeight--648865ad8b.md)
