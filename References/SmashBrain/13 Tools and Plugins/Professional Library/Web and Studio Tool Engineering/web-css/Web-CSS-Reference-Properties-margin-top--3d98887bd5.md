---
title: MDN — `margin-top` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-top
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82be358a5ba804868123eb6dc160ec52ec85a155c65542c142867fea3762bb06
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — `margin-top` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Replaced elements](../glossary/Glossary-Replaced_elements--12ddf41444.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-top) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/margin-top/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/margin-top/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.margin-top`

## Reference text

The **`margin-top`** [CSS](Web-CSS--2f6ea8623d.md) property sets the [margin area](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) on the top of an element. A positive value places it farther from its neighbors, while a negative value places it closer.

This property has no effect on _non-[replaced](../glossary/Glossary-Replaced_elements--12ddf41444.md)_ inline elements, such as [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) or [code](../web-html/Web-HTML-Reference-Elements-code--e62b37f4b3.md).

[MDN InteractiveExample — CSS Demo: margin-top](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-top)

```css interactive-example-choice
margin-top: 1em;
```

```css interactive-example-choice
margin-top: 10%;
```

```css interactive-example-choice
margin-top: 10px;
```

```css interactive-example-choice
margin-top: 0;
```

```html interactive-example
<section id="default-example">
  <div id="container">
    <div class="row"></div>
    <div class="row transition-all" id="example-element"></div>
    <div class="row"></div>
  </div>
</section>
```

```css interactive-example
#container {
  width: 300px;
  height: 200px;
  display: flex;
  align-content: flex-start;
  flex-direction: column;
  justify-content: flex-start;
}

.row {
  height: 33.33%;
  display: inline-block;
  border: solid #ce7777 10px;
  background-color: #2b3a55;
  flex-shrink: 0;
}

#example-element {
  border: solid 10px #ffbf00;
  background-color: #2b3a55;
}
```

## Syntax

```css
/* <length> values */
margin-top: 10px; /* An absolute length */
margin-top: 1em; /* relative to the text size */
margin-top: 5%; /* relative to the nearest block container's width */
margin-top: anchor-size(height);
margin-top: calc(anchor-size(--my-anchor self-inline, 25px) / 4);

/* Keyword value */
margin-top: auto;

/* Global values */
margin-top: inherit;
margin-top: initial;
margin-top: revert;
margin-top: revert-layer;
margin-top: unset;
```

The `margin-top` property is specified as the keyword `auto`, or a `<length>`, or a `<percentage>`. Its value can be positive, zero, or negative.

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : The size of the margin as a fixed value.
    - For _anchor-positioned elements_, the [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the associated _anchor element_'s width or height (see [Setting element margin based on anchor size](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)).

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : The size of the margin as a percentage, relative to the inline size (_width_ in a horizontal language, defined by [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)) of the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md).
- `auto`
  - : The browser selects a suitable value to use. See [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-top)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-top)

## Examples

### Setting positive and negative top margins

```css
.content {
  margin-top: 5%;
}
.side-box {
  margin-top: 10px;
}
.logo {
  margin-top: -5px;
}
#footer {
  margin-top: 1em;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-top)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin-top)

## See also

- [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md), [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md), and [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md)
- [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) shorthand
- [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start), [margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-end), [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start), and [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end)
- [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md) and [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md) shorthands
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
