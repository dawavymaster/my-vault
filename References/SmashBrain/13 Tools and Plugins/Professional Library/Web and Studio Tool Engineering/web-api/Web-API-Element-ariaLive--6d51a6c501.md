---
title: 'MDN — Element: ariaLive property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLive
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b651f3e1943e0494200e8413ef15905913ea82a180beaa61066fc01864f500d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — Element: ariaLive property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [ARIA live regions](../web-accessibility/Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) · [ARIA: aria-live attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLive) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/arialive/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/arialive/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaLive`

## Reference text

The **`ariaLive`** property of the [Element](Web-API-Element--269bf6482f.md) interface reflects the value of the [`aria-live`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) attribute, which indicates that an element will be updated, and describes the types of updates the user agents, assistive technologies, and user can expect from the [live region](../web-accessibility/Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md).

## Value

A string with one of the following values:

- `"assertive"`
  - : Indicates that updates to the region have the highest priority and should be presented to the user immediately.
- `"off"`
  - : Indicates that updates to the region should not be presented to the user unless the user is currently focused on that region.
- `"polite"`
  - : Indicates that updates to the region should be presented at the next graceful opportunity, such as at the end of speaking the current sentence or when the user pauses typing.

## Examples

In this example the [`aria-live`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) attribute on the element with an ID of `planetInfo` is set to `"polite"`. We then update the value to `"assertive"`.

```html
<div role="region" id="planetInfo" aria-live="polite">
  <h2 id="planetTitle">No planet selected</h2>
  <p id="planetDescription">Select a planet to view its description</p>
</div>
```

```js
let el = document.getElementById("planetInfo");
console.log(el.ariaLive); // "polite"
el.ariaLive = "assertive";
console.log(el.ariaLive); // "assertive"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLive)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLive)
