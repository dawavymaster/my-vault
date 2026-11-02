---
title: MDN — `<calc-sum>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc-sum
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d34a2ce39d39abb65f78873600787bfdd4dcadd9cbdbc6e4ae20999e98125226
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — `<calc-sum>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic math in JavaScript — numbers and operators](../learn_web_development/Learn_web_development-Core-Scripting-Math--3066a47384.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<angle>` CSS type](Web-CSS-Reference-Values-angle--351b81e429.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc-sum) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/calc-sum/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/calc-sum/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-values/#typedef-calc-sum`

## Reference text

The **`<calc-sum>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents an expression which performs a calculation in any [CSS math function](Web-CSS-Reference-Values-Functions--3a99218b28.md). The expression executes a basic arithmetic operation of addition and subtraction between two values.

## Syntax

The `<calc-sum>` type defines two numeric values and one of the following [arithmetic operators](../learn_web_development/Learn_web_development-Core-Scripting-Math--3066a47384.md) between them.

- `+`
  - : Adds two numbers together.

- `-`
  - : Subtracts the right number from the left.

### Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc-sum)

## Description

The operands in the expression may be any [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) syntax value. You can use [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md), [&lt;frequency&gt;](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md), [angle](Web-CSS-Reference-Values-angle--351b81e429.md), [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md), [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md), [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), or [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md).

The two operands' types must be consistent. For lengths, you can't use `0` to mean `0px` (or another length unit). Instead, you must add an explicit unit: `margin-top: calc(0px + 20px);` is valid, while `margin-top: calc(0 + 20px);` is invalid. Percentage value types are resolved based on the context. For example, `margin-top: calc(50% + 20px);` is valid because `margin-top` resolves percentages to lengths.

Including [CSS variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) in `calc-sum` expressions is also allowed. The following code `calc(10px + var(--variable))`, is a valid expression.

The `+` and `-` operators **must be surrounded by [whitespace](https://developer.mozilla.org/en-US/docs/Glossary/whitespace)**. For instance, `calc(50% -8px)` will be parsed as "a percentage followed by a negative length" — which is an invalid expression — while `calc(50% - 8px)` is "a percentage followed by a subtraction operator and a length". Likewise, `calc(8px + -50%)` is treated as "a length followed by an addition operator and a negative percentage".

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc-sum)

## See also

- [&lt;calc-product&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/calc-product)
- [&lt;calc-value&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/calc-value)
- [&lt;calc-keyword&gt;](Web-CSS-Reference-Values-calc-keyword--f27026ea1f.md)
