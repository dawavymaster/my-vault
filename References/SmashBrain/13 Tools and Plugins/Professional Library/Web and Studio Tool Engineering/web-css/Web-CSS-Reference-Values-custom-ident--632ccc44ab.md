---
title: MDN — `<custom-ident>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/custom-ident
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd3dd023372ea5b894c4a9f64f11d31dc9e7237f16573e96f39c26f89ebaf281
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 602
---

# MDN — `<custom-ident>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`animation-name` CSS property](Web-CSS-Reference-Properties-animation-name--ab72a78739.md) · [`counter-increment` CSS property](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) · [`counter-reset` CSS property](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md) · [`grid-column-end` CSS property](Web-CSS-Reference-Properties-grid-column-end--14733aaa87.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/custom-ident) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/custom-ident/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/custom-ident/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `['https://drafts.csswg.org/css-values/#custom-idents', 'https://drafts.csswg.org/css-will-change/#valdef-will-change-custom-ident', 'https://drafts.csswg.org/css-counter-styles/#typedef-counter-style-name', 'https://drafts.csswg.org/css-lists/#counter-properties']`

## Reference text

The **`<custom-ident>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) denotes an arbitrary user-defined string used as an [identifier](https://developer.mozilla.org/en-US/docs/Glossary/identifier). It is case-sensitive, and certain values are forbidden in various contexts to prevent ambiguity.

## Syntax

The syntax of `<custom-ident>` is similar to CSS identifiers (such as property names), except that it is [case-sensitive](https://en.wikipedia.org/wiki/Case_sensitivity). It consists of one or more characters, where characters can be any of the following:

- any alphabetical character (`A` to `Z`, or `a` to `z`),
- any decimal digit (`0` to `9`),
- a hyphen (`-`),
- an underscore (`_`),
- an [escaped character](#escaping_characters) (preceded by a backslash, `\`),
- a [Unicode](https://en.wikipedia.org/wiki/Unicode) character (in the format of a backslash, `\`, followed by one to six hexadecimal digits, representing its Unicode code point)

Note that `id1`, `Id1`, `iD1`, and `ID1` are all different identifiers as they are [case-sensitive](https://en.wikipedia.org/wiki/Case_sensitivity).

### Escaping characters

Any Unicode code point can be included as part of a `<custom-ident>` or quoted [string](Web-CSS-Reference-Values-string--e0166458c2.md) by escaping it.

In CSS, there are several ways to escape a character. Escape sequences start with a backslash (`\`), and continue with:

- One to six hex (`ABCDEF0123456789`) digits. The hex digits can optionally be followed by white space. The hex escape sequence gets replaced by the Unicode code point whose value is given by those digits. The whitespace allows the sequences to be followed by actual hex digits (versus replaced ones).
- Any Unicode code point that is not a hex digit or a newline character.

Examples:

- "&B" can be written as `\26 B` or `\000026B`.
- "hi.there" can be written as `hi\.there` or `hi\002Ethere`.
- "toto?" can be written as `toto\?`, `toto\3F`, or `toto\00003F`.

To include actual white space after an escape sequence, include two white spaces in the escape sequence.

### Forbidden values

A `<custom-ident>` must not be placed between single or double quotes as this would be identical to a [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md). Moreover, the first character must not be a decimal digit, nor a hyphen (`-`) followed by a decimal digit.

To prevent ambiguity, each property that uses `<custom-ident>` forbids the use of specific values:

- [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md)
  - : Forbids the global CSS values (`unset`, `initial`, and `inherit`), as well as `none`.
- [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md), [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md)
  - : Forbids the global CSS values (`unset`, `initial`, and `inherit`), as well as `none`.
- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md), [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md)
  - : Forbids the global CSS values (`unset`, `initial`, and `inherit`), as well as the values:
    - `none`
    - `inline`
    - `outside`

    Also, quite a few predefined values are implemented by the different browsers:
    - `disc`
    - `circle`
    - `square`
    - `decimal`
    - `cjk-decimal`
    - `decimal-leading-zero`
    - `lower-roman`
    - `upper-roman`
    - `lower-greek`
    - `lower-alpha`
    - `lower-latin`
    - `upper-alpha`
    - `upper-latin`
    - `arabic-indic`
    - `armenian`
    - `bengali`
    - `cambodian`
    - `cjk-earthly-branch`
    - `cjk-heavenly-stem`
    - `cjk-ideographic`
    - `devanagari`
    - `ethiopic-numeric`
    - `georgian`
    - `gujarati`
    - `gurmukhi`
    - `hebrew`
    - `hiragana`
    - `hiragana-iroha`
    - `japanese-formal`
    - `japanese-informal`
    - `kannada`
    - `katakana`
    - `katakana-iroha`
    - `khmer`
    - `korean-hangul-formal`
    - `korean-hanja-formal`
    - `korean-hanja-informal`
    - `lao`
    - `lower-armenian`
    - `malayalam`
    - `mongolian`
    - `myanmar`
    - `oriya`
    - `persian`
    - `simp-chinese-formal`
    - `simp-chinese-informal`
    - `tamil`
    - `telugu`
    - `thai`
    - `tibetan`
    - `trad-chinese-formal`
    - `trad-chinese-informal`
    - `upper-armenian`
    - `disclosure-open`
    - `disclosure-close`

- [grid-row-start](Web-CSS-Reference-Properties-grid-row-start--c1cf39fa51.md), [grid-row-end](Web-CSS-Reference-Properties-grid-row-end--46fc20b11e.md), [grid-column-start](Web-CSS-Reference-Properties-grid-column-start--45b1abf320.md), [grid-column-end](Web-CSS-Reference-Properties-grid-column-end--14733aaa87.md), [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md), [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
  - : Forbids the `span` and `auto` values.
- [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md)
  - : Forbids the global CSS values (`unset`, `initial`, and `inherit`), as well as `none`.
- [will-change](Web-CSS-Reference-Properties-will-change--12f5db4229.md)
  - : Forbids the global CSS values (`unset`, `initial`, and `inherit`), as well as the values `will-change`, `auto`, `scroll-position`, and `contents`.

## Examples

### Valid identifiers

```plain example-good
nono79            A mix of alphanumeric characters and numbers
ground-level      A mix of alphanumeric characters and a dash
-test             A dash followed by alphanumeric characters
_internal         An underscore followed by alphanumeric characters
\22 toto          A Unicode character followed by a sequence of alphanumeric characters
scooby\.doo       A correctly escaped period
```

### Invalid identifiers

```plain example-bad
34rem             It must not start with a decimal digit.
-12rad            It must not start with a dash followed by a decimal digit.
scooby.doo        Only alphanumeric characters, _, and - needn't be escaped.
'scoobyDoo'       This would be a <string>.
"scoobyDoo"       This would be a <string>.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/custom-ident)

## Browser compatibility

_As this type is not a real type but a convenience type used to simplify the description of allowed values, there is no browser compatibility information as such._

## See also

- [&lt;ident&gt;](Web-CSS-Reference-Values-ident--c6a2a30b4d.md)
- [&lt;dashed-ident&gt;](Web-CSS-Reference-Values-dashed-ident--2392119925.md)
