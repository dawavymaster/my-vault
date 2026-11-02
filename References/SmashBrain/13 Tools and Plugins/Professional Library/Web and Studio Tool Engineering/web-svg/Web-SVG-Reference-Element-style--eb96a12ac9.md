---
title: MDN — <style>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77b9f05dee18616eea1353382012d1dd0e07437799faa6c925b82491b0294e74
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — <style>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGStyleElement](../web-api/Web-API-SVGStyleElement--b82728e613.md) · [`@media` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`<string>` CSS type](../web-css/Web-CSS-Reference-Values-string--e0166458c2.md) · [`rel="alternate stylesheet"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-alternate_stylesheet--489939d126.md) · [`<style>` HTML style information element](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.style`

## Reference text

The **`<style>`** [SVG](Web-SVG--08f1599d21.md) element allows style sheets to be embedded directly within SVG content.

> [!NOTE]
> SVG's `style` element has the same attributes as the corresponding element in HTML (see HTML's [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element).

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/style)

## Attributes

- [type](Web-SVG-Reference-Attribute-type--363e247f95.md)
  - : This attribute defines type of the style sheet language to use as a media type string.
    _Value type_: [**`<media-type>`**](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type); _Default value_: `text/css`; _Animatable_: **no**
- [media](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/media)
  - : This attribute defines to which [media](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) the style applies.
    _Value type_: [**`<media-query-list>`**](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md); _Default value_: `all`; _Animatable_: **no**
- [title](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/title)
  - : This attribute is the title of the style sheet which can be used to switch between [alternate style sheets](../web-html/Web-HTML-Reference-Attributes-rel-alternate_stylesheet--489939d126.md).
    _Value type_: [**`<string>`**](../web-css/Web-CSS-Reference-Values-string--e0166458c2.md); _Default value_: _none_; _Animatable_: **no**

## DOM Interface

This element implements the [SVGStyleElement](../web-api/Web-API-SVGStyleElement--b82728e613.md) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 10 10" xmlns="http://www.w3.org/2000/svg">
  <style>
    circle {
      fill: gold;
      stroke: maroon;
      stroke-width: 2px;
    }
  </style>

  <circle cx="5" cy="5" r="4" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/style)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/style)

## See also

- [&lt;style&gt; element in HTML](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md)
