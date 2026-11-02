---
title: MDN — Introduction to writing mode systems
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Writing_mode_systems
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb3221d8a1609a2b3a32777d14f018d3efaa0b4c68094c10873edbe8c05a14a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1014
---

# MDN — Introduction to writing mode systems

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [Basic concepts of logical properties and values](Web-CSS-Guides-Logical_properties_and_values-Basic_concepts--64ccc6c1a0.md) · [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md) · [`direction` CSS property](Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`text-orientation` CSS property](Web-CSS-Reference-Properties-text-orientation--583f162597.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Writing_mode_systems) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/writing_modes/writing_mode_systems/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/writing_modes/writing_mode_systems/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

CSS supports different content directionalities, or **writing modes**, including right-to-left, left-to-right, and top-to-bottom. The guide provides a brief overview of writing mode systems and their directionalities.

## Block and inline

Before examining the directionality of various writing systems, it's important to understand the terms "block" and "inline". The term **inline** refers to how characters and words flow within a line. The term **block** refers to how lines, or blocks of content, stack up next to one another. The document's writing mode determines a document's block and inline directions. They are not based on physical directions such as left, right, top, and bottom.

### Dimensions and directions

Everything on a web page is laid out in either the **inline** or **block** dimension. The _inline dimension_ is the dimension along which a line of text runs in the current writing mode, whereas the _block dimension_ is the dimension in which blocks — such as paragraphs — display one after the other. The inline dimension is perpendicular to the block dimension.

In an English document, with the text running horizontally left-to-right, or an Arabic document with the text running horizontally right-to-left, the inline dimension is horizontal, while the _inline direction_ is left-to-right and right-to-left, respectively. In both cases, the block dimension is vertical, with the _block direction_ being top-to-bottom. In a vertical writing mode such as Japanese, the inline dimension is vertical, as lines in that writing mode run vertically, while the block dimension is horizontal.

### Inline and block boxes

The _outer display_ type of boxes in a [normal flowing layout](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md) determines how the box behaves alongside other elements on the page. _Inline boxes_ wrap each line of text and are laid out along the inline dimension.

_Block boxes_ represent containers on the page that can contain other block and inline elements. They are laid out along the block dimension and will extend in the inline dimension to fill all the space available in their container (provided a specific size is not set in the inline dimension using a property such as [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)). Block boxes are only displayed from the top to the bottom of the page if you are using a writing mode that displays text horizontally, such as English.

The [CSS logical properties and values module](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) defines [flow-relative mappings](https://developer.mozilla.org/en-US/docs/Glossary/flow%20relative%20values) for many of the [physical properties](https://developer.mozilla.org/en-US/docs/Glossary/physical%20properties) and values in CSS, which is helpful in understanding the [basic concepts of logical properties and values](Web-CSS-Guides-Logical_properties_and_values-Basic_concepts--64ccc6c1a0.md).

### Inline base and block flow directions

The _inline base direction_ is the primary direction in which content is ordered on a line and defines the "start" and "end" of a line. The [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property specifies the inline base direction of a box and, together with the [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) property and the inherent directionality of any text content, determines the ordering of inline-level content within a line.

The _block flow direction_ is the direction in which block-level and line boxes stack within a block container. The [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) property determines the block flow direction.

## Writing system modes

Different writing systems have different writing modes. A horizontal writing mode is one with horizontal lines of text, i.e., a downward or upward block flow. A vertical writing mode is one with vertical lines of text, i.e., a leftward or rightward block flow.

Latin- and Slavic-based systems are typically written using a left-to-right inline direction with a top-to-bottom block flow direction. Latin-based languages include English, Spanish, Romanian, and Portuguese. Slavic-based languages include Ukrainian, Polish, and Czech.

```html
<p lang="en-US" dir="auto">This is written in English</p>
<p lang="lt-LT" dir="auto">Tai parašyta lietuviu kalba</p>
<p lang="el-GR" dir="auto">Αυτό είναι γραμμένο στα ελληνικά</p>
```

Arabic-based systems are typically written using a right-to-left inline direction with a top-to-bottom block flow direction. There are several horizontal right-to-left languages, including Arabic, Aramaic, Azeri, Divehi, Fula, Hebrew, Kurdish, N'ko, Persian, Rohingya, Syriac, and Urdu.

```html
<p lang="ur-PK" dir="auto">یہ اردو میں لکھا ہے۔</p>
<p lang="ku-CRB" dir="auto">ئەمە بە کوردی نووسراوە</p>
```

Han-based systems are commonly written using a left-to-right inline direction with a top-to-bottom block flow direction, or a top-to-bottom inline direction with a right-to-left block flow direction. Traditionally, Chinese, Vietnamese, Korean, and Japanese are written vertically in columns, going from top to bottom, with a right-to-left block direction, but will often be rendered horizontally online, going from left to right.

```html
<p lang="ja-JP" dir="auto">これは日本語で書かれています</p>
```

Mongolian-based systems are typically written vertically, top to bottom, in columns that flow left to right; a top-to-bottom inline direction with a left-to-right block flow direction. This differs from Chinese, Japanese, and Korean, whose vertical text columns are read right to left. It derives from the fact that Mongolian script descended from Old Uyghur, which was written left-to-right.

```html
<p lang="mn-Mong" dir="auto">ᠡᠭᠦᠨ ᠢ ᠮᠣᠩᠭᠤᠯ ᠬᠡᠯᠡ ᠪᠠᠷ ᠪᠢᠴᠢᠵᠡᠢ</p>
```

To render the writing modes correctly, we use the global HTML [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) attribute. Because browsers can turn off CSS styling, it is recommended to use the `dir` attribute and [bdo](../web-html/Web-HTML-Reference-Elements-bdo--84262a9664.md) element to ensure correct bidirectional layout in the absence of a style sheet, rather than the CSS [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property.

For vertical languages, we use the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) and [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md) properties:

```css hidden
@import "https://fonts.googleapis.com/css2?family=Noto+Sans+Mongolian&display=swap";
```

```css
:lang(ja) {
  writing-mode: vertical-rl;
  text-orientation: mixed;
}
:lang(mn-Mong) {
  writing-mode: vertical-lr;
  text-orientation: mixed;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Writing_mode_systems)

```css hidden
:lang(ja),
:lang(mn-Mong) {
  float: left;
}

:lang(mn-Mong) {
  font-family: "Noto Sans Mongolian", sans-serif;
}
```

## Mixing writing modes

While these different languages have different writing modes, sites that predominantly use one type of writing mode may contain content from a different language or writing mode. For example, articles in an Arabic, right-to-left language news site may include Latin-style numbers, which are written left to right. Many magazines and newspapers mix different writing modes on the same page. This guide, which demonstrates different writing modes, does too.

The typographic mode determines whether to use typographic conventions specific to vertical flow for vertical scripts (vertical typographic mode) or to use the typographic conventions of horizontal writing modes (horizontal typographic mode). This concept distinguishes vertical typesetting from rotated horizontal typesetting.

The `text-orientation` component of the writing mode controls the glyph orientation in vertical typographic modes, dictating whether a particular typographic character unit is typeset upright or typeset sideways.

## See also

- [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md) module
