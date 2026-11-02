---
title: 'MDN — HTMLButtonElement: popoverTargetElement property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 09c00f1f5395a3a1cc92f69a38a93cb9c9f4ee6316b970a141a282aacbb1108f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 478
---

# MDN — HTMLButtonElement: popoverTargetElement property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) · [Popover API](Web-API-Popover_API--416c138a35.md) · [Using the Popover API](Web-API-Popover_API-Using--289f850fee.md) · [ARIA: aria-details attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) · [ARIA: aria-expanded attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) · [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/popovertargetelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/popovertargetelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLButtonElement.popoverTargetElement`

## Reference text

The **`popoverTargetElement`** property of the [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) interface gets and sets the popover element to control via a button.

It is the JavaScript equivalent of the [`popovertarget`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute.

Establishing a relationship between a popover and its invoker button using the `popoverTargetElement` property has two additional useful effects:

- The browser creates an implicit [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) and [`aria-expanded`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) relationship between popover and invoker, and places the popover in a logical position in the keyboard focus navigation order when shown. This makes the popover more accessible to keyboard and assistive technology (AT) users (see also [Popover accessibility features](Web-API-Popover_API-Using--289f850fee.md)).
- The browser creates an implicit anchor reference between the two, making it very convenient to position popovers relative to their controls using [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md). See [Popover anchor positioning](Web-API-Popover_API-Using--289f850fee.md) for more details.

## Value

A reference to a popover element in the DOM.

## Examples

### Toggle popover action with an auto popover

This example shows the basic use of the popover API, setting a `<div>` element as a popover, and then setting it as the `popoverTargetElement` of a `<button>`.
The `popover` attribute is set to [`"manual"`](Web-API-Popover_API-Using--289f850fee.md), so the popover must be closed using a button, and not "light dismissed" by selecting outside the popover area.

First we define an HTML `<button>` element that we will use to show and hide the popover, and a `<div>` that will be the popover.
In this case we don't set the [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute on the `<button>` or the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute on the `<div>`, as we will be doing so programmatically.

```html
<button id="toggleBtn">Toggle popover</button>
<div id="mypopover">This is popover content!</div>
```

The JavaScript code first gets a handle to the `<div>` and `<button>` elements.
It then defines a function to check for popover support.

```js
const popover = document.getElementById("mypopover");
const toggleBtn = document.getElementById("toggleBtn");

// Check for popover API support.
function supportsPopover() {
  return Object.hasOwn(HTMLElement.prototype, "popover");
}
```

If the popover API is supported the code sets the `<div>` element's `popover` attribute to `"auto"` and makes it the popover target of the toggle button.
We then set the `popoverTargetAction` of the `<button>` to `"toggle"`.
If the popover API is not supported we change the text content of the `<div>` element to state this, and hide the toggle button.

```js
if (supportsPopover()) {
  // Set the <div> element to be an auto popover
  popover.popover = "auto";

  // Set the button popover target to be the popover
  toggleBtn.popoverTargetElement = popover;

  // Set that the button toggles popover visibility
  toggleBtn.popoverTargetAction = "toggle";
} else {
  popover.textContent = "Popover API not supported.";
  toggleBtn.hidden = true;
}
```

> [!NOTE]
> A popover element is hidden by default, but if the API is not supported your element will display "as usual".

You can try out the example below.
Show and hide the popover by toggling the button.
The "auto" popover can also be dismissed by selecting outside the bounds of the popover text.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetElement)

## See also

- [Popover API](Web-API-Popover_API--416c138a35.md)
