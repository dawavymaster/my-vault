---
title: MDN — `ruby-overhang` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-overhang
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a30281b18caa207496af840684f833e394f99f5babd82fec0e8cbd59533c354d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 356
---

# MDN — `ruby-overhang` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`ruby-align` CSS property](Web-CSS-Reference-Properties-ruby-align--7b12fd442e.md) · [`text-transform` CSS property](Web-CSS-Reference-Properties-text-transform--7f83027f0e.md) · [`<rp>` HTML ruby fallback parenthesis element](../web-html/Web-HTML-Reference-Elements-rp--c26e34b05a.md) · [`<rt>` HTML ruby text element](../web-html/Web-HTML-Reference-Elements-rt--9dba00d271.md) · [`<ruby>` HTML ruby annotation element](../web-html/Web-HTML-Reference-Elements-ruby--fbbd3f524c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-overhang) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/ruby-overhang/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/ruby-overhang/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.ruby-overhang`

## Reference text

The **`ruby-overhang`** [CSS](Web-CSS--2f6ea8623d.md) property specifies whether or not a [ruby](../web-html/Web-HTML-Reference-Elements-ruby--fbbd3f524c.md) annotation overhangs any surrounding text.

[MDN InteractiveExample — CSS Demo: ruby-overhang](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-overhang)

```css interactive-example-choice
ruby-overhang: auto;
```

```css interactive-example-choice
ruby-overhang: none;
```

```html interactive-example
<section id="default-example">
  <p id="example-element">
    あの<ruby>表<rp>(</rp><rt>ひょう</rt><rp>)</rp></ruby
    ><ruby>現<rp>(</rp><rt>げん</rt><rp>)</rp></ruby>は面白い。
  </p>
</section>
```

```css interactive-example
#default-example {
  font-size: 2em;
}
```

## Syntax

```css
/* Keyword values */
ruby-overhang: auto;
ruby-overhang: none;

/* Global values */
ruby-overhang: inherit;
ruby-overhang: initial;
ruby-overhang: revert;
ruby-overhang: revert-layer;
ruby-overhang: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : When a ruby annotation container is longer than its corresponding base container, the annotation may partially overlap adjacent text.
    Whether, and how much to overhang are determined by the user agent.
- `none`
  - : A keyword indicating that the ruby is never allowed to extend past adjacent containers.

## Description

The `ruby-overhang` property controls whether the ruby annotation text box ([rt](../web-html/Web-HTML-Reference-Elements-rt--9dba00d271.md)) may overlap adjacent text outside the `<ruby>` container box.

When ruby annotation text is not allowed to overhang &mdash; when `ruby-overhang: none` is set on the `<ruby>` element &mdash; that element behaves like an inline box, as if its [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property were set to `inline` with only its own contents rendered within its boundaries and adjacent elements not crossing the boundary box.

By default, the content of an `<rt>` element is allowed to overhang, so content may overlap the `<ruby>` container box, partially rendering over or under surrounding inline-level content.
With `auto`, the default, content may overhang, but it will not overhang if doing so would overlap adjacent `<rt>` elements or elements with a `display` value resolving to `ruby-base` or `ruby-text`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-overhang)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-overhang)

## Examples

### Ruby overhanging base text

This examples demonstrates both values of the `ruby-overhang` property.

#### HTML

We include two paragraphs with identical `<ruby>` content and structures, other than their class names.

```html
<p class="auto">
  あの<ruby>表<rp>(</rp><rt>ひょう</rt><rp>)</rp></ruby
  ><ruby>現<rp>(</rp><rt>げん</rt><rp>)</rp></ruby>は面白い。
</p>

<p class="none">
  あの<ruby>表<rp>(</rp><rt>ひょう</rt><rp>)</rp></ruby
  ><ruby>現<rp>(</rp><rt>げん</rt><rp>)</rp></ruby>は面白い。
</p>
```

#### CSS

A red `outline` of `1px` helps highlight the text annotation of [rt](../web-html/Web-HTML-Reference-Elements-rt--9dba00d271.md) elements.
The first paragraph has `ruby-overhang: auto` and the second has `ruby-overhang: none`.

```css
p {
  font-size: 40px;
  display: block;
  margin: 0.5rem;
}
rt {
  font-size: 28px;
  outline: 1px solid red;
}
.auto {
  ruby-overhang: auto;
}
.none {
  ruby-overhang: none;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-overhang)

When `ruby-overhang` is set to `none`, the annotation text is not allowed to overlap the adjacent boxes of base ruby text. If you look closely, you may notice that in the first paragraph, the red box encasing the ruby text slightly overlaps parts of non-associated `<ruby>` content, whereas in the `none` example in supporting browsers, there is no overlap between ruby content and not-associated ruby text.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-overhang)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ruby-overhang)

## See also

- [ruby-align](Web-CSS-Reference-Properties-ruby-align--7b12fd442e.md)
- [text-transform](Web-CSS-Reference-Properties-text-transform--7f83027f0e.md): full-size-kana
- [ruby](../web-html/Web-HTML-Reference-Elements-ruby--fbbd3f524c.md)
- [rt](../web-html/Web-HTML-Reference-Elements-rt--9dba00d271.md)
- [rp](../web-html/Web-HTML-Reference-Elements-rp--c26e34b05a.md)
