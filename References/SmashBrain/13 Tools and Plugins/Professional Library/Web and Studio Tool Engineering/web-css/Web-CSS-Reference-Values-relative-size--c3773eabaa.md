---
title: MDN — `<relative-size>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/relative-size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 94ccb8467befd47c453b6ee62e98772cd01d5a1bd617d783f216f3d73013c985
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — `<relative-size>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md) · [`font` CSS property](Web-CSS-Reference-Properties-font--e07e78ca0d.md) · [`font-size` CSS property](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [`<absolute-size>` CSS type](Web-CSS-Reference-Values-absolute-size--c81f89cf57.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/relative-size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/relative-size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/relative-size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-fonts/#valdef-font-size-relative-size`

## Reference text

The **`<relative-size>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) describes relative size keywords. The `<relative-size>` keywords define a size relative to the computed size of the parent element. This data type is used in the [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) shorthand and [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) properties.

## Syntax

```plain
<relative-size> = smaller | larger
```

### Values

The `<relative-size>` data type is defined using a keyword value chosen from the list below.

- `smaller`
  - : A relative size one size smaller than the inherited size.

- `larger`
  - : A relative size one size larger than the inherited size.

## Description

The `<relative-size>` keywords are relative to the current size of the element. If the inherited size is defined using an [absolute-size](Web-CSS-Reference-Values-absolute-size--c81f89cf57.md) keyword, the `<relative-size>` value equates to the adjacent size in the [`<absolute-size>` table](Web-CSS-Reference-Values-absolute-size--c81f89cf57.md). Otherwise, the relative increase or decrease in size is between 120% and 150%.

## Examples

### Comparing the keyword values

```html
<ul>
  <li class="smaller">font-size: smaller;</li>
  <li>font-size is not specified</li>
  <li class="larger">font-size: larger;</li>
</ul>
```

```css
li {
  margin-bottom: 0.3em;
}
.smaller {
  font-size: smaller;
}
.larger {
  font-size: larger;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/relative-size)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/relative-size)

## See also

- CSS [absolute-size](Web-CSS-Reference-Values-absolute-size--c81f89cf57.md) data type
- CSS [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) and [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) properties
- [CSS fonts](Web-CSS-Guides-Fonts--8c2bae9eac.md) module
