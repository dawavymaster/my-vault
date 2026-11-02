---
title: MDN — `width` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2fdb1f7a8dc9bfd7ee0b3fa9ed7fba81f16da4649750a8916539060cc345bb8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1084
---

# MDN — `width` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.width`

## Reference text

The **`width`** [CSS](Web-CSS--2f6ea8623d.md) property sets an element's width. By default, it sets the width of the [content area](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md), but if [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md) is set to `border-box`, it sets the width of the [border area](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md).

[MDN InteractiveExample — CSS Demo: width](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

```css interactive-example-choice
width: 150px;
```

```css interactive-example-choice
width: 20em;
```

```css interactive-example-choice
width: 75%;
```

```css interactive-example-choice
width: auto;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    This is a box where you can change the width.
  </div>
</section>
```

```css interactive-example
#example-element {
  display: flex;
  flex-direction: column;
  background-color: #5b6dcd;
  height: 80%;
  justify-content: center;
  color: white;
}
```

The specified value of `width` applies to the content area so long as its value remains within the values defined by [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md) and [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md).

- If the value for `width` is less than the value for `min-width`, then `min-width` overrides `width`.
- If the value for `width` is greater than the value for `max-width`, then `max-width` overrides `width`.

> [!NOTE]
> As a geometric property, `width` also applies to the [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md), [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md), [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md), and [foreignObject](../web-svg/Web-SVG-Reference-Element-foreignObject--fac76a5834.md) SVG elements, with `auto` resolving to `100%` for `<svg>` and `0` for other elements, and percent values being relative to the SVG viewport width for `<rect>`. The CSS `width` property value overrides any SVG [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute value set on the SVG element.

## Syntax

```css
/* <length> values */
width: 300px;
width: 25em;

/* <percentage> value */
width: 75%;

/* Keyword values */
width: max-content;
width: min-content;
width: fit-content;
width: auto;
width: stretch;

/* function values */
width: fit-content(20em);
width: anchor-size(width);
width: anchor-size(--my-anchor inline, 120%);
width: calc-size(max-content, size / 2);

/* Global values */
width: inherit;
width: initial;
width: revert;
width: revert-layer;
width: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Defines the width as a distance value.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Defines the width as a percentage of the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)'s width.
- `auto`
  - : The browser will calculate and select a width for the specified element.
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)
  - : The intrinsic preferred width.
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content)
  - : The intrinsic minimum width.
- [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md)
  - : Use the available space, but not more than [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/max-content), i.e., `min(max-content, max(min-content, stretch))`.
- [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md)
  - : Sets the width relative to a dimension of an anchor element. When defining the `width` of an anchor-positioned element, the first parameter defaults to the associated anchor's width. If applied to a non-anchor-positioned element, it sets the width to the fallback value. If no fallback is defined, the declaration is ignored.
- [calc-size()](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md)
  - : Sets the width to a modified intrinsic size.
- [`fit-content(<length-percentage>)`](Web-CSS-Reference-Values-fit-content_function--14d7c2dd14.md)
  - : Uses the fit-content formula with the available space replaced by the specified argument, clamping the width according to the formula `min(maximum size, max(minimum size, <length-percentage>))`.
- `stretch`
  - : Sets the width of the element's [margin box](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) to the width of its [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). It attempts to make the margin box fill the available space in the containing block, so in a way behaving similar to `100%` but applying the resulting size to the margin box rather than the box determined by [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md).

## Accessibility

Ensure that elements set with a `width` aren't truncated and/or don't obscure other content when the page is zoomed to increase text size.

- [MDN Understanding WCAG, Guideline 1.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.4 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-scale.html)

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

## Examples

### Default width

This example demonstrates basic usage and the default `auto` value.

#### HTML

We include two paragraphs; one with a class name.

```html
<p>The MDN community writes really great documentation.</p>
<p class="has-width">The MDN community writes really great documentation.</p>
```

#### CSS

We make all paragraphs have a gold background, explicitly setting the second paragraph's `width` to `auto`.

```css
p {
  background: gold;
}
p.has-width {
  width: auto;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

As `width` defaults to `auto`, both paragraphs are the same width.

### Using length units

This example demonstrates length width values.

#### HTML

We include two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements with some text.

```html
<div class="px_length">Width measured in px</div>
<div class="em_length">Width measured in em</div>
```

#### CSS

The `px_length` element is set to `200px` while the `em_length` element is set to be `20em` wide. Both elements also have different [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color), and [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) values to enable differentiating between the two when rendered.

```css
.px_length {
  width: 200px;

  background-color: red;
  color: white;
  border: 1px solid black;
}

.em_length {
  width: 20em;

  background-color: white;
  color: red;
  border: 1px solid black;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

The `px_length` element will always be 200px wide. The rendered width of the `em_length` element depends on the font size.

### Using percentages

This example demonstrates using percentage values.

#### HTML

We include one [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element with some text.

```html
<div class="percent">Width in percentage</div>
```

#### CSS

We set the `width` of the element to be `20%` of the width of its parent container.

```css
.percent {
  width: 20%;

  background-color: silver;
  border: 1px solid red;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

### Using intrinsic sizes

This example compares `max-content` and `min-content`, and introduces `calc-size`.

#### HTML

We include three paragraphs with the same content; just their class names differ.

```html
<p class="max-green">The MDN community writes really great documentation.</p>
<p class="min-blue">The MDN community writes really great documentation.</p>
<p class="min-pink">The MDN community writes really great documentation.</p>
```

#### CSS

We set one paragraph's `width` to `max-content`, the second to `min-content`, and the third to be twice the size of the `min-content` by using the `calc-size()` function. Each is given a different [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) and [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md) to enable differentiating between the two.

```css
p.max-green {
  width: max-content;

  background-color: lightgreen;
  border-style: dotted;
}

p.min-blue {
  width: min-content;

  background-color: lightblue;
  border-style: dashed;
}

p.min-pink {
  width: calc-size(min-content, size * 2);

  background-color: pink;
  border-style: solid;
}
```

```css hidden
@supports not (width: calc-size(min-content, size * 2)) {
  body::before {
    content: "Your browser doesn't support the calc-size() function yet.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

The `max-content` example is as wide as the text. The `min-content` example is as wide as the widest word. The `calc-size()` example is set to be twice as wide as the `min-content`.

### Using the stretch keyword

This example demonstrates the `stretch` value within a [flex](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) container.

#### HTML

We include a parent container with two child elements.

```html
<div class="parent">
  <div class="child">text</div>
  <div class="child stretch">stretch</div>
</div>
```

#### CSS

We use the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property to make the parent a flex container, and set the second child's `width` the `stretch`.

```css
.parent {
  border: solid;
  margin: 1rem;
  display: flex;
}

.child {
  background: #00999999;
  margin: 1rem;
}

.stretch {
  width: stretch;
}
```

```css hidden
@supports not (width: stretch) {
  body::before {
    content: "Your browser doesn't support the stretch value yet.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

By default, flex items are as wide as their content. The `stretch` value makes the element as wide as the available space allows, with the element's margin box otherwise clamped to the width of its containing block.

### Using the anchor-size() function

This example demonstrates using the `anchor-size()` function to define the width of an anchor-positioned element; we defined its width as a multiple of its anchor's height.

#### HTML

We specify two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements: one `anchor` element and one `infobox` element that we'll position relative to the anchor.

```html
<div class="anchor">⚓︎</div>

<div class="infobox">
  <p>Infobox.</p>
</div>
```

#### CSS

We declare the `anchor` `<div>` as an anchor element by giving it an [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md). The positioned element has its [position](Web-CSS-Reference-Properties-position--eb23718820.md) property set to `absolute`, and is associated with the anchor element via its [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property. We also set absolute [height](Web-CSS-Reference-Properties-height--40f535d07f.md) and `width` dimensions on the anchor and define the width of the anchor-positioned element to be the width of the anchor using the `anchor-size()` function as the value of the `width` property. As a bonus, we also use the `anchor-size()` function to define the infobox's [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) position, making the gap between the anchor and the infobox one quarter of the height of the anchor.

```css hidden
.anchor {
  anchor-name: --my-anchor;
  width: 120px;
  height: 60px;

  font-size: 2rem;
  background-color: lightpink;
  text-align: center;
  align-content: center;
  outline: 1px solid black;
}

.infobox {
  position-anchor: --my-anchor;
  position: absolute;
  position-area: right;
  width: anchor-size(width);

  left: calc( anchor-size(height) / 4 )

  align-content: center;
  color: darkblue;
  background-color: azure;
  outline: 1px solid #dddddd;
}
```

```css hidden
body {
  padding: 5em;
}

@supports not (width: anchor-size(width)) {
  body::before {
    content: "Your browser doesn't support the anchor-size() function value.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

Note how the infobox's width is always the same as the anchor element's width.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)

## See also

- [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)
- [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md), [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
- [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size), [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)
- SVG [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute
- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) guide
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
