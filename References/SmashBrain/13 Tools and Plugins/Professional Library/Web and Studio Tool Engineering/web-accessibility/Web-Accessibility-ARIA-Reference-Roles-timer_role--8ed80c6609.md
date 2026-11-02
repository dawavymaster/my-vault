---
title: 'MDN — ARIA: timer role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/timer_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ec506e6c5910e4d7b3051eb88dc02fcd5bc028953ea80488a3a4d0fe66cba6e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 550
---

# MDN — ARIA: timer role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) · [ARIA: aria-atomic attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-live attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) · [ARIA: alert role](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/timer_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/timer_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/timer_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#timer`

## Reference text

The **`timer`** role indicates to assistive technologies that an element is a numerical counter listing the amount of elapsed time from a starting point or the remaining time until an end point. Assistive technologies will not announce updates to a timer as it has an implicit [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) value of `off`.

```html
<div role="timer" id="eggtimer">0</div>
```

This defines this `div` element as a timer with no remaining time.

## Description

The `timer` role indicates to assistive technologies that this part of the web content is a live region containing a timer listing the time remaining or elapsed time. A timer's inner text should be an updating current time measurement. While the value does not necessarily need to be machine parsable, it should continuously update at regular intervals unless the timer is paused or reaches its end-point.

Along with [`alert`](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md), [`log`](Web-Accessibility-ARIA-Reference-Roles-log_role--fa8dda98ce.md), [`marquee`](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md), and [`status`](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md) the `timer` role is a live region and can be modified by [live region](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) attributes.

### Associated WAI-ARIA roles, states, and properties

- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) or [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
  - : Some screen readers announce the name of a timer element before announcing its contents. If a name is visible, reference it using `aria-labelledby`. Including an `aria-label` provides a method for prefacing the visible content of a timer element with text that is not displayed when a screen reader reads the content. Naming a timer is not required so if nothing is appropriate both these attributes can be omitted.

- [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)
  - : Elements with the role `timer` have an implicit `aria-live` value of `off`.

## Accessibility concerns

If a time limit needs to be in place, for example, for security reasons, the user should have the option to turn it off or extend it. This restriction does not apply if the time limit is due to a live event, such as an auction or a game, or if the time to complete the form is essential for a valid submission.

## Examples

### A basic timer

This example has a timer that counts down from 30 seconds to 0 seconds. The whole time display region has `role="timer"`, and also [`aria-atomic`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) to indicate that the region should be announced as a whole, not just the changed regions. Due to the implicit `aria-live="off"`, changes are not announced by default; we manually change the role to `"alert"` when the timer reaches 10 seconds remaining so it gets announced once.

```html
<div id="countdown" role="timer" aria-atomic="true">
  <span id="number">30</span> seconds left!
</div>
```

```css
html {
  font-size: 50px;
  text-align: center;
  margin-top: 1em;
  font-family: sans-serif;
}

#number {
  font-family: monospace;
  color: #cc0000;
  font-weight: bold;
  font-size: 1.25em;
  vertical-align: middle;
}
```

```js
const numElement = document.getElementById("number");
const liveRegion = document.getElementById("countdown");
let startTime = new Date().getTime();

function decrement() {
  const timeNow = new Date().getTime();
  const elapsedTime = Math.floor((timeNow - startTime) / 1000);
  let newNumber = 30 - elapsedTime;

  if (newNumber >= 0) {
    numElement.textContent = newNumber;
  }

  if (newNumber === 10) {
    liveRegion.setAttribute("role", "alert");
    setTimeout(() => {
      liveRegion.setAttribute("role", "timer");
    }, 999);
  }
}

window.setInterval(() => {
  decrement();
}, 500);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/timer_role)

## See also

- [ARIA: `alert` role](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md)
- [ARIA: `log` role](Web-Accessibility-ARIA-Reference-Roles-log_role--fa8dda98ce.md)
- [ARIA: `marquee` role](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md)
- [ARIA: `status` role](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md)
- [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md)
