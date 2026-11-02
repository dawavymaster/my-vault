---
title: 'MDN — ARIA: log role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/log_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2618a4ce73a451db2a8dd29d4cb617cd405bea413e8df9e04c0536097b1c7da4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 465
---

# MDN — ARIA: log role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) · [ARIA: aria-atomic attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) · [ARIA: aria-live attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) · [ARIA: alert role](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md) · [ARIA: marquee role](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md) · [ARIA: status role](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/log_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/log_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/log_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#log`

## Reference text

The `log` role is used to identify an element that creates a [live region](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) where new information is added in a meaningful order and old information may disappear.

## Description

A log is a type of live region where new information is added in meaningful order and old information may disappear. Examples include chat logs, messaging history, game log, or an error log. In contrast to other live regions, in this role there is a relationship between the arrival of new items in the log and the reading order. The log contains a meaningful sequence and new information is added only to the end of the log, not at arbitrary points.

In contrast to other types of live region, a log is sequentially ordered and new information is only added to the end of the log. When this role is added to an element, the browser will send out an accessible log event to assistive technology products which can then notify the user about it.

By default, updates contain only the changes to the live region and these are announced when the user is idle. Elements with the role `log` have an implicit `aria-live` value of `polite`. Where the user needs to hear the entire live region upon a change `aria-atomic="true"` should be set. To have announcements made as soon as possible and where the user may be interrupted, `aria-live="assertive"` can be set for more aggressive updates.

### Associated WAI-ARIA roles, states, and properties

- [`aria-atomic`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md)
  - : Defines whether assistive technologies should present all, or only parts of, the changed region. Elements with the role `log` have an implicit `aria-atomic` value of `false`.

- [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)
  - : Defines when assistive technology should inform the user of updates to content. Elements with the role `log` have an implicit `aria-live` value of `polite`, meaning screen readers will announce changes inside the log when the user is idle.

- `aria-label` and `aria-labelledby`
  - : The `log` is required to have an accessible name. Use `aria-labelledby` if a visible label is present, otherwise use `aria-label`.

## Best practices

With an area that has scrolling text, such as a stock ticker, the [`marquee`](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md) role should be used instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/log_role)

## See also

- [ARIA: `alert` role](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md)
- [ARIA: `marquee` role](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md)
- [ARIA: `status` role](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md)
- [ARIA: `timer` role](Web-Accessibility-ARIA-Reference-Roles-timer_role--8ed80c6609.md)
- [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md)
