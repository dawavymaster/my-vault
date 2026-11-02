---
title: 'MDN — ARIA: aria-busy attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-busy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 07a8357380c4817ce3744bab4678afcc0638e26591a04e0e7a5713a91d4a0025
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 608
---

# MDN — ARIA: aria-busy attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) · [ARIA: aria-atomic attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) · [ARIA: aria-live attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) · [ARIA: aria-relevant attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md) · [ARIA: feed role](Web-Accessibility-ARIA-Reference-Roles-feed_role--9c6266a184.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-busy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-busy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-busy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-busy`

## Reference text

The `aria-busy` attribute is a global ARIA state that indicates whether an element is currently being modified.
It helps assistive technologies understand that changes to the content are not yet complete, and that they may want to wait before informing users of the update.
While `aria-busy` is commonly used in [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) to delay announcements until updates are complete, it can also be used outside of live regions—for example, in widgets or feeds—to signal ongoing changes or loading.

When multiple parts of a live region need to be loaded before changes are announced to the user, set `aria-busy="true"` until loading is complete. Then set to `aria-busy="false"`. This prevents assistive technologies from announcing changes before updates are done.

## Description

There is a section of content that updates. The updates are important and you want to let the user know when it has been modified, so you have converted it into an [ARIA live region](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) with the [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) attribute. You may want to update several components of that section at the same time, but you can't be sure that everything will update simultaneously. Even if it is a very important live region with `aria-live="assertive"`, you don't want to interrupt the user multiple times as different parts of the content load. This is where `aria-busy` can help.

The `aria-busy` property is an optional property of live regions that can have the value `true` or `false`. The `aria-busy` attribute with a value of `true` can be added to an element currently being updated or modified, to inform the assistive technology that it should wait until the modifications or changes are complete before exposing the content to the user. Use the [`ariaBusy`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaBusy) property of the object to change the value to `false` when downloading is complete.

```js
ariaLiveElement.ariaBusy = "false";
```

[`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)'s value dictates whether the changes are announced immediately upon changing the value to `false`, or the assistive technology waits until the current task is complete before interrupting the user.

### Within a `feed`

If an element with [`feed`](Web-Accessibility-ARIA-Reference-Roles-feed_role--9c6266a184.md) role has `aria-busy` set to `true`, the rendering changes that occur inside the feed will not be announced with the exception of user-initiated changes.

### Within a `widget`

If changes to a rendered widget would create a state where the widget is missing required owned elements during script execution, set `aria-busy` to `true` on the widget during the update process. For example, if a rendered tree grid updates multiple branches not necessarily rendered simultaneously, an alternative to replacing the whole tree in a single update would be to mark the tree busy while each of the branches is modified.

## Values

- false (default):
  - : There are no expected updates for the element.
- true
  - : The element is being updated.

## Associated interfaces

- [Element.ariaBusy](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaBusy)
  - : The [`ariaBusy`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaBusy) property, part of each element's interface, reflects the value of the `aria-busy` attribute, which indicates whether an element is being modified.

```html
<div
  id="clock"
  role="timer"
  aria-live="polite"
  aria-atomic="true"
  aria-busy="false"></div>
```

```js
const el = document.getElementById("clock");
console.log(el.ariaBusy); // false
el.ariaBusy = "true";
console.log(el.ariaBusy); // true
```

## Associated roles

Used in **ALL** roles

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-busy)

## See also

- [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md)
- [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)
- [`aria-relevant`](Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md)
- [`aria-atomic`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md)
