---
title: MDN — MathML attribute values
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f6546ef0ee36d12b8a2af42d2821e097e2df88d6c6081680fa4d9a969c1c927d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 263
---

# MDN — MathML attribute values

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`font-size` CSS property](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [CSS data types](../web-css/Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [`<integer>` CSS type](../web-css/Web-CSS-Reference-Values-integer--909c18c811.md) · [`<percentage>` CSS type](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `mathml.attribute_values`

## Reference text

## MathML-specific types

In addition to [CSS data types](../web-css/Web-CSS-Reference-Values-Data_types--2bc94b08f9.md), some MathML attributes accept the following types:

- `<unsigned-integer>`: An [`<integer>`](../web-css/Web-CSS-Reference-Values-integer--909c18c811.md), whose first character is neither U+002D HYPHEN-MINUS character (-) nor U+002B PLUS SIGN (+); for example `1234`.
- `<boolean>`: A string `true` or `false` representing a boolean value.

## Legacy MathML lengths

> [!WARNING]
> These lengths are deprecated. Using them is no longer recommended.

Instead of [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage), MathML used to define its own [type to describe lengths](https://www.w3.org/TR/MathML3/chapter2.html#type.length). Accepted values included non-zero unitless length values (e.g., `5` to mean `500%`), values containing numbers ending with a dot (e.g., `34.px`), or named spaces (e.g., `thinmathspace`). For compatibility reasons, it is recommended to replace non-zero unitless length values with equivalent [percentage](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md) values, to remove unnecessary dots in numbers, and to use the following replacement for named lengths:

```plain
veryverythinmathspace  => 0.05555555555555555em
verythinmathspace      => 0.1111111111111111em
thinmathspace          => 0.16666666666666666em
mediummathspace        => 0.2222222222222222em
thickmathspace         => 0.2777777777777778em
verythickmathspace     => 0.3333333333333333em
veryverythickmathspace => 0.3888888888888889em
```

### Units

| Unit | Description                                                                                                    |
| ---- | -------------------------------------------------------------------------------------------------------------- |
| `em` | [Font-relative](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) unit                                                               |
| `ex` | [Font-relative](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) unit. (The "x"-height of the element, `1ex ≈ 0.5em` in many fonts) |
| `px` | Pixels                                                                                                         |
| `in` | Inches (1 inch = 2.54 centimeters)                                                                             |
| `cm` | Centimeters                                                                                                    |
| `mm` | Millimeters                                                                                                    |
| `pt` | Points (1 point = 1/72 inch)                                                                                   |
| `pc` | Picas (1 pica = 12 points)                                                                                     |
| `%`  | Percentage of the default value.                                                                               |

### Constants

| Constant                         | Value      |
| -------------------------------- | ---------- |
| `veryverythinmathspace`          | 1/18 `em`  |
| `verythinmathspace`              | 2/18 `em`  |
| `thinmathspace`                  | 3/18 `em`  |
| `mediummathspace`                | 4/18 `em`  |
| `thickmathspace`                 | 5/18 `em`  |
| `verythickmathspace`             | 6/18 `em`  |
| `veryverythickmathspace`         | 7/18 `em`  |
| `negativeveryverythinmathspace`  | -1/18 `em` |
| `negativeverythinmathspace`      | -2/18 `em` |
| `negativethinmathspace`          | -3/18 `em` |
| `negativemediummathspace`        | -4/18 `em` |
| `negativethickmathspace`         | -5/18 `em` |
| `negativeverythickmathspace`     | -6/18 `em` |
| `negativeveryverythickmathspace` | -7/18 `em` |

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Values)
