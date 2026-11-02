---
title: MDN — CSS text decoration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Text_decoration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7a35e6ba0dc0c23751590eadbe1f3ef45fe3776f743c228b9793043cf1537beb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 460
---

# MDN — CSS text decoration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to formatting contexts](Web-CSS-Guides-Display-Formatting_contexts--134cfa760a.md) · [CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md) · [Inline formatting context](Web-CSS-Guides-Inline_layout-Inline_formatting_context--ec68fa46d2.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) · [Introduction to text shadows](Web-CSS-Guides-Text_decoration-Text_shadows--1d981c6aed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Text_decoration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/text_decoration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/text_decoration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-text-decor/', 'https://drafts.csswg.org/css-text-decor-4/']`

## Reference text

The **CSS text decoration** module defines features relating to text decoration, such as underlines, text shadows, and emphasis marks. Text decoration features can provide visual cues for spelling errors, grammar issues, and links. These features can help improve the usability, accessibility, functionality, and aesthetics of your text.

By varying the color, style, and thickness of text decoration using pseudo-classes and pseudo-elements, you can highlight the emphasis in text in ways that don't rely on color alone.

Several features can help improve text readability:

- [text-decoration-skip-ink](Web-CSS-Reference-Properties-text-decoration-skip-ink--118753128d.md) can increase legibility by skipping descenders.
- [text-underline-offset](Web-CSS-Reference-Properties-text-underline-offset--57ae41e39f.md) enables you to fine-tune the underline placement to better match font metrics or design aesthetics, which can be especially useful for unique [typefaces](Web-CSS-Guides-Fonts--8c2bae9eac.md).
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md) colors that contrast with text [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) can make the text visually pop when placed on a background with insufficient contrast.

These features all help improve legibility, and therefore, accessibility. Reducing visual noise and improving text clarity is especially helpful for users with [dyslexia](https://en.wikipedia.org/wiki/Dyslexia) or low vision.

In the writing systems of some languages, [overlines](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) and [underlines](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) carry semantic meaning. CSS lets you adapt styling to cultural norms. Text decoration features are especially useful for languages that do not use Latin-based scripts and instead follow different underline placements, such as Japanese and Korean.

Text decoration features also enable you to follow editorial and localization standards that come from print media. For example, with a strikethrough (line-through), you can indicate the status of content. Use it to inform users that content has been removed or that prices have been halved. This feature lets you present both the original and the updated content. Overlines or double underlines are commonly used for academic and editorial annotations.

## Text decoration in action

```css hidden
p {
  margin: 1em 0;
}
.under {
  text-decoration: underline red;
}

.over {
  text-decoration: wavy overline lime;
}

.line {
  text-decoration: line-through;
}

.underover {
  text-decoration: dashed underline overline;
}

.thick {
  text-decoration: solid underline purple 4px;
  text-underline-offset: -5px;
}
.shadow {
  text-shadow: red 4px 4px 0;
}
.emphasis {
  text-emphasis: triangle red;
}
```

```html hidden
<p class="under">A red underline</p>
<p class="over">A wavy lime overlines</p>
<p class="line">This has a line-through it</p>
<p class="underover">This has a dashed underline and overline</p>
<p class="thick">An offset solid purple underline</p>
<p class="shadow">This has a red shadow</p>
<p class="emphasis">Emphasized with red triangles</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Text_decoration)

## Reference

### Properties

- [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md)
- [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
- [text-decoration-inset](Web-CSS-Reference-Properties-text-decoration-inset--99a250bc4e.md)
- [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md)
- [text-decoration-skip](https://developer.mozilla.org/en-US/docs/Web/CSS/text-decoration-skip)
- [text-decoration-skip-ink](Web-CSS-Reference-Properties-text-decoration-skip-ink--118753128d.md)
- [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md)
- [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md)
- [text-emphasis](Web-CSS-Reference-Properties-text-emphasis--bc3ba8132d.md)
- [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color)
- [text-emphasis-position](Web-CSS-Reference-Properties-text-emphasis-position--3ded1f672e.md)
- [text-emphasis-style](Web-CSS-Reference-Properties-text-emphasis-style--100ef7d291.md)
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
- [text-underline-offset](Web-CSS-Reference-Properties-text-underline-offset--57ae41e39f.md)
- [text-underline-position](Web-CSS-Reference-Properties-text-underline-position--8aab502cd2.md)

The specification also defines the `text-decoration-skip-box`, `text-decoration-skip-self`, `text-decoration-skip-spaces`, and `text-emphasis-skip` properties, which are not yet supported by any browser.

## Guides

- [Introduction to text shadows](Web-CSS-Guides-Text_decoration-Text_shadows--1d981c6aed.md)
  - : Overview of the components of the [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md) property and creating multiple text shadows

## Related concepts

- [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error)
- [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error)
- [::first-letter](Web-CSS-Reference-Selectors--first-letter--b51f54cb53.md)
- [::first-line](Web-CSS-Reference-Selectors--first-line--ac44483be4.md)
- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
- [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md)
- [box-decoration-break](Web-CSS-Reference-Properties-box-decoration-break--4af5d661c4.md)
- [line-style](Web-CSS-Reference-Values-line-style--96012eb5b5.md)
- [letter-spacing](Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md)
- [word-spacing](Web-CSS-Reference-Properties-word-spacing--59776ec869.md)
- [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)
- [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md)
- [font-kerning](Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md)
- [ruby-overhang](Web-CSS-Reference-Properties-ruby-overhang--a81497ac13.md)
- [ruby](../web-html/Web-HTML-Reference-Elements-ruby--fbbd3f524c.md)
- [rt](../web-html/Web-HTML-Reference-Elements-rt--9dba00d271.md)
- [rp](../web-html/Web-HTML-Reference-Elements-rp--c26e34b05a.md)
- [sup](../web-html/Web-HTML-Reference-Elements-sup--00a10e9fd8.md)
- [sub](../web-html/Web-HTML-Reference-Elements-sub--107e6b3ef8.md)
- [Inline formatting context](Web-CSS-Guides-Inline_layout-Inline_formatting_context--ec68fa46d2.md)
- [Introduction to formatting contexts](Web-CSS-Guides-Display-Formatting_contexts--134cfa760a.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Text_decoration)

## See also

- [CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md) module
- [CSS ruby layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Ruby_layout) module
- [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) module
- [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md) module
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md) module
