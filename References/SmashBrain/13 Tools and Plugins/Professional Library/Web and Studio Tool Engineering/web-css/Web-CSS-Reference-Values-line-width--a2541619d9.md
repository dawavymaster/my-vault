---
title: MDN — `<line-width>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6e95b1eaf7b83e709e18de0a33ff098d8f5695033e8e314012637e00245d01d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — `<line-width>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) · [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`border-block` CSS property](Web-CSS-Reference-Properties-border-block--ef07351146.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/line-width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/line-width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.line-width`
- spec-urls: `https://drafts.csswg.org/css-backgrounds/#typedef-line-width`

## Reference text

The **`<line-width>`** [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) value type represents the length or keyword value that defines the width of a line, or the lack of a line. The `<line-width>` keyword values are used in the following longhand and shorthand properties:

- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md)
- [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md), [border-block-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-width)
- [border-block-end](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md), [border-block-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-width)
- [border-block-start](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md), [border-block-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-width)
- [border-bottom](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md), [border-bottom-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width)
- [border-inline](Web-CSS-Reference-Properties-border-inline--9115bf9977.md), [border-inline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-width)
- [border-inline-end](Web-CSS-Reference-Properties-border-inline-end--43b4c2cc49.md), [border-inline-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-width)
- [border-inline-start](Web-CSS-Reference-Properties-border-inline-start--49faa0fb13.md), [border-inline-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-width)
- [border-left](Web-CSS-Reference-Properties-border-left--440e8723b7.md), [border-left-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-width)
- [border-right](Web-CSS-Reference-Properties-border-right--4eb87e0ae5.md), [border-right-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-width)
- [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md), [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width)
- [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md), [column-rule-width](Web-CSS-Reference-Properties-column-rule-width--7227ff008e.md)
- [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md), [row-rule-width](Web-CSS-Reference-Properties-row-rule-width--36236e9928.md)
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md), [rule-width](Web-CSS-Reference-Properties-rule-width--c4751ddb34.md)
- [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md), [outline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-width)

## Syntax

### Values

The `<line-width>` type is specified using either `<length>` or a keyword:

- `<length>`
  - : A non-negative [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md).
- `hairline`
  - : Represents a "just visible" line that is less than or equal to `1px`.
- `thin`
  - : Same as `1px`.
- `medium`
  - : Same as `3px`.
- `thick`
  - : Same as `5px`.

## Formal syntax

[MDN CSSSyntaxRaw](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-width)

## Examples

### Defining a line width

This example demonstrates all the `<line-width>` keyword values, along with a `<length>` value.

#### HTML

We include five boxes within a [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element.

```html
<section>
  <div data-width="hairline">hairline</div>
  <div data-width="thin">thin</div>
  <div data-width="medium">medium</div>
  <div data-width="thick">thick</div>
  <div data-width="10px">10px</div>
</section>
```

#### CSS

We style all the elements to be identical, then set the [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) based on the element's `data-width` attribute.

```css
section {
  display: flex;
  gap: 10px;
}
div {
  flex: 0 0 15%;
  border-style: solid;
  border-color: purple;
  text-align: center;
}
[data-width="hairline"] {
  border-width: hairline;
}

[data-width="thin"] {
  border-width: thin;
}

[data-width="medium"] {
  border-width: medium;
}

[data-width="thick"] {
  border-width: thick;
}

[data-width="10px"] {
  border-width: 10px;
}
```

```css hidden
@supports not (border-width: hairline) {
  body::before {
    content: "Your browser does not support the 'hairline' value.";
    color: black;
    background-color: #ffcd33;
    display: block;
    width: 100%;
    text-align: center;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-width)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-width)

## See also

- [line-style](Web-CSS-Reference-Values-line-style--96012eb5b5.md) data type
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
- [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) module
- [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module
