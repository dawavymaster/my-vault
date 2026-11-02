---
title: MDN — `fallback` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/fallback
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ba8141f98816950b34e5bd558190f9b530d1424788c4cfe5df1326c768ccdb26
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 337
---

# MDN — `fallback` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`additive-symbols` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md) · [`negative` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-negative--3ab97d84cc.md) · [`pad` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md) · [`range` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md) · [`speak-as` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/fallback) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/fallback/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/fallback/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.counter-style.fallback`

## Reference text

The **`fallback`** descriptor of the [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) at-rule can be used to specify a counter style to fall back to if the counter style being defined cannot create a marker representation for a particular counter value.

## Syntax

```css
/* Keyword values */
fallback: lower-alpha;
fallback: custom-gangnam-style;
```

## Value

The descriptor takes a single `<counter-style-name>` as its value:

- [`<counter-style-name>`](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)
  - : Provides the name of the counter style to be used as the fallback, which is either the case-sensitive `<custom-ident>` of a custom CSS counter style (without quotes) or a case-insensitive [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property value such as `decimal`, `disc`, and so on.

If omitted, the counter fallback defaults to `decimal`.

## Description

The counter style provided as the value of the `fallback` descriptor is used when a [range](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md) descriptor is specified for a counter style; the `fallback` style is used to represent all the values that fall outside the range. The `fallback` style is also used when the `fixed` [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md) is used and there are not enough symbols to cover all the list items; the `fallback` style is used to represent all the values beyond the scope of the fixed system. In both these cases, and any other time the defined counter cannot create a specific counter value, the `fallback` style is used.

If the specified fallback style is also unable to construct a representation, then the `fallback` value of that fallback counter is used. If that fallback style's fallback is also unable to construct a representation, then that fallback's fallback is used. This falling back continues until a fallback is found that can construct the counter-representation. If no fallback `fallback` value is able to construct a representation―if a fallback style doesn't have a `fallback` value set, or if a `fallback` value is not specified or invalid―the `fallback` defaults to `decimal`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/fallback)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/fallback)

## Examples

### Specifying a fallback counter style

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
@counter-style fallback-example {
  system: fixed;
  symbols: "\24B6" "\24B7" "\24B8";
  fallback: upper-alpha;
}

.list {
  list-style: fallback-example;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/fallback)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/fallback)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/fallback)

## See also

- Other [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) descriptors: [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md), [symbols](Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md), [additive-symbols](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md), [negative](Web-CSS-Reference-At-rules--counter-style-negative--3ab97d84cc.md), [prefix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/prefix), [suffix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/suffix), [range](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md), [pad](Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md), and [speak-as](Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md)
- [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md), [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md), [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
- [symbols()](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols): the functional notation for creating anonymous counter styles
