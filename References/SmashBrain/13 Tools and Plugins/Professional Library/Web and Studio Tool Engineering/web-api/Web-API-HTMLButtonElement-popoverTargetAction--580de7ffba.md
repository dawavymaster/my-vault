---
title: 'MDN — HTMLButtonElement: popoverTargetAction property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetAction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cf8019709dbd64eb904db6b3c14e398e487518e62cbcbf7bdf914b2ca1a918fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 509
---

# MDN — HTMLButtonElement: popoverTargetAction property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) · [Popover API](Web-API-Popover_API--416c138a35.md) · [Using the Popover API](Web-API-Popover_API-Using--289f850fee.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`popover` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetAction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/popovertargetaction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/popovertargetaction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLButtonElement.popoverTargetAction`

## Reference text

The **`popoverTargetAction`** property of the [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) interface gets and sets the action to be performed (`"hide"`, `"show"`, or `"toggle"`) on a popover element being controlled by a button.

It reflects the value of the [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute.

## Value

An enumerated value. Possible values are:

- `"hide"`
  - : The button will hide a shown popover. If you try to hide an already hidden popover, no action will be taken.
- `"show"`
  - : The button will show a hidden popover. If you try to show an already showing popover, no action will be taken.
- `"toggle"`
  - : The button will toggle a popover between showing and hidden. If the popover is hidden, it will be shown; if the popover is showing, it will be hidden. If `popoverTargetAction` is not set, `"toggle"` is the default action that will be performed by the control button.

## Examples

### Toggle popover action with an auto popover

This example shows the basic use of the popover API with a "toggle" value set for the `popoverTargetAction` property.
The `popover` attribute is set to [`"auto"`](Web-API-Popover_API-Using--289f850fee.md), so the popover can be closed ("light-dismissed") by clicking outside the popover area.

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
The `"auto"` popover can also be "light dismissed" by selecting outside the bounds of the popover text.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetAction)

### Show/hide popover action with a manual popover

This example shows how to use the `"show"` and `"hide"` values of the `popoverTargetAction` attribute.

The code is near identical to the previous example, except that there are two `<button>` elements, and the popover is set to [`"manual"`](Web-API-Popover_API-Using--289f850fee.md).
A `manual` popover must be closed explicitly, and not "light dismissed" by selecting outside the popover area.

```html
<button id="showBtn">Show popover</button>
<button id="hideBtn">Hide popover</button>
<div id="mypopover">This is popover content!</div>
```

```js
function supportsPopover() {
  return Object.hasOwn(HTMLElement.prototype, "popover");
}

const popover = document.getElementById("mypopover");
const showBtn = document.getElementById("showBtn");
const hideBtn = document.getElementById("hideBtn");

const popoverSupported = supportsPopover();

if (supportsPopover()) {
  // Set the <div> element be a manual popover
  popover.popover = "manual";

  // Set the button targets to be the popover
  showBtn.popoverTargetElement = popover;
  hideBtn.popoverTargetElement = popover;

  // Set the target actions to be show/hide
  showBtn.popoverTargetAction = "show";
  hideBtn.popoverTargetAction = "hide";
} else {
  popover.textContent = "Popover API not supported.";
  showBtn.hidden = true;
  hideBtn.hidden = true;
}
```

The popover can be displayed by selecting the "Show popover" button, and dismissed using the "Hide popover" button.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetAction)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetAction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/popoverTargetAction)

## See also

- [Popover API](Web-API-Popover_API--416c138a35.md)
