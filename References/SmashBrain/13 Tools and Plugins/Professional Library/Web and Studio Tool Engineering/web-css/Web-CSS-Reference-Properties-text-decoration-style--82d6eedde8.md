---
title: MDN — `text-decoration-style` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9fc143212031082424b1dd4231eb8ad259778aeecd5ffb50f3c76366c4d48d43
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — `text-decoration-style` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`text-decoration` CSS property](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) · [`text-decoration-color` CSS property](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md) · [`text-decoration-line` CSS property](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) · [`text-decoration-thickness` CSS property](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md) · [`text-underline-offset` CSS property](Web-CSS-Reference-Properties-text-underline-offset--57ae41e39f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-decoration-style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-decoration-style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.text-decoration-style`

## Reference text

The **`text-decoration-style`** [CSS](Web-CSS--2f6ea8623d.md) property sets the style of the lines specified by [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md). The style applies to all lines that are set with `text-decoration-line`.

[MDN InteractiveExample — CSS Demo: text-decoration-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-style)

```css interactive-example-choice
text-decoration-style: solid;
```

```css interactive-example-choice
text-decoration-style: double;
```

```css interactive-example-choice
text-decoration-style: dotted;
```

```css interactive-example-choice
text-decoration-style: dashed;
```

```css interactive-example-choice
text-decoration-style: wavy;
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

#example-element {
  text-decoration-line: underline;
}
```

If the specified decoration has a specific semantic meaning, like a line-through line meaning that some text has been deleted, authors are encouraged to denote this meaning using an HTML tag, like [del](../web-html/Web-HTML-Reference-Elements-del--17efd5484a.md) or [s](../web-html/Web-HTML-Reference-Elements-s--4b1b2d64f0.md). As browsers can disable styling in some cases, the semantic meaning won't disappear in such a situation.

When setting multiple line-decoration properties at once, it may be more convenient to use the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) shorthand property instead.

## Syntax

```css
/* Keyword values */
text-decoration-style: solid;
text-decoration-style: double;
text-decoration-style: dotted;
text-decoration-style: dashed;
text-decoration-style: wavy;

/* Global values */
text-decoration-style: inherit;
text-decoration-style: initial;
text-decoration-style: revert;
text-decoration-style: revert-layer;
text-decoration-style: unset;
```

### Values

- solid
  - : Draws a single line.
- double
  - : Draws a double line.
- dotted
  - : Draws a dotted line.
- dashed
  - : Draws a dashed line.
- wavy
  - : Draws a wavy line.
- \-moz-none
  - : Draws no line. Use [text-decoration-line: none](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) instead.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-style)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-style)

## Examples

### Setting a wavy underline

The following creates a red wavy underline:

#### CSS

```css
.wavy {
  text-decoration-line: underline;
  text-decoration-style: wavy;
  text-decoration-color: red;
}
```

#### HTML

```html
<p class="wavy">This text has a wavy red line beneath it.</p>
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-style)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-style)

## See also

- When setting multiple line-decoration properties at once, it may be more convenient to use the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) shorthand property instead.
- [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md)
- [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
- [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md)
- [text-underline-offset](Web-CSS-Reference-Properties-text-underline-offset--57ae41e39f.md)
