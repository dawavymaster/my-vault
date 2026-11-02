---
title: MDN — `tabindex` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/tabindex
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0145edacef82c845ce77d202ede8af06304c5de9f771926538f0964d36f00fb0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 664
---

# MDN — `tabindex` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [User agent](../glossary/Glossary-User_agent--946b146bb9.md) · [What is accessibility?](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md) · [HTMLElement: focus() method](../web-api/Web-API-HTMLElement-focus--c4cbbd2780.md) · [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md) · [Ordering flex items](../web-css/Web-CSS-Guides-Flexible_box_layout-Ordering_items--0bbc13d99e.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/tabindex) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/tabindex/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/tabindex/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.tabindex`

## Reference text

The **`tabindex`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) allows developers to make HTML elements focusable, allow or prevent them from being sequentially focusable (usually with the <kbd>Tab</kbd> key, hence the name) and determine their relative ordering for sequential focus navigation.

[MDN InteractiveExample — HTML Demo: tabindex](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/tabindex)

```html interactive-example
<p>Click anywhere in this pane, then try tabbing through the elements.</p>

<label>First in tab order:<input type="text" /></label>

<div tabindex="0">Tabbable due to tabindex.</div>

<div>Not tabbable: no tabindex.</div>

<label>Third in tab order:<input type="text" /></label>
```

```css interactive-example
p {
  font-style: italic;
  font-weight: bold;
}

div,
label {
  display: block;
  letter-spacing: 0.5px;
  margin-bottom: 1rem;
}

div:focus {
  font-weight: bold;
}
```

It accepts an integer as a value, with different results depending on the integer's value:

> [!NOTE]
> If an HTML element renders and has `tabindex` attribute with any valid integer value, the element can be focused with JavaScript (by calling the [`focus()`](../web-api/Web-API-HTMLElement-focus--c4cbbd2780.md) method) or visually by clicking with the mouse. The particular `tabindex` value controls whether the element is `tabbable` (i.e., reachable via sequential keyboard navigation, usually with the <kbd>Tab</kbd> key).

- A _negative value_ (the exact negative value doesn't actually matter, usually `tabindex="-1"`) means that the element is not reachable via sequential keyboard navigation.

  > [!NOTE]
  > `tabindex="-1"` may be useful for elements that should not be navigated to directly using the <kbd>Tab</kbd> key, but need to have keyboard focus set to them. Examples include an off-screen modal window that should be focused when it comes into view, or a form submission error message that should be immediately focused when an errant form is submitted.

- `tabindex="0"` means that the element should be focusable in sequential keyboard navigation, after any positive `tabindex` values. The focus navigation order of these elements is defined by their order in the document source.
- A _positive value_ means the element should be focusable in sequential keyboard navigation, with its order defined by the value of the number. That is, `tabindex="4"` is focused before `tabindex="5"` and `tabindex="0"`, but after `tabindex="3"`. If multiple elements share the same positive `tabindex` value, their order relative to each other follows their position in the document source. The maximum value for `tabindex` is 32767.
- If the `tabindex` attribute is included with no value set, whether the element is focusable is determined by the user agent.

  > [!WARNING]
  > You are recommended to only use `0` and `-1` as `tabindex` values. Avoid using `tabindex` values greater than `0` and CSS properties that can change the order of focusable HTML elements ([Ordering flex items](../web-css/Web-CSS-Guides-Flexible_box_layout-Ordering_items--0bbc13d99e.md)). Doing so makes it difficult for people who rely on using keyboard for navigation or assistive technology to navigate and operate page content. Instead, write the document with the elements in a logical sequence.

Some focusable HTML elements have a default `tabindex` value of `0` set under the hood by the [user agent](../glossary/Glossary-User_agent--946b146bb9.md). These elements are an [a](Web-HTML-Reference-Elements-a--07936cb586.md) or [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) with `href` attribute, [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame) *[deprecated]*, [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), and SVG [a](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md) element, or a [summary](Web-HTML-Reference-Elements-summary--cd700ab5a7.md) element that provides summary for a [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md) element. Developers shouldn't add the `tabindex` attribute to these elements unless it changes the default behavior (for example, including a negative value will remove the element from the focus navigation order).

> [!WARNING]
> The tabindex attribute must not be used on the [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element.

## Accessibility concerns

Avoid using the `tabindex` attribute in conjunction with non-[interactive content](Web-HTML-Guides-Content_categories--d5aed06c6f.md) to make something intended to be interactive focusable by keyboard input. An example of this would be using a [div](Web-HTML-Reference-Elements-div--54711d13fa.md) element to describe a button, instead of the [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element.

Interactive components authored using non-interactive elements are not listed in the [accessibility tree](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md). This prevents assistive technology from being able to navigate to and manipulate those components. The content should be semantically described using interactive elements ([a](Web-HTML-Reference-Elements-a--07936cb586.md), [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), etc.) instead. These elements have built-in roles and states that communicate status to the accessibility that would otherwise have to be managed by [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md).

- [Using the tabindex attribute | Vispero](https://vispero.com/resources/using-the-tabindex-attribute/)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/tabindex)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/tabindex)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md)
- [HTMLElement.tabIndex](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/tabIndex) that reflects this attribute
- Accessibility problems with `tabindex`: see [Don't Use Tabindex Greater than 0](https://adrianroselli.com/2014/11/dont-use-tabindex-greater-than-0.html) by Adrian Roselli
- [Reading order](https://developer.mozilla.org/en-US/docs/Glossary/Reading%20order)
