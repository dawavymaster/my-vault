---
title: MDN — Block-level content
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Block-level_content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 93e8491d59d34f5d2a1854a173b6856a8edea34011791f672a79d8d71b9bd3bf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — Block-level content

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Block formatting context](../web-css/Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) · [`writing-mode` CSS property](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Block-level_content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/block-level_content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/block-level_content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In CSS, content that participates in block layout is called **block-level content**.

In a block layout, boxes are laid out one after the other, vertically, beginning at the top of a containing block. Each box's left outer edge touches the left edge of the containing block.\
A block-level element always starts on a new line. In horizontal writing modes, like English or Arabic, it occupies the entire horizontal space of its parent element (container) and vertical space equal to the height of its contents, thereby creating a "block".

> [!NOTE]
> The above behavior of block layout changes if the containing block's [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) is set to value other than [the default value](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md).

> [!NOTE]
> HTML (_HyperText Markup Language_) elements historically were categorized as either "block-level" elements or "inline" elements. As a presentational characteristic, this is now specified by CSS.

## Examples

In this example, two paragraph ([p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)) elements are put in a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md).

```html
<div>
  <p>
    This the first paragraph. The background color of these paragraphs have been
    colored to distinguish them from their parent element.
  </p>
  <p>This is the second paragraph.</p>
</div>
```

The paragraph([p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)) elements are block-level by default. That is why they are displayed in block layout:

```css hidden
p {
  background-color: #8abb55;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Block-level_content)

## See also

- Related glossary terms:
  - [Inline-level content](https://developer.mozilla.org/en-US/docs/Glossary/Inline-level%20content)
- [Block formatting context](../web-css/Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md)
- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
- [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)
