---
title: MDN — `height` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/height
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 75ddd40388372956751c738537fed6cb087d30ea29263eda7da4d66b5be09780
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 419
---

# MDN — `height` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/height) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/height/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/height/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.height`

## Reference text

The **`height`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the height of an element. By default, the property defines the height of the [content area](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md). If [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md) is set to `border-box`, however, it instead determines the height of the [border area](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md).

[MDN InteractiveExample — CSS Demo: height](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/height)

```css interactive-example-choice
height: 150px;
```

```css interactive-example-choice
height: 6em;
```

```css interactive-example-choice
height: 75%;
```

```css interactive-example-choice
height: auto;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    This is a box where you can change the height.
  </div>
</section>
```

```css interactive-example
#example-element {
  display: flex;
  flex-direction: column;
  background-color: #5b6dcd;
  justify-content: center;
  color: white;
}
```

The [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md) and [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md) properties override `height`.

> [!NOTE]
> As a geometric property, `height` also applies to the [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md), [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md), [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md), and [foreignObject](../web-svg/Web-SVG-Reference-Element-foreignObject--fac76a5834.md) SVG elements, with `auto` resolving to `0` and percent values being relative to the SVG viewport height for `<rect>`. The CSS `height` property value overrides any SVG [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute value set on the SVG element.

## Syntax

```css
/* <length> values */
height: 120px;
height: 10em;
height: 100vh;
height: anchor-size(height);
height: anchor-size(--my-anchor self-block, 250px);
height: clamp(200px, anchor-size(width));

/* <percentage> value */
height: 75%;

/* Keyword values */
height: max-content;
height: min-content;
height: fit-content;
height: fit-content(20em);
height: auto;
height: stretch;

/* Global values */
height: inherit;
height: initial;
height: revert;
height: revert-layer;
height: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Defines the height as a distance value.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Defines the height as a percentage of the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)'s height.
- `auto`
  - : The browser will calculate and select a height for the specified element.
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)
  - : The intrinsic preferred height.
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content)
  - : The intrinsic minimum height.
- [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md)
  - : Use the available space, but not more than [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/max-content), i.e., `min(max-content, max(min-content, stretch))`.
- [`fit-content(<length-percentage>)`](Web-CSS-Reference-Values-fit-content_function--14d7c2dd14.md)
  - : Uses the fit-content formula with the available space replaced by the specified argument, i.e., `min(max-content, max(min-content, <length-percentage>))`.
- `stretch`
  - : Sets the height of the element's [margin box](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) to the height of its [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). It attempts to make the margin box fill the available space in the containing block, so in a way behaving similar to `100%` but applying the resulting size to the margin box rather than the box determined by [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md).

## Accessibility

Ensure that elements set with a `height` aren't truncated and/or don't obscure other content when the page is zoomed to increase text size.

- [MDN Understanding WCAG, Guideline 1.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.4 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-scale.html)

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/height)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/height)

## Examples

### Setting height using pixels and percentages

#### HTML

```html
<div id="taller">I'm 50 pixels tall.</div>
<div id="shorter">I'm 25 pixels tall.</div>
<div id="parent">
  <div id="child">I'm half the height of my parent.</div>
</div>
```

#### CSS

```css
div {
  width: 250px;
  margin-bottom: 5px;
  border: 2px solid blue;
}

#taller {
  height: 50px;
}

#shorter {
  height: 25px;
}

#parent {
  height: 100px;
}

#child {
  height: 50%;
  width: 75%;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/height)

### Stretch height to fill the containing block

#### HTML

```html
<div class="parent">
  <div class="child">text</div>
</div>

<div class="parent">
  <div class="child stretch">stretch</div>
</div>
```

#### CSS

```css hidden
@supports not (height: stretch) {
  body::before {
    content: "Your browser doesn't support the `stretch` value yet.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

```css
.parent {
  height: 150px;
  margin: 1rem;
  border: solid;
}

.child {
  margin: 1rem;
  background: #00999999;
}

.stretch {
  height: stretch;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/height)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/height)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/height)

## See also

- [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
- [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)
- [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md), [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
- [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size), [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)
- [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md)
- [clamp()](Web-CSS-Reference-Values-clamp--d7af24e866.md)
- [minmax()](Web-CSS-Reference-Values-minmax--532afaf700.md)
- SVG [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute
- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md)
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
