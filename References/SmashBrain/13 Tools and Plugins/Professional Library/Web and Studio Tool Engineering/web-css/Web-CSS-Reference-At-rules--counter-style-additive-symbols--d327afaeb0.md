---
title: MDN — `additive-symbols` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/additive-symbols
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aee61ffaa33437bb7f84b521fa54ba45d8996acb51bfeb7dc9629d65a03275d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 334
---

# MDN — `additive-symbols` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`fallback` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md) · [`negative` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-negative--3ab97d84cc.md) · [`pad` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md) · [`range` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/additive-symbols) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/additive-symbols/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/additive-symbols/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.counter-style.additive-symbols`

## Reference text

The **`additive-symbols`** descriptor of the [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) at-rule is used to specify counter symbols when the `@counter-style` [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md) descriptor value is set as `additive`. The additive system is used to construct [sign-value numbering](https://en.wikipedia.org/wiki/Sign-value_notation) systems such as Roman numerals.

## Syntax

```css
/* Single tuple */
additive-symbols: 3 "*";

/* Comma-separated list of tuples */
additive-symbols:
  3 "0",
  2 "\2E\20",
  1 url("symbol.png");

/* Binary counter */
additive-symbols:
  2 "1",
  1 "0";

/* Etruscan (a civilization in ancient Italy) counter  */
additive-symbols:
  100 "𐌟",
  50 "𐌣",
  10 "𐌢",
  5 "𐌡",
  1 "𐌠";
```

### Values

The descriptor accepts a comma-separated list of _additive tuples_ with each tuple consisting of the following two values separated by a space:

- [integer](Web-CSS-Reference-Values-integer--909c18c811.md)
  - : A non-negative integer values specifying the integer weight of the associated symbol value of the tuple.

- [`<symbol>`](Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md)
  - : Specifies the counter symbol to be used for the weight value defined by the associated `<integer>` weight value of the tuple.

> [!NOTE]
> The additive tuples must be specified in order of descending weight; otherwise, the descriptor declaration isn't valid and is ignored.

## Description

The `additive-symbols` descriptor defines a comma-separated list of _additive tuples_. Each _additive tuple_ contains a space-separated non-negative integer and counter symbol. To be valid, the list must be in the descending order of integer. The integer and symbol are concatenated together to form the counter symbol.

When the `system` descriptor value is `cyclic`, `numeric`, `alphabetic`, `symbolic`, or `fixed`, use the [symbols](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols) descriptor instead of `additive-symbols`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/additive-symbols)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/additive-symbols)

## Examples

### Specifying additive symbols

#### HTML

In this example, [system: additive](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md) along with the `additive-symbols` descriptor values specify how numbers should be represented as Roman numerals. The value of each [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) element in the list is converted to a Roman numeral according to the rules defined in [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md).

```html
<ul>
  <li>One</li>
  <li>Two</li>
  <li>Three</li>
  <li>Four</li>
  <li>Five</li>
  <li value="109">109</li>
  <li>110</li>
</ul>
```

#### CSS

```css
@counter-style uppercase-roman {
  system: additive;
  additive-symbols:
    1000 M,
    900 CM,
    500 D,
    400 CD,
    100 C,
    90 XC,
    50 L,
    40 XL,
    10 X,
    9 IX,
    5 V,
    4 IV,
    1 I;
}

ul {
  list-style: uppercase-roman;
  padding-left: 5em;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/additive-symbols)

For the list item with the value of `109`, the numeral `C` represents `100`, and `IX` represents `9`. This generates `CIX` counter for the list item `109`. The next list item automatically gets a value of `110`. The roman numeral `CX` is derived from `C` for `100` and `X` for `10`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/additive-symbols)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/additive-symbols)

## See also

- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) descriptors: [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md), [symbols](Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md), [negative](Web-CSS-Reference-At-rules--counter-style-negative--3ab97d84cc.md), [prefix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/prefix), [suffix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/suffix), [range](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md), [pad](Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md), [speak-as](Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md), [fallback](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md)
- List style properties: [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md), [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md), [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
- [symbols()](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols) function to create anonymous counter styles
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
