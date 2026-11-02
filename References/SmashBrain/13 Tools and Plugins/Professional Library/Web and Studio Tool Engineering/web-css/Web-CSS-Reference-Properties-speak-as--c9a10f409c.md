---
title: MDN — `speak-as` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/speak-as
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aba616f19393e58491a74b408f0cb6f494781c55f2d51f4c5f6497285f141596
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
upstream_status:
- experimental
---

# MDN — `speak-as` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web Speech API](../web-api/Web-API-Web_Speech_API--282725be5b.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`speak-as` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/speak-as) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/speak-as/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/speak-as/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.speak-as`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/speak-as)

The **`speak-as`** [CSS](Web-CSS--2f6ea8623d.md) property is used to define how [HTML](../web-html/Web-HTML--861c0fcac6.md) content is spoken. The one to three enumerated key terms determine the manner by which elements and text get rendered by aural technologies, such as [screen readers](https://developer.mozilla.org/en-US/docs/Glossary/screen%20reader) and digital assistants.

This property applies to all content, including pseudo-elements, with the exception [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-elements constructed via a [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) with a defined [`speak-as`](Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md) descriptor, which takes precedence over any inherited `speak-as` property value.

## Syntax

```css
/* single value syntax */
speak-as: normal;
speak-as: spell-out;
speak-as: literal-punctuation;
speak-as: digits;
speak-as: no-punctuation;

/* multiple value syntax */
speak-as: spell-out literal-punctuation;
speak-as: spell-out no-punctuation;
speak-as: digits literal-punctuation;
speak-as: digits no-punctuation;
speak-as: spell-out digits literal-punctuation;
speak-as: spell-out digits no-punctuation;
```

### Values

- `normal`
  - : Normal pronunciation rules with punctuation replaced by pauses. For example, "Hello, world!" would be pronounced as "Hello (pause) world (pause)". This is the default value.
- `spell-out`
  - : Content is spelled out letter by letter. For example, "role" would be pronounced as "r" "o" "l" "e".
- `literal-punctuation`
  - : Punctuation marks are spelled out literally. For example, "Hello, world!" would be pronounced as "Hello comma world exclamation mark."
- `digits`
  - : Numbers are pronounced as individual digits. For example, "31" would be pronounced as "three one".
- `no-punctuation`
  - : Content is pronounced normally without any punctuation. For example, "Hello, world!" would be pronounced as "Hello" "world".

> [!NOTE]
> Support of the `speak-as` property is limited and inconsistently implemented across different assistive technologies, such as screen readers or speech synthesizers. To ensure any pronunciation-dependent critical information remains user-friendly and accessible to a wide audience, do not rely solely on this CSS property to define how this information content is presented aurally.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/speak-as)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/speak-as)

## Examples

### HTML

```html
<p class="normal">Hello, world! I'm 25.</p>
<p class="spell-out">Hello, world! I'm 25.</p>
<p class="literal-punctuation">Hello, world! I'm 25.</p>
<p class="no-punctuation">Hello, world! I'm 25.</p>
<p class="digits">Hello, world! I'm 25.</p>
<p class="multi">Hello, world! I'm 25.</p>
```

### CSS

```css
.normal {
  speak-as: normal;
}

.spell-out {
  speak-as: spell-out;
}

.literal-punctuation {
  speak-as: literal-punctuation;
}

.no-punctuation {
  speak-as: no-punctuation;
}

.digits {
  speak-as: digits;
}
.multi {
  speak-as: literal-punctuation digits;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/speak-as)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/speak-as)

## See also

- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) at-rule [speak-as](Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md) descriptor
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [Web Speech API](../web-api/Web-API-Web_Speech_API--282725be5b.md)
