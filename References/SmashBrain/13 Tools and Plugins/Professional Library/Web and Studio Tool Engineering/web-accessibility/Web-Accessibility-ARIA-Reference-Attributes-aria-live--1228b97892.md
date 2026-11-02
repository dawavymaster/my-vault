---
title: 'MDN — ARIA: aria-live attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-live
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 67eb3ebf0941976c5b8898e55f6e44fd56c746d4a023d945211ffa559b48a9d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1019
---

# MDN — ARIA: aria-live attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: ariaNotify() method](../web-api/Web-API-Document-ariaNotify--762028be3a.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaLive property](../web-api/Web-API-Element-ariaLive--6d51a6c501.md) · [Element: ariaNotify() method](../web-api/Web-API-Element-ariaNotify--4c0d40e7ff.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaLive property](../web-api/Web-API-ElementInternals-ariaLive--89c490749d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-live) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-live/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-live/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-live`

## Reference text

The global `aria-live` attribute indicates that an element will be updated, and describes the types of updates the user agents, assistive technologies, and user can expect from the live region.

## Description

When content changes after initial load, assistive technology (AT) users may not "see" the changes. Some changes are important. Others are not. The `aria-live` attribute enables developers to inform the user of updates and choose, based on importance and urgency, whether to immediately, proactively, or passively inform AT users of changes to the content.

If a section of the screen updates, if it's styled in a way to be noticeable, most sighted users will generally notice live updates. Screen readers, on the other hand, only focus on one part of the page at a time; and that part may not be where the update is. The `aria-live` attribute provides a way for developers to announce such changes to AT based on event triggers set by the developer rather than by user initiated actions so they are made aware that the content has changed.

```html
<div id="announce" aria-live="polite"></div>
```

The `aria-live` attribute is set on an **empty** element. When an update to the page occurs, the empty element with that `aria-live` attribute should be updated with a brief announcement informing the user an update has been made.

```html
<div id="announce" aria-live="polite">
  <p>This message is announced.</p>
</div>
```

When the accessibility API recognizes a change to the live region above, it will announce the contents of that live region based on the value of the attribute. The element is **not** given focus.

If you want all the contents of the live region to be read, use the [`aria-atomic`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md). Use [`aria-relevant`](Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md) to define only the sections of an update that need to be reread to the user. Use [`aria-busy`](Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md) to prevent announcements while updates are still being made.

### Choosing the `aria-live` value

As some assistive technology users can't "see" live updates, the `aria-live` attribute is used to define what updated information the user should be:

- Made aware of immediately,
- Informed about if the opportunity avails itself, and
- Proactively informed about but can learn when they choose to focus on the updated area.

`aria-live`'s value describes the types of updates the user agents, assistive technologies, and user can expect from the live region, and is used to express degrees of importance.

When `aria-live`'s attribute is set to `polite`, assistive technologies will notify users of updates but generally do not interrupt the current task, with the updates having a low priority. When set to `assertive`, assistive technologies immediately notify the user, potentially clearing the speech queue of previous updates.

Screen readers buffer content when the page is loaded. Because of this, content added after the initial accessibility tree is built may not be noticed as AT users start consuming content before dynamic widgets are populated—users may not know about the page or view content updating as widgets finish loading. In this situation you can let users know the page has been updated by setting `aria-live="polite"`.

Fully populated pages may have updates too. Examples are content like real-time sports scores, news crawlers, and stock market tickers. Unless these kinds of updates are the main function of the page, you likely do not want to inform the user every time it updates, but do want to inform them the widget does get updated. Here, you would set `aria-live="off"`. In these scenarios there is no reason to inform the user of updates unless they are focused on the live region.

Some live updates are important and time sensitive. For example, if you are selling concert tickets and the user has a limited time to make the purchase, you don't want to wait until a lull in activity to tell them their time is almost up (or already over). When being informed as soon as possible is necessary, set `aria-live="assertive"`. If the updated information is an [`alert`](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md), the `aria-live` attribute is not needed.

In this time-limit scenario, to be accessible, you need to also [provide a way for users to extend the time available or turn the timer off completely](https://www.w3.org/WAI/WCAG21/Understanding/timing-adjustable.html).

### Using `aria-live`

A live region includes the element and all its descendants. When not set on updating content, `aria-live`'s value comes from the nearest ancestor with a valid `aria-live` attribute value set. When set to `off`, or when the attribute is omitted altogether on the updated element and all the ancestor nodes in the DOM tree, the user is not informed. Users will still be able to hear the updates if they navigate to the live region, however.

> [!WARNING]
> Because an interruption may disorient users or cause them to not complete their current task, don't use the `assertive` value unless the interruption is imperative.

## Values

- `assertive`
  - : Indicates that updates to the region have the highest priority and should be presented to the user immediately.
- `off` (default)
  - : Indicates that updates to the region should **not** be presented to the user unless the user is currently focused on that region.
- `polite`
  - : Indicates that updates to the region should be presented at the next graceful opportunity, such as at the end of speaking the current sentence or when the user pauses typing.

## Associated interfaces

- [Element.ariaLive](../web-api/Web-API-Element-ariaLive--6d51a6c501.md)
  - : The [`ariaLive`](../web-api/Web-API-Element-ariaLive--6d51a6c501.md) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-live` attribute.
- [ElementInternals.ariaLive](../web-api/Web-API-ElementInternals-ariaLive--89c490749d.md)
  - : The [`ariaLive`](../web-api/Web-API-ElementInternals-ariaLive--89c490749d.md) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-live` attribute.

## Associated roles

Used in **ALL** roles.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-live)

## See also

- [`aria-atomic`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md)
- [`aria-relevant`](Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md)
- [`aria-busy`](Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md)
- [`alert` role](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md)
- [Document.ariaNotify()](../web-api/Web-API-Document-ariaNotify--762028be3a.md), [Element.ariaNotify()](../web-api/Web-API-Element-ariaNotify--4c0d40e7ff.md)
