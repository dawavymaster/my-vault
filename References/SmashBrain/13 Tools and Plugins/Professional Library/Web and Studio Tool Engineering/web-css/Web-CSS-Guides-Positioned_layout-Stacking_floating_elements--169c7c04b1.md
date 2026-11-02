---
title: MDN — Stacking floating elements
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_floating_elements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 619eed63a32d5c4a4b9ccd07ce2d9f4dd43446fde8c306e21a399923e96e45fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
---

# MDN — Stacking floating elements

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) · [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) · [Stacking without the z-index property](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md) · [Understanding z-index](Web-CSS-Guides-Positioned_layout-Understanding_z-index--8a1e2f1ba1.md) · [Using z-index](Web-CSS-Guides-Positioned_layout-Using_z-index--8b6f2f0740.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_floating_elements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/stacking_floating_elements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/stacking_floating_elements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

For floating elements, the stacking order is a bit different. Floating elements are placed between non-positioned elements and positioned elements:

1. The background and borders of the root element.
2. Descendant non-positioned elements, in order of appearance in the HTML.
3. _Floating elements_.
4. Descendant positioned elements, in order of appearance in the HTML.

See [types of positioning](Web-CSS-Reference-Properties-position--eb23718820.md) for an explanation of positioned and non-positioned elements.

> [!NOTE]
> If an `opacity` value is applied to a non-positioned element (i.e., DIV #4 in the example below), something strange happens: the background and border of that block pop up above the floating blocks and the positioned blocks. This is due to a peculiar part of the specification: applying an `opacity` value creates a new stacking context (see [What No One Told You About Z-Index](https://philipwalton.com/articles/what-no-one-told-you-about-z-index/)).

## Example

You can see in this example that the background and border of the non-positioned element (DIV #4) is completely unaffected by floating elements, but the content is affected. This happens according to standard float behavior which can be shown with a rule added to the above list:

1. The background and borders of the root element.
2. Descendant non-positioned elements, in order of appearance in the HTML.
3. Floating elements.
4. _Descendant non-positioned inline elements_.
5. Descendant positioned elements, in order of appearance in the HTML.

### HTML

```html
<div id="abs1"><strong>DIV #1</strong><br />position: absolute;</div>

<div id="flo1"><strong>DIV #2</strong><br />float: left;</div>

<div id="flo2"><strong>DIV #3</strong><br />float: right;</div>

<br />

<div id="sta1"><strong>DIV #4</strong><br />no positioning</div>

<div id="abs2"><strong>DIV #5</strong><br />position: absolute;</div>

<div id="rel1"><strong>DIV #6</strong><br />position: relative;</div>
```

### CSS

```css
div {
  padding: 10px;
  text-align: center;
}

strong {
  font-family: sans-serif;
}

#abs1 {
  position: absolute;
  width: 150px;
  height: 200px;
  top: 10px;
  right: 140px;
  border: 1px dashed #990000;
  background-color: #ffdddd;
}

#sta1 {
  height: 100px;
  border: 1px dashed #999966;
  background-color: #ffffcc;
  margin: 0px 10px;
  text-align: left;
}

#flo1 {
  margin: 0px 10px 0px 20px;
  float: left;
  width: 150px;
  height: 200px;
  border: 1px dashed #009900;
  background-color: #ccffcc;
}

#flo2 {
  margin: 0px 20px 0px 10px;
  float: right;
  width: 150px;
  height: 200px;
  border: 1px dashed #009900;
  background-color: #ccffcc;
}

#abs2 {
  position: absolute;
  width: 150px;
  height: 100px;
  top: 80px;
  left: 100px;
  border: 1px dashed #999900;
  background-color: #ffdddd;
}

#rel1 {
  position: relative;
  border: 1px dashed #999966;
  background-color: #ccffff;
  margin: 0px 10px;
  text-align: left;
}
```

## Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_floating_elements)

## See also

- [Understanding z-index](Web-CSS-Guides-Positioned_layout-Understanding_z-index--8a1e2f1ba1.md)
- [Stacking without the `z-index` property](Web-CSS-Guides-Positioned_layout-Stacking_without_z-index--2b0b9e0bed.md)
- [Using z-index](Web-CSS-Guides-Positioned_layout-Using_z-index--8b6f2f0740.md)
- [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
