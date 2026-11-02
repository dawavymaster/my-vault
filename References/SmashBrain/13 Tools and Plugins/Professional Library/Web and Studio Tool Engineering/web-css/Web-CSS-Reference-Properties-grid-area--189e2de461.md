---
title: MDN — `grid-area` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-area
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c487d175de098e796e70f66b2316c4565ff8fbba3940b81e6f53b9a636c3b7dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 536
---

# MDN — `grid-area` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grid](../glossary/Glossary-Grid--04d3072cad.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [Grid template areas](Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md) · [`grid-column` CSS property](Web-CSS-Reference-Properties-grid-column--82eff410d2.md) · [`grid-column-end` CSS property](Web-CSS-Reference-Properties-grid-column-end--14733aaa87.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-area) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/grid-area/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/grid-area/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.grid-area`

## Reference text

The **`grid-area`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property specifies a grid item's size and location within a [grid](../glossary/Glossary-Grid--04d3072cad.md) by contributing a line, a span, or nothing (automatic) to its grid placement, thereby specifying the edges of its [grid area](https://developer.mozilla.org/en-US/docs/Glossary/grid%20areas).

[MDN InteractiveExample — CSS Demo: grid-area](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-area)

```css interactive-example-choice
grid-area: a;
```

```css interactive-example-choice
grid-area: b;
```

```css interactive-example-choice
grid-area: c;
```

```css interactive-example-choice
grid-area: 2 / 1 / 2 / 4;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="example-container">
    <div class="transition-all" id="example-element">Example</div>
  </div>
</section>
```

```css interactive-example
.example-container {
  border: 1px solid #c5c5c5;
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  grid-template-rows: repeat(3, minmax(40px, auto));
  grid-template-areas:
    "a a a"
    "b c c"
    "b c c";
  grid-gap: 10px;
  width: 200px;
}

.example-container > div {
  background-color: rgb(0 0 255 / 0.2);
  border: 3px solid blue;
}

#example-element {
  background-color: rgb(255 0 200 / 0.2);
  border: 3px solid rebeccapurple;
}
```

If four `<grid-line>` values are specified, `grid-row-start` is set to the first value, `grid-column-start` is set to the second value, `grid-row-end` is set to the third value, and `grid-column-end` is set to the fourth value.

When `grid-column-end` is omitted, if `grid-column-start` is a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md), `grid-column-end` is set to that `<custom-ident>`; otherwise, it is set to `auto`.

When `grid-row-end` is omitted, if `grid-row-start` is a `<custom-ident>`, `grid-row-end` is set to that `<custom-ident>`; otherwise, it is set to `auto`.

When `grid-column-start` is omitted, if `grid-row-start` is a `<custom-ident>`, all four longhands are set to that value. Otherwise, it is set to `auto`.

The `grid-area` property can also be set to a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) which acts as a name for the area, which can then be placed using [grid-template-areas](Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md).

## Constituent properties

This property is a shorthand for the following CSS properties:

- [grid-row-start](Web-CSS-Reference-Properties-grid-row-start--c1cf39fa51.md)
- [grid-column-start](Web-CSS-Reference-Properties-grid-column-start--45b1abf320.md)
- [grid-row-end](Web-CSS-Reference-Properties-grid-row-end--46fc20b11e.md)
- [grid-column-end](Web-CSS-Reference-Properties-grid-column-end--14733aaa87.md)

## Syntax

```css
/* Keyword values */
grid-area: auto;
grid-area: auto / auto;
grid-area: auto / auto / auto;
grid-area: auto / auto / auto / auto;

/* <custom-ident> values */
grid-area: some-grid-area;
grid-area: some-grid-area / another-grid-area;

/* <integer> && <custom-ident>? values */
grid-area: 4 some-grid-area;
grid-area: 4 some-grid-area / 2 another-grid-area;

/* span && [ <integer> || <custom-ident> ] values */
grid-area: span 3;
grid-area: span 3 / span some-grid-area;
grid-area: 2 span / another-grid-area span;

/* Global values */
grid-area: inherit;
grid-area: initial;
grid-area: revert;
grid-area: revert-layer;
grid-area: unset;
```

### Values

- `auto`
  - : Is a keyword indicating that the property contributes nothing to the grid item's placement, indicating auto-placement or a default span of `1`.
- `<custom-ident>`
  - : If there is a named line with the name `<custom-ident>-start` or `<custom-ident>-end`, it contributes the first such line to the grid item's placement.

    > [!NOTE]
    > Named grid areas automatically generate implicit named lines of this form, so specifying `grid-area: foo;` will choose the start/end edge of that named grid area (unless another line named `foo-start`/`foo-end` was explicitly specified before it).

    Otherwise, this is treated as if the integer `1` had been specified along with the `<custom-ident>`.

- `<integer> && <custom-ident>?`
  - : Contributes the n-th grid line to the grid item's placement. If a negative integer is given, it instead counts in reverse, starting from the end edge of the explicit grid.

    If a name is given as a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md), only lines with that name are counted. If not enough lines with that name exist, all implicit grid lines are assumed to have that name for the purpose of finding this position.

    An [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md) value of `0` is invalid.

- `span && [ <integer> || <custom-ident> ]`
  - : Contributes a grid span to the grid item's placement such that the corresponding edge of the grid item's grid area is _n_ lines from the opposite edge.

    If a name is given as a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md), only lines with that name are counted. If not enough lines with that name exist, all implicit grid lines on the side of the explicit grid corresponding to the search direction are assumed to have that name for the purpose of counting this span.

    If the [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md) is omitted, it defaults to `1`. Negative integers or 0 are invalid.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-area)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-area)

## Examples

### Setting grid areas

#### HTML

```html
<div id="grid">
  <div id="item1"></div>
  <div id="item2"></div>
  <div id="item3"></div>
</div>
```

#### CSS

```css
#grid {
  display: grid;
  height: 100px;
  grid-template: repeat(4, 1fr) / 50px 100px;
}

#item1 {
  background-color: lime;
  grid-area: 2 / 2 / auto / span 3;
}

#item2 {
  background-color: yellow;
}

#item3 {
  background-color: blue;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-area)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-area)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-area)

## See also

- [grid-row](Web-CSS-Reference-Properties-grid-row--9323df9494.md)
- [grid-row-start](Web-CSS-Reference-Properties-grid-row-start--c1cf39fa51.md)
- [grid-row-end](Web-CSS-Reference-Properties-grid-row-end--46fc20b11e.md)
- [grid-column](Web-CSS-Reference-Properties-grid-column--82eff410d2.md)
- [grid-column-start](Web-CSS-Reference-Properties-grid-column-start--45b1abf320.md)
- [grid-column-end](Web-CSS-Reference-Properties-grid-column-end--14733aaa87.md)
- [grid-template-areas](Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md)
- [Grid template areas](Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md)
- Video: [Grid template areas](https://gridbyexample.com/video/grid-template-areas/)
