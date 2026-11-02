---
title: MDN — `:state()` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:state
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ceea29b75f342c62ef061eeaa51a363a5c3876d5a79ca4273425344f686a0f0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 723
---

# MDN — `:state()` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md) · [CustomStateSet](../web-api/Web-API-CustomStateSet--c131601623.md) · [Using custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS shadow parts](Web-CSS-Guides-Shadow_parts--d695c26759.md) · [`::part()` CSS pseudo-element](Web-CSS-Reference-Selectors--part--625ff4ec86.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:state) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_state/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_state/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.state`

## Reference text

The **`:state()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) matches [custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md) that have the specified custom state.

## Syntax

```css-nolint
:state(<custom identifier>) {
  /* ... */
}
```

### Parameters

The `:state()` pseudo-class takes as its argument a custom identifier that represents the state of the custom element to match.

## Description

Elements can transition between states due to user interaction and other factors.
For instance, an element can be in the "hover" state when a user hovers over the element, or a link can be in the "visited" state after a user clicks on it.
Elements provided by browsers can be styled based on these states using CSS pseudo-classes such as [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) and [:visited](Web-CSS-Reference-Selectors--visited--df4170ec5a.md).
Similarly, [autonomous custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md) (custom elements that are not derived from built-in elements) can expose their states, allowing pages that use the elements to style them using the CSS `:state()` pseudo-class.

The states of a custom element are represented by string values.
These values are added to or removed from a [`CustomStateSet`](../web-api/Web-API-CustomStateSet--c131601623.md) object associated with the element.
The CSS `:state()` pseudo-class matches an element when the identifier, passed as an argument, is present in the `CustomStateSet` of the element.

The `:state()` pseudo-class can also be used to match custom states within the implementation of a custom element.
This is achieved by using `:state()` within the [`:host()`](Web-CSS-Reference-Selectors--host_function--5dbca43aaa.md) pseudo-class function, which matches a state only within the shadow DOM of the current custom element.

Additionally, the [`::part()`](Web-CSS-Reference-Selectors--part--625ff4ec86.md) pseudo-element followed by the `:state()` pseudo-class allows matching on the [shadow parts](Web-CSS-Guides-Shadow_parts--d695c26759.md) of a custom element that are in a particular state. (**Shadow parts** are parts of a custom element's shadow tree that are explicitly exposed to a containing page for styling purposes.)

## Examples

### Matching a custom state

This CSS shows how to change the border of the autonomous custom element `<labeled-checkbox>` to `red` when it is in the "checked" state.

```css
labeled-checkbox {
  border: dashed red;
}
labeled-checkbox:state(checked) {
  border: solid;
}
```

For a live example of this code in action, see the [Matching the custom state of a custom checkbox element](../web-api/Web-API-CustomStateSet--c131601623.md) example on the `CustomStateSet` page.

### Matching a custom state in a custom element's shadow DOM

This example shows how the `:state()` pseudo-class can be used within the [`:host()`](Web-CSS-Reference-Selectors--host_function--5dbca43aaa.md) pseudo-class function to match custom states within the implementation of a custom element.

The following CSS injects a gray `[x]` before the element when it is in the "checked" state.

```css
:host(:state(checked))::before {
  content: "[x]";
}
```

For a live example of this code in action, see the [Matching the custom state of a custom checkbox element](../web-api/Web-API-CustomStateSet--c131601623.md) example on the `CustomStateSet` page.

### Matching a custom state in a shadow part

This example shows how the `:state()` pseudo-class can be used to target the [shadow parts](Web-CSS-Guides-Shadow_parts--d695c26759.md) of a custom element.

Shadow parts are defined and named using the [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part) attribute.
For example, consider a custom element named `<question-box>` that uses a `<labeled-checkbox>` custom element as a shadow part named `checkbox`:

```js
shadowRoot.innerHTML = `<labeled-checkbox part='checkbox'>Yes</labeled-checkbox>`;
```

The CSS below shows how the [`::part()`](Web-CSS-Reference-Selectors--part--625ff4ec86.md) pseudo-element can be used to match against the `'checkbox'` shadow part.
It then shows how the `::part()` pseudo-element followed by the `:state()` pseudo-class can be used to match against the same part when it is in the `checked` state.

```css
question-box::part(checkbox) {
  color: red;
}

question-box::part(checkbox):state(checked) {
  color: green;
  outline: dashed 1px green;
}
```

For a live example of this code in action, see the [Matching a custom state in a shadow part of a custom element](../web-api/Web-API-CustomStateSet--c131601623.md) example on the `CustomStateSet` page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:state)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:state)

## See also

- [`CustomStateSet`](../web-api/Web-API-CustomStateSet--c131601623.md)
- [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
- [Learn: Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md)
- [Custom states and custom state pseudo-class CSS selectors](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md) in [Using custom elements](../web-api/Web-API-Web_components-Using_custom_elements--210be53cd4.md)
