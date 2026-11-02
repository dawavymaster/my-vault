---
title: 'MDN — ARIA: aria-modal attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-modal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cc1d26a1ee6c8c5bf04fd287c9c7281b65bb11ad9898021404f57922d4f917d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 902
---

# MDN — ARIA: aria-modal attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [HTMLElement: inert property](../web-api/Web-API-HTMLElement-inert--3a4ac21d18.md) · [ARIA: aria-describedby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-hidden attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-modal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-modal/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-modal/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-modal`

## Reference text

The `aria-modal` attribute indicates whether an element is modal when displayed.

## Description

A section of content is "modal" means navigation is limited to the area itself and the background (the ancestors and siblings of the modal) is hidden. Setting `aria-modal="true"` on [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md) and [`alertdialog` role](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md) containers indicates the presence of a "modal" element to users of assistive technology, but does not actually make the element modal. The features that make the element actually modal must be implemented by the developer.

> [!NOTE]
> ARIA only modifies the accessibility tree, modifying how assistive technology presents the content to your users. ARIA doesn't change anything about an element's function or behavior. To create a modal effect you must use JavaScript to manage behavior, focus, and ARIA states.

Relevant only on `dialog` and `alertdialog` containers, setting `aria-modal="true"` tells assistive technologies to let the user know the ability to interact with, or access other content on the page requires the modal dialog to be closed or otherwise lose focus.

Modal dialogs are when content is displayed and the user's interaction is limited to only that section until it is dismissed.

When creating modal dialogs, `aria-modal="true"` tells assistive technologies that the windows underneath the current dialog are not part of the modal content.

When a modal element is displayed, focus should be placed in the modal. Focus needs to be "trapped" inside the modal when it is visible, until it is dismissed. Assistive technology (<abbr>AT</abbr>) can then navigate the modal's content and understand the scope of the modal's content. The `aria-modal` attribute helps AT communicate the bounds of the modal and distinguishes it from the rest of the page's content. When dismissed, focus should return to the element that triggered the modal.

Ensure the modal is controllable using only its descendant elements. If a modal dialog has a close button, the button should be a descendant contained with the modal container in the DOM.

When a modal element is displayed, authors **should** mark all other contents as inert (such as "inert subtrees" in HTML). Disabled content is not inert content. Inert content cannot be interacted with using both normal and specialized browsing modes such as caret browsing, which allow an assistive technology user to explore a page in detail. This includes disabled content, whose content may provide meaning.

The [`inert`](../web-html/Web-HTML-Reference-Global_attributes-inert--6c86944128.md) attribute is a boolean attribute that indicates, by its presence, that the element and all its shadow-including descendants are to be made inert.

Including `aria-modal="true"` on a [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md) or [`alertdialog`](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md), removes the requirement of putting [`aria-hidden`](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) on background content, as the `aria-modal` informs assistive technologies that content outside a dialog is inert. Note that while support for the [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element is good, thoroughly testing your implementation is vitally important.

If a dialog is not modal — there is no inert background and focus isn't confined to the dialog — either include `aria-modal="false"` or omit the attribute altogether.

## Example

```html
<div id="backdrop" class="no-scroll">
  <div
    role="alertdialog"
    aria-modal="true"
    aria-labelledby="dialog_label"
    aria-describedby="dialog_desc">
    <h2 id="dialog_label">Confirmation</h2>
    <div id="dialog_desc">
      <p>Are you sure you want to delete this file?</p>
    </div>
    <button id="close-btn" type="button">No. Close this popup.</button>
    <button id="confirm-btn" type="button">Yes. Delete the file.</button>
  </div>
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

This partial example includes an `alertdialog` nested in a full-screen, non-scrollable backdrop.

The [`role="alertdialog"`](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md) identifies the element that serves as the alert dialog container. The [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) provides the alert dialog an accessible name by referring to the element that provides the alert dialog title. The [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) attribute gives the alert dialog an [accessible description](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20description) by referring to the alert dialog content that describes the primary message or purpose of the alert dialog.

The `aria-modal="true"` informs the assistive technology user that the content underneath the dialog is not interactive so long as the element with a declaration of `role="alertdialog"` has focus.

The `aria-modal` attribute exposes the existence of the modal to assistive technologies so the disabling of the content behind the modal can be communicated to AT users. Like all ARIA attributes, `aria-modal` itself has no effect on the page's functionality; focus management and disabling, interactivity on background elements, and the ability to remove focus from the alertdialog must all be managed with JavaScript.

## Values

- `false` (default)
  - : Element is not modal.
- `true`
  - : Element is modal.

## Associated interfaces

- [Element.ariaModal](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaModal)
  - : The [`ariaModal`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaModal) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-modal` attribute.
- [ElementInternals.ariaModal](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaModal)
  - : The [`ariaModal`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaModal) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-modal` attribute.

## Associated roles

Used in roles:

- [`window`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/window_role)

Inherits into roles:

- [`alertdialog`](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md)
- [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-modal)

## See also

- HTML [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
- [`alertdialog` role](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md)
- [`dialog` role](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md)
- HTML [`inert` global attribute](../web-html/Web-HTML-Reference-Global_attributes-inert--6c86944128.md)
- HTMLElement API [`inert`](../web-api/Web-API-HTMLElement-inert--3a4ac21d18.md) property
