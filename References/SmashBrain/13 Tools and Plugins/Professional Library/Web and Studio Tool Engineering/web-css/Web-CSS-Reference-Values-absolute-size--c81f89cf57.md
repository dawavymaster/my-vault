---
title: MDN — `<absolute-size>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/absolute-size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3517f9c87eb6bc0ed577982969347570d4427461b69317f6235ffd88179702d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 510
---

# MDN — `<absolute-size>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md) · [`font` CSS property](Web-CSS-Reference-Properties-font--e07e78ca0d.md) · [`font-size` CSS property](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [`<relative-size>` CSS type](Web-CSS-Reference-Values-relative-size--c3773eabaa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/absolute-size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/absolute-size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/absolute-size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-fonts/#typedef-absolute-size`

## Reference text

The **`<absolute-size>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) describes the absolute size keywords. This data type is used in the [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) shorthand and [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) properties.

The font size keywords are mapped to the deprecated HTML `size` attribute. See the [HTML size attribute](#html_size_attribute) section below.

## Syntax

```plain
<absolute-size> = xx-small | x-small | small | medium | large | x-large | xx-large | xxx-large
```

### Values

The `<absolute-size>` data type is defined using a keyword value chosen from the list below.

- `xx-small`
  - : An absolute size 60% the size of `medium`. Mapped to the deprecated `size="1"`.

- `x-small`
  - : An absolute size 75% the size of `medium`.

- `small`
  - : An absolute size 89% the size of `medium`. Mapped to the deprecated `size="2"`.

- `medium`
  - : A user's preferred font size. This value is used as the reference middle value. Mapped to `size="3"`.

- `large`
  - : An absolute size 20% larger than `medium`. Mapped to the deprecated `size="4"`.

- `x-large`
  - : An absolute size 50% larger than `medium`. Mapped to the deprecated `size="5"`.

- `xx-large`
  - : An absolute size twice the size of `medium`. Mapped to the deprecated `size="6"`.

- `xxx-large`
  - : An absolute size three times the size of `medium`. Mapped to the deprecated `size="7"`.

## Description

Each `<absolute-size>` keyword value is sized relative to the `medium` size and the individual device's characteristics, such as device resolution. User agents maintain a table of font sizes for each font, with the `<absolute-size>` keywords being the index.

In CSS1 (1996), the scaling factor between adjacent keyword value indexes was 1.5, which was too large. In CSS2 (1998), the scaling factor between adjacent keyword value indexes was 1.2, which created issues for the small values. As a single fixed ratio between adjacent absolute-size keywords was found to be problematic, there is no longer a fixed ratio recommendation. The only recommendation to preserve readability is that the smallest font size should not be less than `9px`.

For each `<absolute-size>` keyword value, the following table lists the scaling factor, mapping to [`<h1>` to `<h6>`](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) headings, and mapping to the deprecated [HTML `size` attribute](#html_size_attribute).

| `<absolute-size>`     | xx-small | x-small | small | medium | large | x-large | xx-large | xxx-large |
| --------------------- | -------- | ------- | ----- | ------ | ----- | ------- | -------- | --------- |
| scaling factor        | 3/5      | 3/4     | 8/9   | 1      | 6/5   | 3/2     | 2/1      | 3/1       |
| HTML headings         | h6       |         | h5    | h4     | h3    | h2      | h1       |           |
| HTML `size` attribute | 1        |         | 2     | 3      | 4     | 5       | 6        | 7         |

### HTML size attribute

The `size` attribute to set a font's size in HTML is deprecated. The attribute value was either an integer between `1` and `7` or a relative value. Relative values were an integer preceded by `+` or `-` to increase or decrease the font size, respectively. A value of `+1` meant increasing the `size` by one and `-2` meant decreasing the size by two, with the computed value clamped at a minimum of `1` and a maximum computed value of `7`.

## Examples

### Comparing the keyword values

```html
<ul>
  <li class="xx-small">font-size: xx-small;</li>
  <li class="x-small">font-size: x-small;</li>
  <li class="small">font-size: small;</li>
  <li class="medium">font-size: medium;</li>
  <li class="large">font-size: large;</li>
  <li class="x-large">font-size: x-large;</li>
  <li class="xx-large">font-size: xx-large;</li>
  <li class="xxx-large">font-size: xxx-large;</li>
</ul>
```

```css
li {
  margin-bottom: 0.3em;
}
.xx-small {
  font-size: xx-small;
}
.x-small {
  font-size: x-small;
}
.small {
  font-size: small;
}
.medium {
  font-size: medium;
}
.large {
  font-size: large;
}
.x-large {
  font-size: x-large;
}
.xx-large {
  font-size: xx-large;
}
.xxx-large {
  font-size: xxx-large;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/absolute-size)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/absolute-size)

## See also

- CSS [relative-size](Web-CSS-Reference-Values-relative-size--c3773eabaa.md) data type
- CSS [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) and [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) properties
- [CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md) module
