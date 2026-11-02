---
title: 'MDN — HTMLInputElement: popoverTargetAction property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/popoverTargetAction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a5a7d8c38836c302ca83cf7cb51a5ca414ff84b90a0c669f66bfdd93b19c1ca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 533
---

# MDN — HTMLInputElement: popoverTargetAction property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [Popover API](Web-API-Popover_API--416c138a35.md) · [Using the Popover API](Web-API-Popover_API-Using--289f850fee.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<input type="button">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-button--2ecae0da2a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/popoverTargetAction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/popovertargetaction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/popovertargetaction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.popoverTargetAction`

## Reference text

The **`popoverTargetAction`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface gets and sets the action to be performed (`"hide"`, `"show"`, or `"toggle"`) on a popover element being controlled by an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element of `type="button"`.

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

First we define an [`<input>`](../web-html/Web-HTML-Reference-Elements-input-button--2ecae0da2a.md) of `type="button"` that we will use to show and hide the popover, and a `<div>` that will be the popover.
In this case we don't set the [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute on the button or the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute on the `<div>`, as we will be doing so programmatically.

```html
<input id="toggleBtn" type="button" value="Toggle popover" />
<div id="mypopover">This is popover content!</div>
```

The JavaScript code first gets a handle to the `<div>` and `<input>` elements.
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
We then set the `popoverTargetAction` of the button to `"toggle"`.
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/popoverTargetAction)

### Show/hide popover action with a manual popover

This example shows how to use the `"show"` and `"hide"` values of the `popoverTargetAction` attribute.

The code is near identical to the previous example, except that there are two `<button>` elements, and the popover is set to [`"manual"`](Web-API-Popover_API-Using--289f850fee.md).
A `manual` popover must be closed explicitly, and not "light dismissed" by selecting outside the popover area.

```html
<input id="showBtn" type="button" value="Show popover" />
<input id="hideBtn" type="button" value="Hide popover" />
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/popoverTargetAction)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/popoverTargetAction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/popoverTargetAction)

## See also

- [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) HTML global attribute
- [Popover API](Web-API-Popover_API--416c138a35.md)
