---
title: MDN — Top layer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Top_layer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2c9be813ce878d9f2cb1116567ed0263e97101ca518f3f2ca9125736bc3a3c0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
---

# MDN — Top layer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [Element: requestFullscreen() method](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md) · [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) · [HTMLDialogElement](../web-api/Web-API-HTMLDialogElement--b27fec6919.md) · [HTMLDialogElement: showModal() method](../web-api/Web-API-HTMLDialogElement-showModal--120b4d756c.md) · [HTMLElement: showPopover() method](../web-api/Web-API-HTMLElement-showPopover--9377b18059.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Top_layer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/top_layer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/top_layer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **top layer** is a specific layer that spans the entire width and height of the viewport and sits on top of all other layers displayed in a web document. It is created by the browser to contain elements that should appear on top of all other content on the page.

Elements placed in the top layer generate a new [stacking context](../web-css/Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md), as do their corresponding [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md) pseudo-elements.

Elements that will appear in the top layer include:

- Fullscreen elements, i.e., elements that have been caused to display in fullscreen mode by a successful [Element.requestFullscreen()](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md) call.
- [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) elements displayed as a modal via a successful [HTMLDialogElement.showModal()](../web-api/Web-API-HTMLDialogElement-showModal--120b4d756c.md) call.
- Popover elements shown via a successful [HTMLElement.showPopover()](../web-api/Web-API-HTMLElement-showPopover--9377b18059.md) call.
- The drop-down picker of a [customizable `<select>` element](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md), once opened.

Some browsers, such as Chrome, show elements placed in the top layer inside a special DOM tree entry. For example:

[Source image: An element in the top layer, as shown in the chrome devtools](https://developer.mozilla.org/en-US/docs/Glossary/Top_layer/top_layer_devtools.png)

Note that the top layer is an internal browser concept and cannot be directly manipulated from code. You can target elements placed in the top layer using CSS and JavaScript, but you cannot target the top layer itself.

## See also

- [The stacking context](../web-css/Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)
- [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md)
- [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element, [HTMLDialogElement](../web-api/Web-API-HTMLDialogElement--b27fec6919.md) interface
- [Popover API](../web-api/Web-API-Popover_API--416c138a35.md)
- [:fullscreen](../web-css/Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md) pseudo-class
- [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)
