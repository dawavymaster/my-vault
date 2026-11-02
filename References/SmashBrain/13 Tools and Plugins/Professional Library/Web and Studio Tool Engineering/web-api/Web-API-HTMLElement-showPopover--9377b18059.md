---
title: 'MDN — HTMLElement: showPopover() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/showPopover
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c703092875bd2e45be0ccf6904be54ce6e70aaded23c1bdff217ae0ce18e8c04
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — HTMLElement: showPopover() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: beforetoggle event](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) · [HTMLElement: toggle event](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) · [Popover API](Web-API-Popover_API--416c138a35.md) · [Using the Popover API](Web-API-Popover_API-Using--289f850fee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/showPopover) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/showpopover/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/showpopover/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLElement.showPopover`

## Reference text

The **`showPopover()`** method of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface shows a [popover](Web-API-Popover_API--416c138a35.md) element (i.e., one that has a valid [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute) by adding it to the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer).

When `showPopover()` is called on an element with the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute that is currently hidden, a [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) event will be fired, followed by the popover showing, and then the [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event firing.

## Syntax

```js-nolint
showPopover()
showPopover(options)
```

### Parameters

- `options` *[optional]*
  - : An object that can contain the following properties:
    - `source` *[optional]*
      - : An [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) reference; programmatically defines the invoker of the popover associated with the show action, that is, its control element. Establishing a relationship between a popover and its invoker using the `source` option has two useful effects:
        - The browser places the popover in a logical position in the keyboard focus navigation order when shown. This makes the popover more accessible to keyboard users (see also [Popover accessibility features](Web-API-Popover_API-Using--289f850fee.md)).
        - The browser creates an implicit anchor reference between the two, making it very convenient to position popovers relative to their controls using [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md). See [Popover anchor positioning](Web-API-Popover_API-Using--289f850fee.md) for more details.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this method is called while another popover is already in the process of being shown or hidden (e.g., within a `beforetoggle` event listener).

## Examples

The following example provides functionality to show a popover by pressing a particular key on the keyboard.

First, some HTML:

```html
<div id="mypopover" popover>
  <h2>Help!</h2>

  <p>You can use the following commands to control the app</p>

  <ul>
    <li>Press <ins>C</ins> to order cheese</li>
    <li>Press <ins>T</ins> to order tofu</li>
    <li>Press <ins>B</ins> to order bacon</li>
  </ul>
  <hr />
  <ul>
    <li>Say "Service" to summon the robot waiter to take your order</li>
    <li>Say "Escape" to engage the ejector seat</li>
  </ul>
</div>
```

And now the JavaScript to wire up the functionality:

```js
const popover = document.getElementById("mypopover");

document.addEventListener("keydown", (event) => {
  if (event.key === "h") {
    popover.showPopover();
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/showPopover)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/showPopover)

## See also

- [Popover API](Web-API-Popover_API--416c138a35.md)
