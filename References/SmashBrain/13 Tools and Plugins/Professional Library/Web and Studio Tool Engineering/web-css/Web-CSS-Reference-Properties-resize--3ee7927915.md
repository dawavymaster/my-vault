---
title: MDN — `resize` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/resize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 193e0b5c4f3cb2fde5d879de6c86e238a45127a84841857826e699cbf9cd5176
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — `resize` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`direction` CSS property](Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`writing-mode` CSS property](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [`<textarea>` HTML textarea element](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/resize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/resize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/resize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.resize`

## Reference text

The **`resize`** [CSS](Web-CSS--2f6ea8623d.md) property sets whether an element is resizable, and if so, in which directions.

[MDN InteractiveExample — CSS Demo: resize](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/resize)

```css interactive-example-choice
resize: both;
```

```css interactive-example-choice
resize: horizontal;
```

```css interactive-example-choice
resize: vertical;
```

```css interactive-example-choice
resize: none;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div id="example-element">Try resizing this element.</div>
</section>
```

```css interactive-example
#example-element {
  background: linear-gradient(135deg, cyan 0%, cyan 94%, white 95%);
  border: 3px solid #c5c5c5;
  overflow: auto;
  width: 250px;
  height: 250px;
  font-weight: bold;
  color: black;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 10px;
}
```

`resize` does not apply to the following:

- Inline elements
- Block elements for which the [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property is set to `visible` or `clip`

## Syntax

```css
/* Keyword values */
resize: none;
resize: both;
resize: horizontal;
resize: vertical;
resize: block;
resize: inline;

/* Global values */
resize: inherit;
resize: initial;
resize: revert;
resize: revert-layer;
resize: unset;
```

### Values

This property is specified as one of the following keyword values:

- `none`
  - : The element offers no user-controllable method for resizing it.
- `both`
  - : The element displays a mechanism for allowing the user to resize it, which may be resized both horizontally and vertically.
- `horizontal`
  - : The element displays a mechanism for allowing the user to resize it in the _horizontal_ direction.
- `vertical`
  - : The element displays a mechanism for allowing the user to resize it in the _vertical_ direction.
- `block`
  - : The element displays a mechanism for allowing the user to resize it in the _block_ direction (either horizontally or vertically, depending on the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) and [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) value).
- `inline`
  - : The element displays a mechanism for allowing the user to resize it in the _inline_ direction (either horizontally or vertically, depending on the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) and [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) value).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/resize)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/resize)

## Examples

### Disabling resizability of text areas

In many browsers, [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements are resizable by default. You may override this behavior with the `resize` property.

#### HTML

```html
<textarea>Type some text here.</textarea>
```

#### CSS

```css
textarea {
  resize: none; /* Disables resizability */
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/resize)

### Using resize with arbitrary elements

You can use the `resize` property to make any element resizable. In the example below, a resizable [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) contains a resizable paragraph ([p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element).

#### HTML

```html
<div class="resizable">
  <p class="resizable">
    This paragraph is resizable in all directions, because the CSS `resize`
    property is set to `both` on this element.
  </p>
</div>
```

#### CSS

```css
.resizable {
  resize: both;
  overflow: scroll;
  border: 1px solid black;
}

div {
  height: 300px;
  width: 300px;
}

p {
  height: 200px;
  width: 200px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/resize)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/resize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/resize)

## See also

- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
