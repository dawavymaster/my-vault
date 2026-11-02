---
title: MDN — `size` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@page/size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b913651fd235d42199adffc5cec9f54780cc3d0553670cf6406da00b60f4a11a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 366
---

# MDN — `size` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@page` CSS at-rule](Web-CSS-Reference-At-rules--page--b685b777e3.md) · [`<length>` CSS type](Web-CSS-Reference-Values-length--3aea6e399e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@page/size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@page/size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@page/size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.page.size`

## Reference text

The **`size`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) descriptor, used with the [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md) at-rule, defines the size and orientation of the box which is used to represent a page. Most of the time, this size corresponds to the target size of the printed page if applicable.

Size may either be defined with a "scalable" keyword (in this case the page will fill the available dimensions) or with absolute dimensions.

## Syntax

```css
/* Keyword values for scalable size */
size: auto;
size: portrait;
size: landscape;

/* <length> values */
/* 1 value: height = width */
size: 6in;

/* 2 values: width then height */
size: 4in 6in;

/* Keyword values for absolute size */
size: A4;
size: B5;
size: JIS-B4;
size: letter;

/* Mixing size and orientation */
size: A4 portrait;
```

### Values

- `auto`
  - : The user agent decides the size of the page. In most cases, the dimensions and orientation of the target sheet are used.
- `landscape`
  - : The content of the page is displayed in landscape mode (i.e., the longest side of the box is horizontal).
- `portrait`
  - : The content of the page is displayed in portrait mode (i.e., the longest side of the box is vertical). This is the default orientation.
- `<length>`
  - : Any length value (see [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)). The first value corresponds to the width of the page box and the second one corresponds to its height. If only one value is provided, it is used for both width and height.
- `<page-size>`
  - : A keyword which may be any of the following values:
    - A5
      - : This matches the standard, ISO dimensions: 148mm x 210mm.
    - A4
      - : This matches the standard, ISO dimensions: 210mm x 297mm. (most frequently used dimensions for personal printing.)
    - A3
      - : This matches the standard, ISO dimensions: 297mm x 420mm.
    - B5
      - : This matches the standard, ISO dimensions: 176mm x 250mm.
    - B4
      - : This matches the standard, ISO dimensions: 250mm x 353mm.
    - JIS-B5
      - : This correspond to the JIS standard dimensions: 182mm x 257mm.
    - JIS-B4
      - : This correspond to the JIS standard dimensions: 257mm x 364mm.
    - letter
      - : This keyword is an equivalent to the dimensions of letter paper in North America i.e., 8.5in x 11in.
    - legal
      - : This keyword is an equivalent to the dimensions of legal papers in North America i.e., 8.5in x 14in.
    - ledger
      - : This keyword is an equivalent to the dimensions of ledger pages in North America i.e., 11in x 17in.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@page/size)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@page/size)

## Examples

### Specifying size and orientation

```css
@page {
  size: A4 landscape;
}
```

### Specifying a custom size

```css
@page {
  size: 4in 6in;
}
```

### Nesting inside a @media rule

```css
@media print {
  @page {
    size: 50mm 150mm;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@page/size)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@page/size)
