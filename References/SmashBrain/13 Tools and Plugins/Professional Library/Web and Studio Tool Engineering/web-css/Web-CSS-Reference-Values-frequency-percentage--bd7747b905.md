---
title: MDN — `<frequency-percentage>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/frequency-percentage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d3456f20f55bc078feb19c75ed43c10862a49a079a610bc54dbd54f3cdb5476c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — `<frequency-percentage>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [`calc()` CSS function](Web-CSS-Reference-Values-calc--245cca13e0.md) · [`<frequency>` CSS type](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md) · [`<percentage>` CSS type](Web-CSS-Reference-Values-percentage--0da59b43b6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/frequency-percentage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/frequency-percentage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/frequency-percentage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-values/#typedef-frequency-percentage`

## Reference text

The **`<frequency-percentage>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a value that can be either a [frequency](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md) or a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md). Frequency values, e.g., the pitch of a speaking voice, are not currently used in any CSS properties.

## Syntax

The value of a `<frequency-percentage>` is either a [frequency](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md) or a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md); see their individual reference pages for details about their syntaxes.

## Description

### Use in calc()

Where a `<frequency-percentage>` is specified as an allowable type, this means that the percentage resolves to a frequency and therefore can be used in a [`calc()`](Web-CSS-Reference-Values-calc--245cca13e0.md) expression.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/frequency-percentage)

## Examples

### Valid percentage values

```plain example-good
90% Positive percentage
+90% Positive percentage with leading +
-90% Negative percentage — not valid for all properties that use percentages
```

### Invalid percentage values

```plain example-bad
90 % No space is allowed between the number and the unit
```

### Valid frequency values

```plain example-good
12Hz     Positive integer
4.3Hz    Non-integer
14KhZ    The unit is case-insensitive, though non-SI capitalization is not recommended.
+0Hz     Zero, with a leading + and a unit
-0kHz    Zero, with a leading - and a unit
```

### Invalid frequency values

```plain example-bad
12.0     This is a <number>, not an <frequency>, because it is missing a unit.
7 Hz     No space is allowed between the number and the unit.
0        Although unitless zero is an allowable <length>, it's an invalid <frequency>.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/frequency-percentage)

## Browser compatibility

Currently, no browsers support this feature.

## See also

- [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)
- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
- Related CSS data types:
  - [&lt;frequency&gt;](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md)
  - [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
