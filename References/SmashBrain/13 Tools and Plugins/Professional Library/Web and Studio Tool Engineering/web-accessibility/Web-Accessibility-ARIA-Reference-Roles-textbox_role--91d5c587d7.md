---
title: 'MDN — ARIA: textbox role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/textbox_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d3faa36ce6740c824dc0121d31e02daac690eaf73210771b3ada79b9c783f459
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1236
---

# MDN — ARIA: textbox role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-activedescendant attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) · [ARIA: aria-autocomplete attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md) · [ARIA: aria-controls attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) · [ARIA: aria-haspopup attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) · [ARIA: aria-multiline attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-multiline--deeed92077.md) · [ARIA: aria-owns attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/textbox_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/textbox_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/textbox_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`

## Reference text

The `textbox` role is used to identify an element that allows the input of free-form text. Whenever possible, rather than using this role, use an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element with [type="text"](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), for single-line input, or a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element for multi-line input.

## Description

When an element has the `textbox` role, the browser sends an accessible textbox event to assistive technologies, which can then notify the user about it.

The default is a single line input, in which <kbd>Return</kbd> or <kbd>Enter</kbd> submits the form; in this case, it is preferable to use an HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) with `type="text"`. To create a multi-line text box which supports line breaks, as in an HTML [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), set `aria-multiline="true"`. Including the HTML `contenteditable` attribute ensures the text node is editable.

```html
<!-- Text input field -->
<div id="txtboxLabel">Enter your five-digit zip code</div>
<div
  role="textbox"
  contenteditable="true"
  aria-placeholder="5-digit zip code"
  aria-labelledby="txtboxLabel"></div>

<!-- Multi-line text area -->
<div id="txtboxMultilineLabel">Enter the tags for the article</div>
<div
  role="textbox"
  contenteditable="true"
  aria-multiline="true"
  aria-labelledby="txtboxMultilineLabel"
  aria-required="true"></div>
```

Semantic elements are more concise and require no JavaScript to support textbox features.

```html
<label for="txtbox">Enter your five-digit zip code</label>
<input type="text" placeholder="5-digit zip code" id="txtbox" />

<!-- Multi-line text area -->
<label for="txtboxMultiline">Enter the tags for the article</label>
<textarea id="txtboxMultiline" required></textarea>
```

Where a text field is read-only, indicated this by setting `aria-readonly="true"` on the element.

### Associated ARIA properties

- [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) attribute
  - : Taking as its value the ID of is either a descendant of the element with DOM focus or is a logical descendant as indicated by the [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute, it indicates when that element has focus, when it is part of a composite widget such as a [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md). For example, in a combobox, focus may remain on the textbox while the value of `aria-activedescendant` on the textbox element refers to a descendant of a popup listbox that is controlled by the textbox. This attribute must be updated programmatically as the focus changes.
- [`aria-autocomplete`](Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md) attribute
  - : Indicates whether and how the user's input into the field could trigger display of a prediction of the intended value. It supports the following values:
    - `inline`: Predicted text is inserted after the caret.
    - `list`: Predicted text is presented as a collection of values.
    - `both`: Predicted text is presented as a collection of values, with the text needed to complete one value inserted after the caret.
    - `none` (default): Predicted text is not offered.

    If list or both is set, the [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) and [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) attributes should also be included. The value of `aria-controls` is the ID of the element that contains the list of suggested values. Additionally, either the textbox or a containing element with role `combobox` has a value for `aria-haspopup` that matches the role of the element that contains the list of suggested values.

- [`aria-multiline`](Web-Accessibility-ARIA-Reference-Attributes-aria-multiline--deeed92077.md) attribute
  - : If `aria-multiline="true"` is set, the AT informs the user that the textbox supports multi-line input, with the expectation that <kbd>Enter</kbd> or <kbd>Return</kbd> will create a line break rather than submitting the form. ARIA does not alter the behavior of the element; rather this feature must be controlled by the developer. If false is set, or the attribute is omitted and defaults to false, the user expectation is that the control is a single line text box, and <kbd>Enter</kbd> or <kbd>Return</kbd> submits the form.

- [`aria-placeholder`](Web-Accessibility-ARIA-Reference-Attributes-aria-placeholder--899f76582d.md) attribute
  - : Represents a hint (word or phrase) to the user about what to enter into the text field. The hint should be a sample value or a brief description of the expected format. This information should not be used as a substitute for a label: a label is focusable, permanent, indicates what kind of information is expected, and increases the hit area for setting focus on the control, whereas placeholder text is only temporary hint about the expected value, which if implemented incorrectly can decrease accessibility. The placeholder should be visible when the control's value is the empty string such as when the control first receives focus and when users remove a previously-entered value. Instead of using `aria-placeholder`, use the semantic `<input type="text">` or `<textarea>` with a `placeholder` attribute.
- [`aria-readonly`](Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md) attribute
  - : Indicates that the user cannot modify the value of the text field. Instead of using `aria-readonly`, use the semantic `<input type="text">` or `<textarea>` with a `readonly` attribute.
- [`aria-required`](Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md) attribute
  - : Indicates that a value must be provided for the field before it is submitted. Instead of using `aria-required`, use the semantic `<input type="text">` or `<textarea>` with a `required` attribute.

### Keyboard interactions

In a single-line use (when `aria-multiline` is `false` or not used), the Return or Enter key submits the form. In a multi-line use (when `aria-multiline` is `true`), Return or Enter key inserts a line break.

### JavaScript features

All features associated with any and all properties and states must be maintained, and forms submission on enter or return on a single line textbox needs to be handled.

- Focus event handler and aria-activedescendant attribute
  - : If you are implementing a composite widget, such as a combobox composed of a text box and a listbox, you need to manage the `aria-activedescendant` attribute using a handler. Before using this technique, ensure that the browsers you need to target currently support it. See the [specification of aria-descendant](https://w3c.github.io/aria/#aria-activedescendant) for further information.

> [!NOTE]
> It is a better practice to use an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element with type="text", or a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element instead of the ARIA textbox role. When using either semantic element, the ARIA textbox role is not necessary. See [Notes on Using ARIA in HTML](https://w3c.github.io/using-aria/).

## Possible effects on user agents and assistive technology

When the `textbox` role is added to an element, or such an element becomes visible, the user agent should do the following:

- Expose the element as having a textbox role in the operating system's accessibility API.
- Fire an accessible textbox event using the operating system's accessibility API if it supports it.

Assistive technology products should listen for such an event and notify the user accordingly:

- Screen readers should announce its label and role when focus first lands on a textbox. If it also contains content, this should be announced as with a regular textbox.
- Screen magnifiers may enlarge the textbox.

> [!NOTE]
> Opinions may differ on how assistive technology should handle this technique. The information provided above is one of those opinions and may be experienced differently.

## Examples

### Example 1: Adding the role in the HTML code for single line input

The snippet below shows how the textbox role is added directly into the HTML source code.

```html
<div role="textbox" contenteditable="true"></div>
```

### Example 2: Adding the role in the HTML code for multi-line input

The snippet below shows how the textbox role is added directly into the HTML source code.

```html
<div role="textbox" contenteditable="true" aria-multiline="true"></div>
```

## Best practices

Be sure to add the `contenteditable="true"` attribute to the HTML element to which this role is applied. Do so even if you set `aria-readonly` to `true`; in this way, you communicate that the content would be editable if it were not read-only.

## See also

- [ARIA: search role](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md)
