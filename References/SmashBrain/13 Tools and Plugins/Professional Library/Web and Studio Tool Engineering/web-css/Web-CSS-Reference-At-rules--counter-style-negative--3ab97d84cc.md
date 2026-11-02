---
title: MDN — `negative` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/negative
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dba2437a620b432a3fbcdd0f76d54decbd851d9c8bebd500562832a5c3df8949
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 331
---

# MDN — `negative` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`additive-symbols` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md) · [`fallback` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md) · [`pad` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/negative) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/negative/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/negative/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.counter-style.negative`

## Reference text

The **`negative`** descriptor of the [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) at-rule lets you define how negative counter values are represented when defining custom counter styles. The value of the `negative` descriptor defines the symbols to be added before and after the counter representation when the counter's value is negative.

## Syntax

```css
/* One <symbol> value */
negative: "--"; /* Adds '--' before if counter value is negative */

/* Two <symbol> values */
negative: "(" ")"; /* Adds '(- before and ')' after if counter value is negative */
```

### Values

The `negative` descriptor accepts up to two [`<symbol>`](Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md) values.

- `<symbol>`
  - : If only one value is specified, it is added before the counter representation when the counter is negative. If two values are specified, the first one is added before and the second one is added after the counter representation when the counter is negative.

## Description

If the counter value is negative, the specified `<symbol>` for the `negative` descriptor is added before the counter representation, replacing the default `-` for negative values. The second `<symbol>`, if specified, is added after the counter representation.

The `negative` descriptor is relevant in two cases: if counter styles have the `system` value of `symbolic`, `alphabetic`, `numeric`, and `additive` and the count is negative; and if `system` value is `extends` and the extended counter style itself uses a negative sign. For systems that don't support negative counter values, specifying the `negative` descriptor has no effect and is ignored.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/negative)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/negative)

## Examples

### Rendering negative counters

This example [extends](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md) the [`decimal`](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) list style. The `negative` descriptor is used to add `(-` and `)` before and after negative counter values.

#### HTML

```html
<ol start="-3">
  <li>Negative three</li>
  <li>Negative two</li>
  <li>Negative one</li>
  <li>Zero</li>
  <li>One</li>
</ol>
```

#### CSS

```css
@counter-style neg {
  system: extends decimal;
  negative: "(-" ")";
  suffix: ": ";
}

ol {
  list-style: neg;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/negative)

The prefix and suffix listed as the value of the `negative` descriptor are only added to the marker when the counter value is less than zero.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/negative)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/negative)

## See also

- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) descriptors: [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md), [symbols](Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md), [additive-symbols](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md), [prefix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/prefix), [suffix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/suffix), [range](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md), [pad](Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md), [speak-as](Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md), [fallback](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md)
- List style properties: [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md), [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md), [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
- [symbols()](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols) function to create anonymous counter styles
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
