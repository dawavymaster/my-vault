---
title: 'MDN — ARIA: aria-autocomplete attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-autocomplete
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d38f89bef8646d10c7618509deb51361f8ab216f2b687fe2ebd045fcb4a32ec9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 873
---

# MDN — ARIA: aria-autocomplete attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: ariaAutoComplete property](../web-api/Web-API-Element-ariaAutoComplete--941f45fcaa.md) · [ARIA: aria-activedescendant attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) · [ARIA: aria-controls attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) · [ARIA: aria-expanded attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) · [ARIA: aria-haspopup attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) · [ARIA: combobox role](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-autocomplete) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-autocomplete/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-autocomplete/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `['https://w3c.github.io/aria/#aria-autocomplete,', 'https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-both/']`

## Reference text

The `aria-autocomplete` attribute indicates whether inputting text could trigger display of one or more predictions of the user's intended value for a [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md), [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md), or [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md) and specifies how predictions will be presented if they are made.

## Description

Autocompletion is user interface feature wherein inline suggestions are made as a user types in an input. Suggested text for completing the value of the field dynamically appears in the field after the input cursor, and the suggested value becomes the value if the user performs an action, such as tabbing, that causes focus to leave the field.

The `aria-autocomplete` property describes the type of autocompletion interaction model a textbox, searchbox, or combobox will use when dynamically helping users complete text input. It distinguishes between two models: the **inline** model (`aria-autocomplete="inline"`), which presents a single predicted value and the **list** model (`aria-autocomplete="list"`), which presents a collection of possible values in a separate element that pops up next to or below the text input, similar to a [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md). A third value, `aria-autocomplete="both"` is for when the interface will present a list while also including a predicted value. The default is `none`, meaning the textbox, searchbox, or combobox will not provide an auto complete value.

The `aria-autocomplete` property only describes the type of predictive behavior for an input element for assistive technologies; it doesn't provide the functionality. The actual autocompletion should be provided using HTML attributes or JavaScript.

If the suggested autocomplete value provides suggested values that aren't dependent on the input provided by the user, consider omitting autocomplete for everyone. For example, a searchbox input displaying unfiltered recent search terms may be helpful to a marketing team on an e-commerce site, but likely isn't helpful for the screen reader user. When it is best to not specify a value for `aria-autocomplete` or to set the value to the `none` default, likely your non-assistive technology users also don't need the experience.

When implementing autocomplete functionality, ensure the suggested portion of the value is presented as selected text to enable distinguishing between a user's input and the suggestion. Make sure that when the suggested value is not the desired value, users can easily delete the suggestion or replace it by continuing to type.

When implementing a list of values, DOM focus should remain on the text input while the suggestion list is displayed.

- include [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) with the value of the id of the suggested list of values.
- include [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) matching the role of the element that contains the collection of suggested values.
- manage focus, if required, including using [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) if the collection container supports.
- use the [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) state on the element with role [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md) to communicate that the list is displayed.

If an autocomplete list value is automatically accepted when the field loses focus, the list must be contained in a role that supports `aria-activedescendant`, with the value of `aria-activedescendant` on the input field dynamically adjusted to refer to the element containing the selected suggestion.

## Values

- `none` (default)
  - : When a user is providing input, no automatic suggestion is displayed.
- `inline`
  - : `aria-autocomplete="inline"` text suggesting one way to complete the provided input may be dynamically inserted after the caret.
- `list`
  - : `aria-autocomplete="list"` When a user is providing input, an element containing a collection of values that could complete the provided input may be displayed.
- `both`
  - : `aria-autocomplete="both"` an input to offer both models at the same time. When a user is providing input, an element containing a collection of values that could complete the provided input may be displayed. If displayed, one value in the collection is automatically selected, and the text needed to complete the automatically selected value appears after the caret in the input.

## Associated roles

Used in roles:

- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md) role
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md) role
- inherits from [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md) role

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-autocomplete)

## See also

- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md) role
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md) role
- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md) role
- [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element and the [`<input> list` attribute](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute
- [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) attribute
- [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) attribute
- [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) attribute
- [Editable Combobox With Both List and Inline Autocomplete Example](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-both/)
- [Event.ariaAutoComplete](../web-api/Web-API-Element-ariaAutoComplete--941f45fcaa.md)
