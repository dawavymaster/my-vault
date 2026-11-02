---
title: MDN — `hyphenate-character` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphenate-character
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 57f32f289c9ba7acf37a78a0223b1f301ea1603fc512287576dbfc7f8183aa98
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 214
---

# MDN — `hyphenate-character` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`hyphens` CSS property](Web-CSS-Reference-Properties-hyphens--589522cf6e.md) · [`overflow-wrap` CSS property](Web-CSS-Reference-Properties-overflow-wrap--018d7c483b.md) · [`<string>` CSS type](Web-CSS-Reference-Values-string--e0166458c2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphenate-character) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/hyphenate-character/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/hyphenate-character/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.hyphenate-character`

## Reference text

The **`hyphenate-character`** [CSS](Web-CSS--2f6ea8623d.md) property sets the character (or string) used at the end of a line before a hyphenation break.

Both automatic and soft hyphens are displayed according to the specified hyphenate-character value.

[MDN InteractiveExample — CSS Demo: hyphenate-character](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphenate-character)

```css interactive-example-choice
hyphenate-character: auto;
```

```css interactive-example-choice
hyphenate-character: "=";
```

```css interactive-example-choice
hyphenate-character: "—";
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
  hyphens: auto;
}
```

## Syntax

```css
hyphenate-character: <string>;
hyphenate-character: auto;
```

The value either sets the string to use instead of a hyphen, or indicates that the user agent should select an appropriate string based on the current typographic conventions (default).

### Values

- `<string>`
  - : The [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md) to use at the end of the line before a hyphenation break.
    The user agent may truncate this value if too many characters are used.
- `auto`
  - : The user-agent selects an appropriate string based on the content language's typographic conventions.
    This is the default property value, and only needs to be explicitly set in order to override a different inherited value.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphenate-character)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphenate-character)

## Examples

This example shows two identical blocks of text that have [hyphens](Web-CSS-Reference-Properties-hyphens--589522cf6e.md) set to ensure that they break wherever needed, and on soft hyphen breaks (created using `&shy;`).
The first block has the value of the hyphen changed to the equals symbol (`=`).
The second block has no hyphenate-character set, which is equivalent to `hyphenate-character: auto` for user agents that support this property.

### HTML

```html
<dl>
  <dt><code>hyphenate-character: "="</code></dt>
  <dd id="string" lang="en">Superc&shy;alifragilisticexpialidocious</dd>
  <dt><code>hyphenate-character is not set</code></dt>
  <dd lang="en">Superc&shy;alifragilisticexpialidocious</dd>
</dl>
```

### CSS

```css
dd {
  width: 90px;
  border: 1px solid black;
  hyphens: auto;
}

dd#string {
  -webkit-hyphenate-character: "=";
  hyphenate-character: "=";
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphenate-character)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphenate-character)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphenate-character)

## See also

- Related CSS properties: [hyphens](Web-CSS-Reference-Properties-hyphens--589522cf6e.md), [overflow-wrap](Web-CSS-Reference-Properties-overflow-wrap--018d7c483b.md).
