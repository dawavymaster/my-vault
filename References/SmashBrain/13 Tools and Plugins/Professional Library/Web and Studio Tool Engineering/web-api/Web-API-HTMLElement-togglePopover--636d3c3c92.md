---
title: 'MDN — HTMLElement: togglePopover() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/togglePopover
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e4427c72f5470bf20928f0ee40a43444c744d8dc222cc89a44a02bb886786e2e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 592
---

# MDN — HTMLElement: togglePopover() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: beforetoggle event](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) · [HTMLElement: hidePopover() method](Web-API-HTMLElement-hidePopover--735bc09ab5.md) · [HTMLElement: showPopover() method](Web-API-HTMLElement-showPopover--9377b18059.md) · [HTMLElement: toggle event](Web-API-HTMLElement-toggle_event--dcf21abbcc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/togglePopover) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/togglepopover/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/togglepopover/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLElement.togglePopover`

## Reference text

The **`togglePopover()`** method of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface toggles a [popover](Web-API-Popover_API--416c138a35.md) element (i.e., one that has a valid [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute) between the hidden and showing states.

When `togglePopover()` is called on an element with the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute:

1. A [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) event is fired.
2. The popover toggles between hidden and showing:
   1. If it was initially showing, it toggles to hidden.
   2. If it was initially hidden, it toggles to showing.
3. A [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event is fired.

## Syntax

```js-nolint
togglePopover()
togglePopover(force)
togglePopover(options)
```

### Parameters

A boolean (`force`) or an options object:

- `force` *[optional]*
  - : A boolean, which causes `togglePopover()` to behave like [showPopover()](Web-API-HTMLElement-showPopover--9377b18059.md) or [hidePopover()](Web-API-HTMLElement-hidePopover--735bc09ab5.md).
    - If set to `true`, the popover is shown if it was initially hidden. If it was initially shown, nothing happens.
    - If set to `false`, the popover is hidden if it was initially shown. If it was initially hidden, nothing happens.
- `options` *[optional]*
  - : An object that can contain the following properties:
    - `force` *[optional]*
      - : A boolean; see the `force` description above.
    - `source` *[optional]*
      - : An [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) reference; programmatically defines the invoker of the popover associated with the toggle action, that is, its control element. Establishing a relationship between a popover and its invoker using the `source` option has two useful effects:
        - The browser places the popover in a logical position in the keyboard focus navigation order when shown. This makes the popover more accessible to keyboard users (see also [Popover accessibility features](Web-API-Popover_API-Using--289f850fee.md)).
        - The browser creates an implicit anchor reference between the two, making it very convenient to position popovers relative to their controls using [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md). See [Popover anchor positioning](Web-API-Popover_API-Using--289f850fee.md) for more details.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this method is called while another popover is already in the process of being shown or hidden (e.g., within a `beforetoggle` event listener).

### Return value

`true` if the popup is open after the call, and `false` otherwise.

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)) may be returned in older browser versions (see [browser compatibility](#browser_compatibility)).

## Examples

See the [Popover API examples landing page](https://mdn.github.io/dom-examples/popover-api/) to access the full collection of MDN popover examples.

### Simple auto-popup

This is a slightly modified version of the [Toggle Help UI Popover Example](https://mdn.github.io/dom-examples/popover-api/toggle-help-ui/).
The example toggles a popover on and off by pressing a particular key on the keyboard (when the example window has focus).

The HTML for the example is shown below.
This first element defines instructions on how to invoke the popup, which we need because popups are hidden by default.

```html
<p id="instructions">
  Press "h" to toggle a help screen (select example window first).
</p>
```

We then define a `<div>` element which is the popup.
The actual content doesn't matter, but note that we need the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute to make the `<div>` into a popover so that it is hidden by default (or we could set this element in the JavaScript).

```html
<div id="mypopover" popover>
  <h2>Help!</h2>

  <p>You can use the following commands to control the app</p>

  <ul>
    <li>Press <ins>C</ins> to order cheese</li>
    <li>Press <ins>T</ins> to order tofu</li>
    <li>Press <ins>B</ins> to order bacon</li>
  </ul>
</div>
```

The JavaScript for the example is shown below.
First we check whether popovers are supported, and if they aren't we hide the popover `div` so that it isn't displayed inline.

```js
const instructions = document.getElementById("instructions");
const popover = document.getElementById("mypopover");

if (!Object.hasOwn(HTMLElement.prototype, "popover")) {
  popover.innerText = "";
  instructions.innerText = "Popovers not supported";
}
```

If popovers are supported we add a listener for the `h` key to be pressed, and use that to trigger opening the popup.
We also log whether the popup was open or closed after the call, but only if a `true` or `false` was returned.

```js
if (Object.hasOwn(HTMLElement.prototype, "popover")) {
  document.addEventListener("keydown", (event) => {
    if (event.key === "h") {
      const popupOpened = popover.togglePopover();

      // Check if popover is opened or closed on supporting browsers
      if (popupOpened !== undefined) {
        instructions.innerText +=
          popupOpened === true ? `\nOpened` : `\nClosed`;
      }
    }
  });
}
```

You can test this out using the live example below.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/togglePopover)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/togglePopover)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/togglePopover)

## See also

- [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) HTML global attribute
- [Popover API](Web-API-Popover_API--416c138a35.md)
