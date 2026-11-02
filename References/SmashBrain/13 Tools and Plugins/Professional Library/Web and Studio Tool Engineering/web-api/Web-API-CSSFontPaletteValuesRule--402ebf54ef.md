---
title: MDN — CSSFontPaletteValuesRule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 43df6088a7d83621fa61317894d9fd052d49db64b059a067363b9f5b39e546ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
---

# MDN — CSSFontPaletteValuesRule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFontPaletteValuesRule: basePalette property](Web-API-CSSFontPaletteValuesRule-basePalette--b0a47d4503.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [Document: getElementById() method](Web-API-Document-getElementById--c9318a2dca.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@font-palette-values` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) · [`@import` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontpalettevaluesrule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontpalettevaluesrule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSFontPaletteValuesRule`

## Reference text

The **`CSSFontPaletteValuesRule`** interface represents an [@font-palette-values](../web-css/Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule)

## Instance properties

_Inherits properties from its ancestor [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

- [CSSFontPaletteValuesRule.name](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/name) *[read-only]*
  - : A string with the name of the font palette.
- [CSSFontPaletteValuesRule.fontFamily](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/fontFamily) *[read-only]*
  - : A string indicating the font families on which the rule has to be applied.
- [CSSFontPaletteValuesRule.basePalette](Web-API-CSSFontPaletteValuesRule-basePalette--b0a47d4503.md) *[read-only]*
  - : A string indicating the base palette associated with the rule.
- [CSSFontPaletteValuesRule.overrideColors](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/overrideColors) *[read-only]*
  - : A string indicating the colors of the base palette that are overwritten and the new colors.

## Instance methods

_Inherits methods from its ancestor [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

## Examples

### Read associated font family using CSSOM

This example first defines an [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) and an [@font-palette-values](../web-css/Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rule. Then it reads the [@font-palette-values](../web-css/Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) rule and displays its name. The MDN [live sample](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Page_structures/Live_samples) infrastructure combines all the CSS blocks in the example into a single inline style with the id `css-output`, so we first use [document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md) to find that sheet. The palette will be the second [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) in that stylesheet. So, `rules[1]` returns a `CSSFontPaletteValuesRule` object, from which we can access `fontFamily`.

#### HTML

```html
<pre id="log">The @font-palette-values at-rule font families:</pre>
```

#### CSS

```css
@import "https://fonts.googleapis.com/css2?family=Bungee+Spice";

@font-palette-values --Alternate {
  font-family: "Bungee Spice";
  override-colors:
    0 #00ffbb,
    1 #007744;
}

.alternate {
  font-palette: --Alternate;
}
```

#### JavaScript

```js
const log = document.getElementById("log");

const rules = document.getElementById("css-output").sheet.cssRules;
const fontPaletteValuesRule = rules[1]; // aA CSSFontPaletteValuesRule interface
log.textContent += ` ${fontPaletteValuesRule.fontFamily}`;
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule)

## See also

- [@font-palette-values](../web-css/Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md)
