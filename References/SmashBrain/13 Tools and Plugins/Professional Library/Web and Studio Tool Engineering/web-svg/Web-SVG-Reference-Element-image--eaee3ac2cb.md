---
title: MDN — <image>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/image
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 48fb8a7de97c590fd05b5f165b28ad5d58be2f371d40c0d7a1943f2be8524872
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 488
---

# MDN — <image>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Privacy and the :visited selector](../web-css/Web-CSS-Guides-Selectors-Privacy_and_-visited--16adf5276f.md) · [`:visited` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--visited--df4170ec5a.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [`<object>` HTML external object element](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/image) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/image/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/image/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.image`

## Reference text

The **`<image>`** [SVG](Web-SVG--08f1599d21.md) element includes images inside SVG documents. It can display [raster image](https://developer.mozilla.org/en-US/docs/Glossary/raster%20image) files or other SVG files.

The only image formats SVG software must support are [JPEG](https://developer.mozilla.org/en-US/docs/Glossary/JPEG), [PNG](https://developer.mozilla.org/en-US/docs/Glossary/PNG), and other SVG files. Animated [GIF](https://developer.mozilla.org/en-US/docs/Glossary/GIF) behavior is undefined.

SVG files displayed with `<image>` are [treated as an image](Web-SVG-Guides-SVG_as_an_image--52f4d00795.md): external resources aren't loaded, [:visited](../web-css/Web-CSS-Reference-Selectors--visited--df4170ec5a.md) styles [aren't applied](../web-css/Web-CSS-Guides-Selectors-Privacy_and_-visited--16adf5276f.md), and they cannot be interactive. To include dynamic SVG elements, try [use](Web-SVG-Reference-Element-use--b16e1da4ab.md) with an external URL. To include SVG files and run scripts inside them, try [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) inside of [foreignObject](Web-SVG-Reference-Element-foreignObject--fac76a5834.md).

> [!NOTE]
> The HTML spec defines `<image>` as a synonym for [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) while parsing HTML. This specific element and its behavior only apply inside SVG documents or inline SVGs.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/image)

## Attributes

- [x](Web-SVG-Reference-Attribute-x--a348685381.md)
  - : Positions the image horizontally from the origin.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [y](Web-SVG-Reference-Attribute-y--3af3269b37.md)
  - : Positions the image vertically from the origin.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [width](Web-SVG-Reference-Attribute-width--839b83089b.md)
  - : The width the image renders at. Unlike HTML's `<img>`, this attribute is required.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)
  - : The height the image renders at. Unlike HTML's `<img>`, this attribute is required.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
  - : Points at a URL for the image file.
    _Value type_: **[\<URL>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: _none_; _Animatable_: **no**
- [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md)
  - : Controls how the image is scaled.
    _Value type_: (`none` | `xMinYMin` | `xMidYMin` | `xMaxYMin` | `xMinYMid` | `xMidYMid` | `xMaxYMid` | `xMinYMax` | `xMidYMax` | `xMaxYMax`) (`meet` | `slice`)?; _Default value_: `xMidYMid meet`; _Animatable_: **yes**
- [crossorigin](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/crossorigin)
  - : Defines the value of the credentials flag for CORS requests.
    _Value type_: [ `anonymous` | `use-credentials` ]?; _Default value_: None; _Animatable_: **yes**
- [decoding](Web-SVG-Reference-Attribute-decoding--2810f5f4c2.md)
  - : Provides a hint to the browser as to whether it should perform image decoding synchronously or asynchronously.
    _Value type_: `async | sync | auto`; _Default value_: `auto`; _Animatable_: **yes**
- [fetchpriority](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fetchpriority) *[experimental]* [Upstream template: non-standard_inline]
  - : Provides a hint of the relative priority to use when fetching an external image.
    Allowed values:
    - `high`
      - : Fetches the external image at a high priority relative to other external resources.
    - `low`
      - : Fetches the external image at a low priority relative to other external resources.
    - `auto`
      - : Doesn't set a preference for the fetch priority.
        It is used if no value or an invalid value is set.
        This is the default.
- [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]*
  - : Points at a URL for the image file.
    _Value type_: **[\<URL>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: _none_; _Animatable_: **no**

## DOM Interface

This element implements the [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement) interface.

## Example

Basic rendering of a PNG image in SVG:

### SVG

```html
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <image href="mdn_logo_only_color.png" height="200" width="200" />
</svg>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/image)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/image)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/image)

## See also

- [fetchpriority](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fetchpriority) attribute
