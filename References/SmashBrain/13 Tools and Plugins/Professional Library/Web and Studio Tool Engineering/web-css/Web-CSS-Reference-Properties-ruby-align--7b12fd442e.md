---
title: MDN — `ruby-align` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 344b8516aee4157ba9f07ac09132393bee86c5e442d0d5e196928a6cad680cc4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — `ruby-align` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`ruby-position` CSS property](Web-CSS-Reference-Properties-ruby-position--161278f66a.md) · [`<rp>` HTML ruby fallback parenthesis element](../web-html/Web-HTML-Reference-Elements-rp--c26e34b05a.md) · [`<rt>` HTML ruby text element](../web-html/Web-HTML-Reference-Elements-rt--9dba00d271.md) · [`<ruby>` HTML ruby annotation element](../web-html/Web-HTML-Reference-Elements-ruby--fbbd3f524c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/ruby-align/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/ruby-align/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.ruby-align`

## Reference text

The **`ruby-align`** [CSS](Web-CSS--2f6ea8623d.md) property defines the distribution of the different ruby elements over the base.

## Syntax

```css
/* Keyword values */
ruby-align: start;
ruby-align: center;
ruby-align: space-between;
ruby-align: space-around;

/* Global values */
ruby-align: inherit;
ruby-align: initial;
ruby-align: revert;
ruby-align: revert-layer;
ruby-align: unset;
```

### Values

This property is specified as one of the following keyword values:

- `start`
  - : Is a keyword indicating that the ruby will be aligned with the start of the base text.
- `center`
  - : Is a keyword indicating that the ruby will be aligned at the middle of the base text.
- `space-between`
  - : Is a keyword indicating that the extra space will be distributed between the elements of the ruby.
- `space-around`
  - : Is a keyword indicating that the extra space will be distributed between the elements of the ruby, and around it.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align)

## Examples

### Ruby aligned at the start of the base text

#### HTML

```html
<ruby>
  <rb>This is a long text to check</rb>
  <rp>（</rp><rt>short ruby</rt><rp>）</rp>
</ruby>
```

#### CSS

```css
ruby {
  ruby-align: start;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align)

### Ruby aligned at the center of the base text

#### HTML

```html
<ruby>
  <rb>This is a long text to check</rb>
  <rp>（</rp><rt>short ruby</rt><rp>）</rp>
</ruby>
```

#### CSS

```css
ruby {
  ruby-align: center;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align)

### Extra space distributed between ruby elements

#### HTML

```html
<ruby>
  <rb>This is a long text to check</rb>
  <rp>（</rp><rt>short ruby</rt><rp>）</rp>
</ruby>
```

#### CSS

```css
ruby {
  ruby-align: space-between;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align)

### Extra space distributed between and around ruby elements

#### HTML

```html
<ruby>
  <rb>This is a long text to check</rb>
  <rp>（</rp><rt>short ruby</rt><rp>）</rp>
</ruby>
```

#### CSS

```css
ruby {
  ruby-align: space-around;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-align)

## See also

- [ruby-position](Web-CSS-Reference-Properties-ruby-position--161278f66a.md)
- [CSS ruby layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Ruby_layout) module
- HTML Ruby elements: [ruby](../web-html/Web-HTML-Reference-Elements-ruby--fbbd3f524c.md), [rt](../web-html/Web-HTML-Reference-Elements-rt--9dba00d271.md), [rp](../web-html/Web-HTML-Reference-Elements-rp--c26e34b05a.md), and [rtc](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/rtc)
