---
title: 'MDN — ARIA: alert role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/alert_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 42f422582283f72edc2873318e2b564dbef39528471156f2656d67dc0396665c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 971
---

# MDN — ARIA: alert role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) · [ARIA: aria-atomic attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) · [ARIA: aria-live attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) · [ARIA: alertdialog role](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md) · [ARIA: log role](Web-Accessibility-ARIA-Reference-Roles-log_role--fa8dda98ce.md) · [ARIA: marquee role](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/alert_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/alert_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/alert_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#alert`

## Reference text

The `alert` role is for important, and usually time-sensitive, information. The `alert` is a type of [`status`](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md) processed as an atomic live region.

## Description

The `alert` role is used to communicate an important and usually time-sensitive message to the user. When this role is added to an element, the browser will send out an accessible alert event to assistive technology products which can then notify the user.

The alert role should only be used for information that requires the user's immediate attention, for example:

- An invalid value was entered into a form field
- The user's login session is about to expire
- The connection to the server was lost so local changes will not be saved

The `alert` role should only be used for text content, not interactive elements such as links or buttons. The element with the `alert` role does not have to be able to receive focus, as screen readers (speech or braille) will automatically announce the updated content regardless of where keyboard focus when the role is added.

The `alert` role is added to the node containing an alert message, **not** the element causing the alert to be triggered. Alerts are [assertive live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md). Setting `role="alert"` is equivalent to setting [`aria-live="assertive"`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md) and [`aria-atomic="true"`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md). As they don't receive focus, focus does not need to be managed and no user interaction should be required.

> [!WARNING]
> Because of its intrusive nature, the `alert` role must be used sparingly and only in situations where the user's immediate attention is required.

The [`alert`](https://w3c.github.io/aria/#alert) role is of the five [live region](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) roles. Dynamic changes that are less urgent should use a less aggressive method, such as including `aria-live="polite"` or using an other live region role like [`status`](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md). If the user is expected to close the alert, then the [`alertdialog`](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md) role should be used instead.

The most important thing to know about the `alert` role is that it's for content that is dynamically displayed, not for content that appears on page load. It is perfect for situations such as when a user fills out a form and JavaScript is used to add an error message - the alert would immediately read out the message. It should not be used on HTML that the user hasn't interacted with. For example, if a page loads with multiple visible alerts scattered throughout, the alert role should not be used, as the messages were not dynamically triggered.

As with all other [live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md), alerts will only be announced when the content of the element with `role="alert"` is _updated_. Make sure that the element with the role is present in the page's markup first - this will "prime" the browser and screen reader to keep watching the element for changes. After this, any changes to the content will be announced. Do not try to dynamically add/generate an element with `role="alert"` that is already populated with the alert message you want announced - this generally does _not_ lead to an announcement, as it is not a content change.

As the `alert` role reads out any content that has changed, it should be used with caution. Alerts, by definition, are disruptive. Several alerts at once, and unnecessary alerts, create bad user experiences.

## Examples

The following are common examples of alerts and how to implement them:

### Example 1: Making ready-made content inside an element with an alert role visible

If the content _inside_ the element with `role="alert"` is initially hidden using CSS, making it visible will cause the alert to fire. This means that an existing alert container element can be "reused" multiple times.

```css
.hidden {
  display: none;
}
```

```html
<div id="expirationWarning" role="alert">
  <span class="hidden">Your log in session will expire in 2 minutes</span>
</div>
```

```js
// removing the 'hidden' class makes the content inside the element visible, which will make the screen reader announce the alert:
document
  .getElementById("expirationWarning")
  .firstChild.classList.remove("hidden");
```

### Example 2: Dynamically changing the content inside an element with an alert role

Using JavaScript, you can dynamically change the content _inside_ the element with `role="alert"`. Note that if you need to fire the same alert multiple times (i.e., the content you're dynamically inserting is the same as before), this generally won't be seen as a change and will _not_ lead to an announcement. For this reason, it's usually best to briefly "clear" the contents of the alert container before then injecting the alert message.

```html
<div id="alertContainer" role="alert"></div>
```

```js
// clear the contents of the container
document.getElementById("alertContainer").textContent = "";
// inject the new alert message
document.getElementById("alertContainer").textContent =
  `Your session will expire in ${expiration} minutes`;
```

### Example 3: Visually hidden alert container for screen reader notifications

It's possible to visually hide the alert container itself, and use it to provide updates/notifications explicitly for screen readers. This can be useful in situations where important content on the page has been updated, but where the change would not be immediately obvious to a screen-reader user.

However, make sure that the container is not hidden using `display:none`, as this will hide it even from assistive technologies, meaning that they won't be notified of any changes. Instead, use something like the [`.visually-hidden` styles](https://www.a11yproject.com/posts/how-to-hide-content/).

```html
<div id="hiddenAlertContainer" role="alert" class="visually-hidden"></div>
```

```css
.visually-hidden {
  clip: rect(0 0 0 0);
  clip-path: inset(50%);
  height: 1px;
  overflow: hidden;
  position: absolute;
  white-space: nowrap;
  width: 1px;
}
```

```js
// clear the contents of the container
document.getElementById("hiddenAlertContainer").textContent = "";
// inject the new alert message
document.getElementById("hiddenAlertContainer").textContent =
  "All items were removed from your inventory.";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/alert_role)

## See also

- [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)
- [`aria-atomic`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md)
- [ARIA: `log` role](Web-Accessibility-ARIA-Reference-Roles-log_role--fa8dda98ce.md)
- [ARIA: `marquee` role](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md)
- [ARIA: `status` role](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md)
- [ARIA: `timer` role](Web-Accessibility-ARIA-Reference-Roles-timer_role--8ed80c6609.md)
- [ARIA: `alertdialog` role](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md)
- [ARIA: live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md)
- [ARIA Practices alert example](https://www.w3.org/WAI/ARIA/apg/patterns/alert/examples/alert/)
