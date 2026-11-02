---
title: 'MDN — HTMLElement: popover property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/popover
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 65ed2baa296efd1c15eccae34e3a1cd0c7849322c6d4996a28cca5b456f4bc54
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 333
---

# MDN — HTMLElement: popover property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: blur event](Web-API-Element-blur_event--6ff9d8d26b.md) · [Element: mouseout event](Web-API-Element-mouseout_event--32527dfa98.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [Popover API](Web-API-Popover_API--416c138a35.md) · [Using the Popover API](Web-API-Popover_API-Using--289f850fee.md) · [`popover` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/popover) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/popover/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/popover/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.popover`

## Reference text

The **`popover`** property of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface gets and sets an element's popover state via JavaScript (`"auto"`, `"hint"`, or `"manual"`), and can be used for feature detection.

It reflects the value of the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) global HTML attribute.

## Value

An enumerated value; possible values are:

- `"auto"`
  - : [`auto`](Web-API-Popover_API-Using--289f850fee.md) popovers can be "light dismissed" — this means that you can hide the popover by clicking outside it or pressing the <kbd>Esc</kbd> key.

    Usually, only one `auto` popover can be shown at a time — showing a second popover when one is already shown will hide the first one. The exception to this rule is when you have nested auto popovers. See [Nested popovers](Web-API-Popover_API-Using--289f850fee.md) for more details.

- `"hint"`
  - : [`hint`](Web-API-Popover_API-Using--289f850fee.md) popovers do not close `auto` popovers when they are displayed, but will close other hint popovers.
    They can be light dismissed and will respond to close requests.

    Usually they are shown and hidden in response to non-click JavaScript events such as [`mouseover`](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)/[`mouseout`](Web-API-Element-mouseout_event--32527dfa98.md) and [`focus`](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event)/[`blur`](Web-API-Element-blur_event--6ff9d8d26b.md).
    Clicking a button to open a `hint` popover would cause an open `auto` popover to light-dismiss.

- `"manual"`
  - : [`manual`](Web-API-Popover_API-Using--289f850fee.md) popovers cannot be "light dismissed" and are not automatically closed. Popovers must explicitly be displayed and closed using declarative show/hide/toggle buttons or JavaScript. Multiple independent `manual` popovers can be shown simultaneously.

## Examples

### Feature detection

You can use the `popover` attribute to feature detect the [Popover API](Web-API-Popover_API--416c138a35.md):

```js
function supportsPopover() {
  return Object.hasOwn(HTMLElement.prototype, "popover");
}
```

### Setting up a popover programmatically

```js
const popover = document.getElementById("mypopover");
const toggleBtn = document.getElementById("toggleBtn");

const popoverSupported = supportsPopover();

if (popoverSupported) {
  popover.popover = "auto";
  toggleBtn.popoverTargetElement = popover;
  toggleBtn.popoverTargetAction = "toggle";
} else {
  console.log("Popover API not supported.");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/popover)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/popover)

## See also

- [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) HTML global attribute
- [Popover API](Web-API-Popover_API--416c138a35.md)
