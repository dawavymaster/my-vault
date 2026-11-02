---
title: MDN — `::part()` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::part
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39270a7dec0d9d6fe37b05dd95988b4bf08792b37f5576805883d4cbac50ab15
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 388
---

# MDN — `::part()` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS shadow parts](Web-CSS-Guides-Shadow_parts--d695c26759.md) · [`:state()` CSS pseudo-class](Web-CSS-Reference-Selectors--state--442a3a76b5.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) · [Pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::part) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_part/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_part/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.part`

## Reference text

The **`::part`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) represents any element within a [shadow tree](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) that has a matching [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part) attribute.

```css
custom-element::part(foo) {
  /* Styles to apply to the `foo` part */
}
```

## Description

The global [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part) attribute makes a shadow tree element visible to its parent DOM. The part names declared using the `part` attribute are used as the parameter of the `::part()` pseudo-element. In this way, you can apply CSS styles to elements in the shadow tree from outside of it.

Part names are similar to CSS classes: multiple elements can have the same part name, and a single element can have multiple part names. All part names used in `::part()` pseudo-element must be present in the `part` value declared on the shadow tree element but the order of the part names doesn't matter, i.e., the selectors `::part(tab active)` and `::part(active tab)` are the same.

The `::part()` pseudo-element is only visible to the parent DOM. This means that when a shadow tree is nested, the parts are not visible to any ancestors other than the direct parent. The [`exportparts`](../web-html/Web-HTML-Reference-Global_attributes-exportparts--2d868fc194.md) attribute solves this limitation by explicitly exporting already defined `part` names, making them globally stylable.

[Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) (such as `::part(label):hover`) can be appended to the `::part()` selector, but [structural pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) that match based on tree information, such as `:empty` and `:last-child`, cannot be appended.

Additional pseudo-elements, such as `::before`, can be appended to the `::part()` selector, but additional `::part()` element can't be appended. For example, `::part(confirm-button)::part(active)` never matches anything, i.e, it is not the same as `::part(confirm-button active)`. This is because doing so would expose more structural information than is intended.

## Syntax

```css
::part(<ident>+) {
  /* ... */
}
```

## Examples

### HTML

```html
<template id="tabbed-custom-element">
  <style>
    *,
    ::before,
    ::after {
      box-sizing: border-box;
      padding: 1rem;
    }
    :host {
      display: flex;
    }
  </style>
  <div part="tab active">Tab A</div>
  <div part="tab">Tab B</div>
  <div part="tab">Tab C</div>
</template>

<tabbed-custom-element></tabbed-custom-element>
```

### CSS

```css
tabbed-custom-element::part(tab) {
  color: blue;
  border-bottom: transparent solid 4px;
}

tabbed-custom-element::part(tab):hover {
  background-color: black;
  color: white;
}

tabbed-custom-element::part(tab active) {
  border-color: blue !important;
}
```

### JavaScript

```js
const template = document.querySelector("#tabbed-custom-element");
globalThis.customElements.define(
  template.id,
  class extends HTMLElement {
    constructor() {
      super().attachShadow({ mode: "open" }).append(template.content);
    }
  },
);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::part)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::part)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::part)

## See also

- [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part) attribute
- [:state()](Web-CSS-Reference-Selectors--state--442a3a76b5.md) pseudo-class function
- [`exportparts`](../web-html/Web-HTML-Reference-Global_attributes-exportparts--2d868fc194.md) attribute
- [CSS shadow parts](Web-CSS-Guides-Shadow_parts--d695c26759.md) module
