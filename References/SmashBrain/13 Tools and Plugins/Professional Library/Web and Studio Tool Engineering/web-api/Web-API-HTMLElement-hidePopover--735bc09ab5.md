---
title: 'MDN — HTMLElement: hidePopover() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/hidePopover
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 716612b766d688e0e327c4e08d783747160c2dc25861289b9b2a71e58b4cf30d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — HTMLElement: hidePopover() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: beforetoggle event](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) · [HTMLElement: toggle event](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) · [Popover API](Web-API-Popover_API--416c138a35.md) · [`popover` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/hidePopover) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/hidepopover/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/hidepopover/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLElement.hidePopover`

## Reference text

The **`hidePopover()`** method of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface hides a [popover](Web-API-Popover_API--416c138a35.md) element (i.e., one that has a valid [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute) by removing it from the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer) and styling it with `display: none`.

When `hidePopover()` is called on a showing element with the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute, a [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) event will be fired, followed by the popover being hidden, and then the [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event firing.

## Syntax

```js-nolint
hidePopover()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this method is called while another popover is already in the process of being shown or hidden (e.g., within a `beforetoggle` event listener).

## Examples

### Hiding a popover

The following example provides functionality to hide a popover by pressing a particular key on the keyboard.

#### HTML

```html
<button popovertarget="mypopover">Toggle popover's display</button>
<div id="mypopover" popover="manual">
  You can press <kbd>h</kbd> on your keyboard to close the popover.
</div>
```

#### JavaScript

```js
const popover = document.getElementById("mypopover");

document.addEventListener("keydown", (event) => {
  if (event.key === "h") {
    popover.hidePopover();
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/hidePopover)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/hidePopover)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/hidePopover)

## See also

- [Popover API](Web-API-Popover_API--416c138a35.md)
