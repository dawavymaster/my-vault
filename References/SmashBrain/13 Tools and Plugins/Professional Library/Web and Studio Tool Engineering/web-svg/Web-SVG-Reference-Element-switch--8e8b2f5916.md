---
title: MDN — <switch>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/switch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 602dad508c47151d6e3420783577e1c47de15aecf4b3474a6230d6098bd4305f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — <switch>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [requiredExtensions](Web-SVG-Reference-Attribute-requiredExtensions--47d7f6e046.md) · [systemLanguage](Web-SVG-Reference-Attribute-systemLanguage--fc4c028372.md) · [<g>](Web-SVG-Reference-Element-g--49134b8073.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/switch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/switch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/switch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.switch`

## Reference text

The **`<switch>`** [SVG](Web-SVG--08f1599d21.md) element evaluates any [requiredExtensions](Web-SVG-Reference-Attribute-requiredExtensions--47d7f6e046.md) and [systemLanguage](Web-SVG-Reference-Attribute-systemLanguage--fc4c028372.md) attributes on its direct child elements in order, and then renders the first child where these attributes evaluate to true.

Other direct children will be bypassed and therefore not rendered. If a child element is a container element, like [g](Web-SVG-Reference-Element-g--49134b8073.md), then its subtree is also processed/rendered or bypassed/not rendered.

> [!NOTE]
> The `display` and `visibility` properties have no effect on `<switch>` element processing. In particular, setting `display:none` on a child has no effect on the true/false testing for `<switch>` processing.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/switch)

## Attributes

- [requiredExtensions](Web-SVG-Reference-Attribute-requiredExtensions--47d7f6e046.md)
  - : A space-separated list of URL values referencing the language extensions the user agent must support for the element to be rendered.

- [systemLanguage](Web-SVG-Reference-Attribute-systemLanguage--fc4c028372.md)
  - : A comma-separated list of supported [language tags](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag).

## DOM Interface

This element implements the [SVGSwitchElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGSwitchElement) interface.

## Examples

This example demonstrates showing different text content depending on the browser's language settings. The `<switch>` element will display the first of its child elements whose [systemLanguage](Web-SVG-Reference-Attribute-systemLanguage--fc4c028372.md) attribute matches the user's language, or the fallback element with no `systemLanguage` attribute if none of them match.

```html
<svg viewBox="0 -20 100 50">
  <switch>
    <text systemLanguage="ar">مرحبا</text>
    <text systemLanguage="de,nl">Hallo!</text>
    <text systemLanguage="en-us">Howdy!</text>
    <text systemLanguage="en-gb">Wotcha!</text>
    <text systemLanguage="en-au">G'day!</text>
    <text systemLanguage="en">Hello!</text>
    <text systemLanguage="es">Hola!</text>
    <text systemLanguage="fr">Bonjour!</text>
    <text systemLanguage="ja">こんにちは</text>
    <text systemLanguage="ru">Привет!</text>
    <text requiredExtensions="http://example.org/lang/ext/emoji">☺</text>
  </switch>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/switch)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/switch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/switch)

## See also

- [requiredExtensions](Web-SVG-Reference-Attribute-requiredExtensions--47d7f6e046.md)
- [systemLanguage](Web-SVG-Reference-Attribute-systemLanguage--fc4c028372.md)
