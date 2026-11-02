---
title: MDN — `element()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/element
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ba2ba8ce31e8518dfa7b20b046ab0f7c7aa268a595afc0679f0d348c5d127288
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 225
upstream_status:
- experimental
---

# MDN — `element()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`cross-fade()` CSS function](Web-CSS-Reference-Values-cross-fade--5da987d3ce.md) · [`<gradient>` CSS type](Web-CSS-Reference-Values-gradient--e8134947df.md) · [`image()` CSS function](Web-CSS-Reference-Values-image-image--1ede4ac113.md) · [`image-set()` CSS function](Web-CSS-Reference-Values-image-image-set--14c423eecc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/element) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/element/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/element/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.image.element`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/element)

The **`element()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) defines an [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value generated from an arbitrary HTML element. This image is live, meaning that if the HTML element is changed, the CSS properties using the resulting value are automatically updated.

A particularly useful scenario for using this would be to render an image in an HTML [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element, then use that as a background.

On Gecko browsers, you can use the non-standard [document.mozSetImageElement()](https://developer.mozilla.org/en-US/docs/Web/API/document/mozSetImageElement) method to change the element being used as the background for a given CSS background element.

## Syntax

```css
element(id)
```

where:

- _id_
  - : The ID of an element to use as the background, specified using the HTML attribute #_id_ on the element.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/element)

## Examples

These examples work in builds of Firefox that support `-moz-element()`.

### A somewhat realistic example

This example uses a hidden [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) as a background. The background element uses a gradient, but also includes text that is rendered as part of the background.

```html
<div id="target-box">
  <p>This box uses the element with the #my-background ID as its background!</p>
</div>

<div id="background-container">
  <div id="my-background">
    <p>This text is part of the background. Cool, huh?</p>
  </div>
</div>
```

```css
#target-box {
  width: 400px;
  height: 400px;
  background: -moz-element(#my-background) no-repeat;
}

#background-container {
  overflow: hidden;
  height: 0;
}

#my-background {
  width: 1024px;
  height: 1024px;
  background-image: linear-gradient(to right, red, orange, yellow, white);
}

#my-background p {
  transform-origin: 0 0;
  rotate: 45deg;
  color: white;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/element)

The [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element with the ID "my-background" is used as the background for the content including the paragraph "This box uses the element with the #my-background ID as its background!".

### Page Preview

This [example based on Vincent De Oliveira's](https://iamvdo.me/en/blog/css-element-function) creates a preview of the `<div id="css-source">` inside `<div id="css-result">`.

#### HTML

```html
<div id="css-source">
  <h1>Page Preview</h1>
</div>
<div id="css-result"></div>
```

#### CSS

```css
#css-result {
  background: -moz-element(#css-source) no-repeat;
  width: 256px;
  height: 32px;
  background-size: 80%;
  border: dashed;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/element)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/element)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/element)

## See also

- [image()](Web-CSS-Reference-Values-image-image--1ede4ac113.md)
- [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md)
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md)
- [cross-fade()](Web-CSS-Reference-Values-cross-fade--5da987d3ce.md)
- [document.mozSetImageElement()](https://developer.mozilla.org/en-US/docs/Web/API/document/mozSetImageElement)
