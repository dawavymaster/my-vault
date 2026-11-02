---
title: MDN — `text-decoration-line` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-line
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4196e46dfde61fa5bebc6b20e882f0980f788cb7706df60523279159af46b9d5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 306
---

# MDN — `text-decoration-line` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`text-decoration` CSS property](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) · [`text-decoration-color` CSS property](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md) · [`text-decoration-style` CSS property](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md) · [`text-decoration-thickness` CSS property](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-line) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-decoration-line/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-decoration-line/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.text-decoration-line`

## Reference text

The **`text-decoration-line`** [CSS](Web-CSS--2f6ea8623d.md) property sets the kind of decoration that is used on text in an element, such as an underline or overline.

When setting multiple line-decoration properties at once, it may be more convenient to use the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) shorthand property instead.

[MDN InteractiveExample — CSS Demo: text-decoration-line](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-line)

```css interactive-example-choice
text-decoration-line: none;
```

```css interactive-example-choice
text-decoration-line: underline;
```

```css interactive-example-choice
text-decoration-line: overline;
```

```css interactive-example-choice
text-decoration-line: line-through;
```

```css interactive-example-choice
text-decoration-line: grammar-error;
```

```css interactive-example-choice
text-decoration-line: spelling-error;
```

```css interactive-example-choice
text-decoration-line: underline overline;
```

```css interactive-example-choice
text-decoration-line: underline line-through;
```

```html interactive-example
<section id="default-example">
  <p>
    I'd far rather be
    <span class="transition-all" id="example-element">happy than right</span>
    any day.
  </p>
</section>
```

```css interactive-example
p {
  font: 1.5em sans-serif;
}
```

## Syntax

```css
/* Single keyword */
text-decoration-line: none;
text-decoration-line: underline;
text-decoration-line: overline;
text-decoration-line: line-through;
text-decoration-line: blink;
text-decoration-line: spelling-error;
text-decoration-line: grammar-error;

/* Multiple keywords */
text-decoration-line: underline overline; /* Two decoration lines */
text-decoration-line: overline underline line-through; /* Multiple decoration lines */

/* Global values */
text-decoration-line: inherit;
text-decoration-line: initial;
text-decoration-line: revert;
text-decoration-line: revert-layer;
text-decoration-line: unset;
```

### Values

This property is specified either as `none` or a space-separated list of keyword values chosen from the list below:

- `none`
  - : Produces no text decoration.
- `underline`
  - : Each line of text has a decorative line beneath it.
- `overline`
  - : Each line of text has a decorative line above it.
- `line-through`
  - : Each line of text has a decorative line going through its middle.
- `blink`
  - : The text blinks (alternates between visible and invisible). Conforming user agents may not blink the text. This value is **deprecated** in favor of [CSS animations](Web-CSS-Reference-Properties-animation--7e44d06d6b.md).
- `spelling-error`
  - : Each line of text uses the user agents' method of highlighting spelling mistakes, which is a dotted red line in most browsers.
- `grammar-error`
  - : Each line of text uses the user agents' method of highlighting grammar mistakes, which is a dotted green line in most browsers.

> [!NOTE]
> When using `spelling-error` and `grammar-error` values, the browser disregards the other properties in the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) shorthand (such as [text-underline-position](Web-CSS-Reference-Properties-text-underline-position--8aab502cd2.md), `color`, or `stroke`).

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-line)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-line)

## Examples

### Basic example

```html
<p class="wavy">Here's some text with wavy red underline!</p>
<p class="both">This text has lines both above and below it.</p>
```

```css
.wavy {
  text-decoration-line: underline;
  text-decoration-style: wavy;
  text-decoration-color: red;
}

.both {
  text-decoration-line: underline overline;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-line)

### Errors example

In this example, the first paragraph contains a spelling mistake and uses the browser's styling for spelling errors on the misspelled word. The second paragraph uses the browser's styling for grammar errors. There is no styling change in browsers that do not support these `text-decoration-line` values.

<!-- cSpell:ignore speling -->

```html
<p>This text contains a <span class="spelling">speling</span> mistake.</p>
<p class="grammar">This text contain grammatical errors.</p>
```

```css
.spelling {
  text-decoration-line: spelling-error;
}

.grammar {
  text-decoration-line: grammar-error;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-line)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-line)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-line)

## See also

- When setting multiple line-decoration properties at once, it may be more convenient to use the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) shorthand property instead, which also includes:
  - [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md)
  - [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
  - [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md)
- [text-underline-offset](Web-CSS-Reference-Properties-text-underline-offset--57ae41e39f.md)
- [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error)
- [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error)
