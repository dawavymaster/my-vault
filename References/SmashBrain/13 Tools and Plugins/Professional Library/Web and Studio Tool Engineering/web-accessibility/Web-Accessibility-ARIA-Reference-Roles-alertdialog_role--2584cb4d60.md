---
title: 'MDN — ARIA: alertdialog role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/alertdialog_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17cb6e30e2509274099709ee9aa0894e1d9cec3475a9b337844da9f959895d6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 603
---

# MDN — ARIA: alertdialog role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Window: prompt() method](../web-api/Web-API-Window-prompt--d3501707b2.md) · [ARIA: aria-describedby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-modal attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-modal--86b8778325.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/alertdialog_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/alertdialog_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/alertdialog_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#alertdialog`

## Reference text

The **alertdialog** role is to be used on modal alert dialogs that interrupt a user's workflow to communicate an important message and require a response.

## Description

The `alertdialog` role is used to notify users of urgent information that demands the user's immediate attention. Including `role="alertdialog"` on the element containing the dialog helps assistive technology identify the content as being grouped and separated from the rest of the page content. Examples include error messages that require confirmation and other action confirmation prompts.

As the name implies, `alertdialog` is a mashup of the [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md) and [`alert`](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md) roles. `alertdialog` is a type of `dialog` with similar use cases as `alert`, but for when a user response is required.

> [!NOTE]
> The `alertdialog` role should only be used for alert messages that have associated interactive controls. If an alert dialog only contains static content and has no interactive controls at all, use [`alert`](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md) instead.

Being a type of dialog, the [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md) role's states, properties, and keyboard focus requirements are applicable to the `alertdialog` role as well.

Because of its urgent nature, interrupting the user's workflow, alert dialogs should be [modal](Web-Accessibility-ARIA-Reference-Attributes-aria-modal--86b8778325.md).

The alert dialog must have at least one focusable control — such as Confirm, Close, and Cancel — and focus must be moved to that control when the alert dialog appears. Alert dialogs can have additional interactive controls such as text fields and checkboxes.

The `alertdialog` role is not to be used as a replacement for other dialogs, including no-confirmation-required `alert` dialogs ([`Window.alert()`](../web-api/Web-API-Window-alert--b0356be752.md)) and prompts ([`Window.prompt()`](../web-api/Web-API-Window-prompt--d3501707b2.md)).

Adding `role="alertdialog"` alone is not sufficient to make an alert dialog accessible. The following are also important:

- Labeling the alert dialog is strongly recommended
- Keyboard focus must be managed correctly

An accessible name is strongly recommended for the `alertdialog` role, although not required by ARIA. Define the accessible name with [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md). The alert dialog text must have an [accessible description](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20description) using [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md).

### Associated WAI-ARIA roles, states, and properties

- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
  - : Use this attribute to label the alertdialog. The `aria-labelledby` attribute is generally the id of the element used to title the alertdialog.

- [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)
  - : Use this attribute to encompass the description of the contents of the alert dialog. The value of the `aria-describedby` attribute is generally the ID of the element containing the alert dialog's messaging, usually coming right after the title.

## Examples

### Example 1: A basic alert dialog

```html
<div
  role="alertdialog"
  aria-labelledby="dialog1Title"
  aria-describedby="dialog1Desc">
  <div role="document" tabindex="0">
    <h2 id="dialog1Title">Your login session is about to expire</h2>
    <p id="dialog1Desc">To extend your session, click the OK button</p>
    <button>OK</button>
  </div>
</div>
```

The code snippet above shows how to mark up an alert dialog that only provides a message and an OK button.

### Example 2: Confirmation dialog with two options

```html
<div
  id="alert_dialog"
  role="alertdialog"
  aria-modal="true"
  aria-labelledby="dialog_label"
  aria-describedby="dialog_desc">
  <h2 id="dialog_label">Confirmation</h2>
  <div id="dialog_desc">
    <p>Are you sure you want to delete this image?</p>
    <p>This change can't be undone.</p>
  </div>
  <ul>
    <li>
      <button id="close-btn" type="button">No</button>
    </li>
    <li>
      <button id="confirm-btn" type="button" aria-controls="form">Yes</button>
    </li>
  </ul>
</div>
```

```js
document.getElementById("close-btn").addEventListener("click", () => {
  closeDialog();
});
document.getElementById("confirm-btn").addEventListener("click", (event) => {
  deleteFile();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/alertdialog_role)

## See also

- HTML [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
- [The `dialog` role](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md)
- [The `alert` role](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md)
- [`aria-modal` attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-modal--86b8778325.md)
- [`Window.alert()`](../web-api/Web-API-Window-alert--b0356be752.md)
- [`Window.prompt()`](../web-api/Web-API-Window-prompt--d3501707b2.md)
