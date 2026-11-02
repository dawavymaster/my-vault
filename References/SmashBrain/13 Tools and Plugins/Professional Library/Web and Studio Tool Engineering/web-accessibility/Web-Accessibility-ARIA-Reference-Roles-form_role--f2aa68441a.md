---
title: 'MDN — ARIA: form role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/form_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2b96ac843361ad265443c6a0f633fc02e678dff63ece5a2434f23fb84d5de62
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 716
---

# MDN — ARIA: form role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessible name](../glossary/Glossary-Accessible_name--71e33c7353.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: main role](Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/form_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/form_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/form_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#form', 'https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/form.html']`

## Reference text

The `form` role can be used to identify a group of elements on a page that provide equivalent functionality to an HTML form. The form is not exposed as a landmark region unless it has an [accessible name](../glossary/Glossary-Accessible_name--71e33c7353.md).

```html
<div role="form" id="contact-info" aria-label="Contact information">
  <!-- form content -->
</div>
```

This is a form that collects and saves a user's contact information.

> [!WARNING]
> Use an HTML [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element to contain your form controls, rather than the ARIA `form` role, unless you have a very good reason.
> The HTML `<form>` element is sufficient to tell assistive technologies that there is a form.

## Description

A `form` [landmark](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) identifies a region of content that contains a collection of items and objects that, as a whole, combine to create a form when no other named landmark is appropriate (e.g., [`main`](Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md) or [`search`](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md)).

> [!NOTE]
> Using the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element will automatically communicate a section of content as a `form` landmark, if it is provided an accessible name. Developers should always prefer using the correct semantic HTML element over using ARIA.

Use the HTML [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element if possible. The `<form>` element defines a `form` landmark when it has an accessible name (e.g., [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md), [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) or [`title`](../web-html/Web-HTML-Reference-Global_attributes-title--47469b3d06.md)). Make sure to have a unique label on each form in a document to help users understand the purpose of the form. This label should be visible to all users, not just assistive technology users. Use the `search` landmark instead of the `form` landmark when the form is used for search functionality.

Use the `role="form"` to identify a region of the page; do not use it to identify every form field. Even if you are using the form landmark instead of `<form>`, you are encouraged to use native HTML form controls like [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).

### Associated WAI-ARIA roles, states, and properties

No role specific states or properties.

### Keyboard interactions

No role specific keyboard interactions

### Required JavaScript features

- `onsubmit`
  - : The onSubmit event handler handles the event raised when the form is submitted. Anything that is not a `<form>` cannot be submitted, therefore you would have to use JavaScript to build an alternative data submission mechanism, for example with [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md).

## Examples

```html
<div role="form" id="send-comment" aria-label="Add a comment">
  <label for="username">Username</label>
  <input
    id="username"
    name="username"
    autocomplete="nickname"
    autocorrect="off"
    type="text" />

  <label for="email">Email</label>
  <input
    id="email"
    name="email"
    autocomplete="email"
    autocapitalize="off"
    autocorrect="off"
    spellcheck="false"
    type="text" />

  <label for="comment">Comment</label>
  <textarea id="comment" name="comment"></textarea>

  <input value="Comment" type="submit" />
</div>
```

It is recommended to use `<form>` instead.

```html
<form id="send-comment" aria-label="Add a comment">…</form>
```

## Accessibility concerns

### Use sparingly

[Landmark roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) are intended to identify larger overall sections of the document. Using too many landmark roles can create "noise" in screen readers, making it difficult to understand the overall layout of the page.

### Inputs are not forms

You do not need to declare `role="form"` on every [form element](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md) (inputs, text areas, selects, etc.). It should be declared on the HTML element that wraps the form elements. Ideally, use the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element as the wrapping element and do not declare `role="form"`.

### Search

If a form is used to search, you should use the more specialized [`role="search"`](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md) value.

### Labeling landmarks

An accessible name is strongly recommended for the `form` role, although not required by ARIA.

Each [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element and form `role` that needs to be exposed as a landmark must be given an accessible name. This name will allow an assistive technology user to be able to quickly understand the purpose of the form landmark.

Use an `aria-labelledby`, `aria-label` or `title` on the same element that was given the `role="form"` to provide it an accessible name.

#### Using `role="form"`

```html
<div role="form" id="gift-cards" aria-label="Purchase a gift card">
  <!-- form content -->
</div>
```

#### Redundant descriptions

Screen readers will announce the type of role the landmark is. Because of this, you do not need to describe what the landmark is in its label. For example, a declaration of `role="form"` with an `aria-label="Contact form"` may be announced redundantly as, "contact form form".

## Best practices

### Prefer HTML

Using the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element will automatically communicate that the element has a role of `form`. If possible, prefer using the semantic `<form>` element instead of the `form` role.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/form_role)

## See also

- The [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element
- The [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element
