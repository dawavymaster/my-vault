---
title: MDN — `symbols` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/symbols
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a72fd67c11967b0e2ebd4654583b515e3af16471a600865824089726d6c6b31f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 405
---

# MDN — `symbols` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`additive-symbols` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md) · [`fallback` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/symbols) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/symbols/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/symbols/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.counter-style.symbols`

## Reference text

The **`symbols`** [CSS](Web-CSS--2f6ea8623d.md) descriptor of the [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) at-rule is used to specify the symbols for creating counter representations in the specified counter system. Specifying this descriptor is mandatory when the value of the [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md) descriptor is `cyclic`, `numeric`, `alphabetic`, `symbolic`, or `fixed`.

## Syntax

```css
symbols: A B C D E;
symbols: "\24B6" "\24B7" "\24B8" D E;
symbols: "0" "1" "2" "4" "5" "6" "7" "8" "9";
symbols: url("one.svg") url("two.svg") url("three.svg");
symbols: indic-numbers;
```

### Values

The `symbols` descriptor is specified as a list of one or more space-separated `<symbol>` values.

- `<symbol>`
  - : Specifies the symbol to use within the counter system. Each symbol in the list can be either a [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md), an [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image), or a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md). The `<image>` value can, in turn, be specified as a [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) or [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md).

> [!NOTE]
> When using an [identifier](https://developer.mozilla.org/en-US/docs/Glossary/identifier) for a symbol, note that [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) non-letters such as `*`, `"`, and `\` are not considered identifiers. They must be either quoted as a string or escaped.

## Description

A symbol can be a string, image, or identifier. It is used within the [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).

When the value of the [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md) descriptor is `cyclic`, `numeric`, `alphabetic`, `symbolic`, or `fixed`, the `symbols` descriptor must be specified. For the `additive` system, use the [additive-symbols](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md) descriptor instead to specify the symbols.

While a space between quoted symbols is not required, it makes CSS more readable. To use a quote as a symbol, either escape the quote character or enclose the character within different quotes, such as `"'"`.

When defining symbols with identifiers instead of strings, be sure to use identifier syntax rules. For example, as noted above, ASCII non-letters such as `*` are not identifiers and must be either quoted or escaped. Hex escape characters are followed by a space. This space may look like the space separating two identifiers, but it enables digits to follow hex-escaped characters. This means that two spaces must be included after a hex-escaped identifier to separate it from the next identifier. For example, it is better to use the string `"\2A 1"` instead of `\2A  1` with two spaces, as your code tools might remove double spaces. It is generally safer to quote identifiers that need to be escaped or use strings.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/symbols)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/symbols)

## Examples

### Setting counter symbols

In this example, the list of values for the `symbols` descriptor include letters (`A`, `D`, `E`), a number within quotes (`"1"`), and a hex-escape identifier within quotes (`"\24B7"`) for the character `Ⓑ`.

#### HTML

```html
<ul class="list">
  <li>One</li>
  <li>Two</li>
  <li>Three</li>
  <li>Four</li>
  <li>Five</li>
</ul>
```

#### CSS

```css
@counter-style symbols-example {
  system: fixed;
  symbols: A "1" "\24B7" D E;
}

.list {
  list-style: symbols-example;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/symbols)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/symbols)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/symbols)

## See also

- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) descriptors: [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md), [additive-symbols](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md), [negative](Web-CSS-Reference-At-rules--counter-style-negative--3ab97d84cc.md), [prefix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/prefix), [suffix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/suffix), [range](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md), [pad](Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md), [speak-as](Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md), [fallback](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md)
- List style properties: [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md), [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md), [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
- [symbols()](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols) function
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) type
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
