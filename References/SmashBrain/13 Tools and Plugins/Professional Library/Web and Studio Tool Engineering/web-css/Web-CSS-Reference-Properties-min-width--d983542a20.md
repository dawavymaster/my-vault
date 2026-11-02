---
title: MDN — `min-width` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/min-width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e3a9adf860916ea7787a47d6a923c6c87b71bc57c18ba0c1ebf16f94b8682580
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 410
---

# MDN — `min-width` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/min-width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/min-width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/min-width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.min-width`

## Reference text

The **`min-width`** [CSS](Web-CSS--2f6ea8623d.md) property sets the minimum width of an element. It prevents the [used value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) property from becoming smaller than the value specified for `min-width`.

The element's width is set to the value of `min-width` whenever `min-width` is larger than [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md) or [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md).

[MDN InteractiveExample — CSS Demo: min-width](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/min-width)

```css interactive-example-choice
min-width: 150px;
```

```css interactive-example-choice
min-width: 20em;
```

```css interactive-example-choice
min-width: 75%;
```

```css interactive-example-choice
min-width: 40ch;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    Change the minimum width.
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

## Syntax

```css
/* <length> value */
min-width: 3.5em;
min-width: anchor-size(width);
min-width: anchor-size(--my-anchor self-inline, 200%);

/* <percentage> value */
min-width: 10%;

/* Keyword values */
min-width: max-content;
min-width: min-content;
min-width: fit-content;
min-width: fit-content(20em);
min-width: stretch;

/* Global values */
min-width: inherit;
min-width: initial;
min-width: revert;
min-width: revert-layer;
min-width: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Defines the `min-width` as an absolute value.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Defines the `min-width` as a percentage of the containing block's width.
- `auto`
  - : The default value. The source of the automatic value for the specified element depends on its display value. For block boxes, inline boxes, inline blocks, and all table layout boxes `auto` resolves to `0`.

    For [flex items](https://developer.mozilla.org/en-US/docs/Glossary/Flex_Item) and grid items, the minimum width value is either the specified suggested size, such as the value of the `width` property, the transferred size, calculated if the element has an `aspect-ratio` set and the height is a definite size, otherwise, the `min-content` size is used. If the flex or grid item is a [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container), or if a grid item spans more than one flexible column track, the automatic minimum size is `0`.

- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)
  - : The intrinsic preferred `min-width`.
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content)
  - : The intrinsic minimum `min-width`.
- [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md)
  - : Use the available space, but not more than [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content), i.e., `min(max-content, max(min-content, stretch))`.
- [`fit-content(<length-percentage>)`](Web-CSS-Reference-Values-fit-content_function--14d7c2dd14.md)
  - : Uses the `fit-content` formula with the available space replaced by the specified argument, i.e., `min(max-content, max(min-content, argument))`.
- `stretch`
  - : Limits the minimum width of the element's [margin box](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) to the width of its [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). It attempts to make the margin box fill the available space in the containing block, so in a way behaving similar to `100%` but applying the resulting size to the margin box rather than the box determined by [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md).

    > [!NOTE]
    > To check aliases used by browsers for the `stretch` value and its implementation status, see the [Browser compatibility](#browser_compatibility) section.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/min-width)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/min-width)

## Examples

### Setting minimum element width

```css
table {
  min-width: 75%;
}

form {
  min-width: 0;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/min-width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/min-width)

## See also

- [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
- [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
- [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size)
- [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size)
- [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)
- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) guide
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
