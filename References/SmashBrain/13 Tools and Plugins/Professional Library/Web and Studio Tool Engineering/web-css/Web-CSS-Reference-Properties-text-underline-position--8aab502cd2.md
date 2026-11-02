---
title: MDN — `text-underline-position` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-underline-position
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34804a1af467876a7c76c5b471904a05773d2186a724710d02448ad81ae6fbe6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 358
---

# MDN — `text-underline-position` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Baseline (typography)](../glossary/Glossary-Baseline-Typography--f6d79697b0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`text-decoration` CSS property](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) · [`text-decoration-color` CSS property](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md) · [`text-decoration-line` CSS property](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) · [`text-decoration-style` CSS property](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-underline-position) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-underline-position/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-underline-position/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.text-underline-position`

## Reference text

The **`text-underline-position`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the position of the underline which is set using the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property's `underline` value.

[MDN InteractiveExample — CSS Demo: text-underline-position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-underline-position)

```css interactive-example-choice
text-underline-position: auto;
```

```css interactive-example-choice
text-underline-position: under;
```

```html interactive-example
<section id="default-example">
  <p>
    <span class="transition-all" id="example-element"
      >C<sub>8</sub>H<sub>10</sub>N<sub>4</sub>O<sub>2</sub></span
    >
    is the chemical formula for caffeine.
  </p>
</section>
```

```css interactive-example
p {
  font: 1.5em sans-serif;
}

#example-element {
  text-decoration-line: underline;
}
```

## Syntax

```css
/* Single keyword */
text-underline-position: auto;
text-underline-position: under;
text-underline-position: left;
text-underline-position: right;

/* Multiple keywords */
text-underline-position: under left;
text-underline-position: right under;

/* Global values */
text-underline-position: inherit;
text-underline-position: initial;
text-underline-position: revert;
text-underline-position: revert-layer;
text-underline-position: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : The [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) uses its own algorithm to place the line at or under the [alphabetic baseline](../glossary/Glossary-Baseline-Typography--f6d79697b0.md).
- `from-font`
  - : If the font file includes information about a preferred position, use that value. If the font file doesn't include this information, behave as if `auto` was set, with the browser choosing an appropriate position.
- `under`
  - : Forces the line to be set below the alphabetic baseline, at a position where it won't cross any descenders. This is useful for ensuring legibility with chemical and mathematical formulas, which make a large use of subscripts.
- `left`
  - : In vertical writing-modes, this keyword forces the line to be placed on the _left_ side of the text. In horizontal writing-modes, it is a synonym of `auto`.
- `right`
  - : In vertical writing-modes, this keyword forces the line to be placed on the _right_ side of the text. In horizontal writing-modes, it is a synonym of `auto`.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-underline-position)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-underline-position)

## Examples

### A basic example

We create two example paragraphs:

```html
<p class="horizontal">
  Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam consectetur ac
  turpis vel laoreet. Nullam volutpat pharetra lorem, sit amet feugiat tortor
  volutpat quis. Nam eget sodales quam. Aliquam accumsan tellus ac erat posuere.
</p>

<p class="vertical">
  Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam consectetur ac
  turpis vel laoreet. Nullam volutpat pharetra lorem, sit amet feugiat tortor
  volutpat quis. Nam eget sodales quam. Aliquam accumsan tellus ac erat posuere.
</p>
```

Our CSS looks like this:

```css
p {
  font-size: 1.5rem;
  text-transform: capitalize;
  text-decoration: underline;
  text-decoration-thickness: 2px;
}

.horizontal {
  text-underline-position: under;
}

.vertical {
  writing-mode: vertical-rl;
  text-underline-position: left;
}
```

In this example we set both the paragraphs to have a thick underline. In the horizontal text we use `text-underline-position: under;` to put the underline below all the descenders.

In the text with a vertical [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) set, we can then use values of `left` or `right` to make the underline appear on the left or right of the text as required.

The live example looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-underline-position)

### Setting text-underline-position globally

Because the `text-underline-position` property inherits and is not reset by the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) shorthand property, it may be appropriate to set its value at a global level. For example, the `under` value may be appropriate for a document with lots of chemical and mathematical formulas, which make a large use of subscripts.

```css
:root {
  text-underline-position: under;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-underline-position)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-underline-position)

## See also

- The [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property is a shorthand for setting most text-decoration properties, including [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md), [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), and [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md). However, it does not set `text-underline-position`.
