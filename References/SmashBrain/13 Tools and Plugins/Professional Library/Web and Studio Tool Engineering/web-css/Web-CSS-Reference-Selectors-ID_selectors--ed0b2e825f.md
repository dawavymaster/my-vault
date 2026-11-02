---
title: MDN — ID selectors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/ID_selectors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ecedee7d11745dd356497cdb886dae13e274e5e88d236cb467da8fb1da7b8b08
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — ID selectors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) · [Attribute selectors](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) · [`<ident>` CSS type](Web-CSS-Reference-Values-ident--c6a2a30b4d.md) · [`id` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/ID_selectors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/id_selectors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/id_selectors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-selector`
- browser-compat: `css.selectors.id`

## Reference text

The CSS **ID selector** matches an element based on the value of the element's [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute. In order for the element to be selected, its `id` attribute must match exactly the value given in the selector.

```css
/* The element with id="demo" */
#demo {
  border: red 2px solid;
}
```

## Syntax

```css
#id_value {
  /* … */
}
```

Note that syntactically (but not specificity-wise), this is equivalent to the following [attribute selector](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md):

```css
[id="id_value"] {
  /* … */
}
```

The `id_value` value must be a valid [CSS identifier](Web-CSS-Reference-Values-ident--c6a2a30b4d.md). HTML `id` attributes which are not valid CSS identifiers must be [escaped](Web-CSS-Reference-Values-ident--c6a2a30b4d.md) before they can be used in ID selectors.

## Examples

### Valid ID selectors

#### HTML

```html
<p id="blue">This paragraph has a blue background.</p>
<p>This is just a regular paragraph.</p>
```

```html
<!-- The next two paragraphs have id attributes
that contain characters which must be escaped in CSS -->

<p id="item?one">This paragraph has a pink background.</p>
<p id="123item">This paragraph has a yellow background.</p>
```

#### CSS

```css
#blue {
  background-color: skyblue;
}
```

```css
/* In the next two rules, the id attributes must be escaped */

#item\?one {
  background-color: pink;
}

#\00003123item {
  background-color: yellow;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/ID_selectors)

### Invalid ID selectors

The ID selectors in the following rules are not valid CSS identifiers, and will be ignored.

```css example-bad
#item?one {
  background-color: green;
}

#123item {
  background-color: green;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/ID_selectors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/ID_selectors)

## See also

- [CSS Selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md)
- [Learn CSS: Basic selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md)
