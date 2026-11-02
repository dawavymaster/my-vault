---
title: 'MDN — ARIA: aria-multiline attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-multiline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 46deb593a8cfdcaf2e9c1467d4b872e9894215d2170cd86bdba9fd73fcb58d38
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 396
---

# MDN — ARIA: aria-multiline attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: searchbox role](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md) · [ARIA: textbox role](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<textarea>` HTML textarea element](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-multiline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-multiline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-multiline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-multiline`

## Reference text

The `aria-multiline` attribute indicates whether a `textbox` accepts multiple lines of input or only a single line.

## Description

The default behavior of the <kbd>Enter</kbd> or <kbd>Return</kbd> key differs between single-line and multi-line text fields. When user focus is in a single-line `{{htmlelement("input/text", '&lt;input type="text"&gt;')}}`, an <kbd>Enter</kbd> or <kbd>Return</kbd> keystroke usually submits the form.

When user focus is in a multi-line [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), the keystroke inserts a line break. Only relevant for elements with the [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md) role set, the `aria-multiline` attribute indicates to assistive technologies whether that text box accepts multiple lines of input or only a single line, setting expectations as to what type of data to enter and what those keystroke will do.

> [!NOTE]
> Where possible, use the HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or the [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), as these have built-in semantics and behaviors, do not require ARIA attributes or scripting, and have keyboard support built in.

If the `aria-multiline="true"` is set, it means the textbox widget will accept line breaks within the input, similar to the HTML [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md). Elements with a role of `textbox` that do not have the attribute, or with the value set to `false`, are simple text boxes.

Be aware of focus and keystrokes when designing text boxes. ARIA only modifies the accessibility tree and therefore how assistive technology presents the textbox to your users. ARIA doesn't change anything about an element's default function or behavior. When not using semantic HTML elements for their intended purpose and default functionality, you must use JavaScript to manage behavior and functionality, including responding to keystroke events.

## Values

- `true`
  - : The text box accepts multiple lines of input.

- `false`
  - : The text box only accepts a single line of input.

## Associated interfaces

- [Element.ariaMultiLine](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaMultiLine)
  - : The [`ariaMultiLine`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaMultiLine) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-multiline` attribute.
- [ElementInternals.ariaMultiLine](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaMultiLine)
  - : The [`ariaMultiLine`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaMultiLine) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-multiline` attribute.

## Associated roles

Used in roles:

- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)

Inherits into roles:

- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-multiline)

## See also

- ARIA [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md) role
- ARIA [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md) role
