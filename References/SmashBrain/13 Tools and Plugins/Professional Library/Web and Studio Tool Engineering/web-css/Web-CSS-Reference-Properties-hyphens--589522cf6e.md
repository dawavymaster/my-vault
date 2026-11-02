---
title: MDN — `hyphens` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 295f4fe731d53461a9fe162a50f8ad34a285181a3ea061af57ddcf7d46218aec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 560
---

# MDN — `hyphens` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) · [Wrapping and breaking text](Web-CSS-Guides-Text-Wrapping_breaking_text--1577586a51.md) · [`content` CSS property](Web-CSS-Reference-Properties-content--d4510d39ad.md) · [`hyphenate-character` CSS property](Web-CSS-Reference-Properties-hyphenate-character--aeb809d56d.md) · [`overflow-wrap` CSS property](Web-CSS-Reference-Properties-overflow-wrap--018d7c483b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/hyphens/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/hyphens/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.hyphens`

## Reference text

The **`hyphens`** [CSS](Web-CSS--2f6ea8623d.md) property specifies how words should be hyphenated when text wraps across multiple lines.

[MDN InteractiveExample — CSS Demo: hyphens](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens)

```css interactive-example-choice
hyphens: none;
```

```css interactive-example-choice
hyphens: manual;
```

```css interactive-example-choice
hyphens: auto;
```

```html interactive-example
<section id="default-example">
  <p id="example-element">An extra­ordinarily long English word!</p>
</section>
```

```css interactive-example
#example-element {
  border: 2px dashed #999999;
  font-size: 1.5rem;
  text-align: left;
  width: 7rem;
}
```

The example text "An extraordinarily long English word!" contains the hidden `&shy;` (soft hyphen) character: `An extra&shy;ordinarily long English word!`. This character is used to indicate a potential place to insert a hyphen when `hyphens: manual;` is specified.

## Syntax

```css
/* Keyword values */
hyphens: none;
hyphens: manual;
hyphens: auto;

/* Global values */
hyphens: inherit;
hyphens: initial;
hyphens: revert;
hyphens: revert-layer;
hyphens: unset;
```

### Values

This property is specified as one of the following keyword values:

- `none`
  - : Words are not broken at line breaks, even if characters inside the words suggest line break points. Lines will only wrap at whitespace.
- `manual`
  - : Default value. Words are broken for line-wrapping only where characters inside the word suggest line break opportunities. See [Suggesting line break opportunities](#suggesting_line_break_opportunities) below for details.
- `auto`
  - : The browser is free to automatically break words at appropriate hyphenation points, following whatever rules it chooses. However, suggested line break opportunities (see [Suggesting line break opportunities](#suggesting_line_break_opportunities) below) will override automatic break point selection when present.

## Description

The `hyphens` property can be used to define how words should be hyphenated when text wraps across multiple lines. It can prevent hyphenation entirely, hyphenate at manually-specified points within the text, or let the browser automatically insert hyphens where appropriate.

Hyphenation rules are language-specific. In HTML, the language is determined by the [`lang`](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute. Browsers will only hyphenate if this attribute is present and the appropriate hyphenation dictionary is available. The `auto` setting's behavior depends on the language being properly tagged to select the appropriate hyphenation rules.

In XML, the [`xml:lang`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xml:lang) attribute must be used. The specification does not define rules for hyphenation in XML content, so the exact hyphenation may vary from browser to browser.

The [hyphenate-character](Web-CSS-Reference-Properties-hyphenate-character--aeb809d56d.md) property can be used to specify an alternative hyphenation character to use at the end of the line, instead of the default language-specific hyphenation character.

If you apply [`word-break: break-all`](Web-CSS-Reference-Properties-word-break--45e6101ba1.md) then no hyphens are shown, even if the word breaks at a hyphenation point. If you apply [text-wrap-mode: nowrap](Web-CSS-Reference-Properties-text-wrap-mode--9f31d6e5fb.md), no wrapping occurs, so no hyphens will appear.

### Suggesting line break opportunities

There are two Unicode characters used to manually specify potential line break points within text:

- U+2010 (HYPHEN)
  - : The "hard" hyphen character indicates a visible line break opportunity. Even if the line is not actually broken at that point, the hyphen is still rendered.
- U+00AD (SHY)
  - : An invisible, "**s**oft" **hy**phen. This character is not rendered visibly; instead, it marks a place where the browser should break the word if hyphenation is necessary. In HTML, use `&shy;` to insert a soft hyphen.

> [!NOTE]
> When the HTML [`<wbr>`](../web-html/Web-HTML-Reference-Elements-wbr--1562e44e71.md) element leads to a line break, no hyphen is added.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens)

## Examples

### Basic example

This example demonstrates the three values of the `hyphens` property.

#### HTML

We include three [dd](../web-html/Web-HTML-Reference-Elements-dd--411cf2fab6.md) elements containing the same text but with three different classes.

```html
<dl>
  <dt><code>none</code>: no hyphen; overflow if needed</dt>
  <dd lang="en" class="none">An extreme&shy;ly long English word</dd>
  <dt>
    <code>manual</code>: hyphen only at &amp;hyphen; or &amp;shy; (if needed)
  </dt>
  <dd lang="en" class="manual">An extreme&shy;ly long English word</dd>
  <dt><code>auto</code>: hyphens where the algorithm decides (if needed)</dt>
  <dd lang="en" class="auto">An extreme&shy;ly long English word</dd>
</dl>
```

#### CSS

Each of the three classes is set to a different `hyphens` value.

```css
dd {
  width: 55px;
  border: 1px solid black;
}
dd.none {
  hyphens: none;
}
dd.manual {
  hyphens: manual;
}
dd.auto {
  hyphens: auto;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens)

## See also

- [content](Web-CSS-Reference-Properties-content--d4510d39ad.md)
- [overflow-wrap](Web-CSS-Reference-Properties-overflow-wrap--018d7c483b.md) (formerly `word-wrap`)
- [word-break](Web-CSS-Reference-Properties-word-break--45e6101ba1.md)
- [Guide to wrapping and breaking text](Web-CSS-Guides-Text-Wrapping_breaking_text--1577586a51.md)
- [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) module
