---
title: 'MDN — CSSFontPaletteValuesRule: basePalette property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/basePalette
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 29aba0c73dc3d7b0593b4b1301b84a1c9d600763b199980032396c3eedd56380
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — CSSFontPaletteValuesRule: basePalette property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFontPaletteValuesRule](Web-API-CSSFontPaletteValuesRule--402ebf54ef.md) · [Document: getElementById() method](Web-API-Document-getElementById--c9318a2dca.md) · [`@font-palette-values` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) · [`base-palette` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/basePalette) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontpalettevaluesrule/basepalette/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontpalettevaluesrule/basepalette/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CSSFontPaletteValuesRule.basePalette`

## Reference text

The read-only **`basePalette`** property of the [CSSFontPaletteValuesRule](Web-API-CSSFontPaletteValuesRule--402ebf54ef.md) interface indicates the base palette associated with the rule.

## Value

A string that can be one of the following color values:

- `light`
  - : Matches the first palette in the font file that is marked as applicable to a light background, that is, _close to white_. If there is no palette in the font or if no palette has the required metadata, the value is equivalent to `"0"`, that is, the first palette in the font.
- `dark`
  - : Matches the first palette in the font file that is marked as applicable to a dark background, that is, _close to black_. If there is no palette in the font or if no palette has the required metadata, the value is equivalent to `"0"`, that is, the first palette in the font.
- a string containing an index (like `"0"`, `"1"`, …)
  - : Matches the palette corresponding to the index. The first palette corresponds to `"0"`.

## Examples

### Read the associated base palette

The MDN [live sample](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Page_structures/Live_samples) infrastructure combines all the CSS blocks in the example into a single inline style with the id `css-output`, so we first use [document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md) to find that sheet. `rules[2]` returns the first [CSSFontPaletteValuesRule](Web-API-CSSFontPaletteValuesRule--402ebf54ef.md) object, and `rules[3]` the second one.

#### HTML

```html
<h2>default base-palette</h2>
<h2 class="two">base-palette at index 2</h2>
<h2 class="five">base-palette at index 5</h2>
<pre id="log"></pre>
```

#### CSS

```css
@import "https://fonts.googleapis.com/css2?family=Nabla&display=swap";

h2 {
  font-family: "Nabla", fantasy;
}

@font-palette-values --two {
  font-family: "Nabla";
  base-palette: 2;
}

@font-palette-values --five {
  font-family: "Nabla";
  base-palette: 5;
}

.two {
  font-palette: --two;
}

.five {
  font-palette: --five;
}
```

#### JavaScript

```js
const log = document.getElementById("log");

const rules = document.getElementById("css-output").sheet.cssRules;
const twoRule = rules[2]; // A CSSFontPaletteValuesRule interface
const fiveRule = rules[3]; // A CSSFontPaletteValuesRule interface

log.textContent = `The ${twoRule.name} @font-palette-values base palette is: ${twoRule.basePalette}\n`;
log.textContent += `The ${fiveRule.name} @font-palette-values base palette is: ${fiveRule.basePalette}`;
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/basePalette)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/basePalette)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/basePalette)

## See also

- [@font-palette-values](../web-css/Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rule
- [base-palette](../web-css/Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md) descriptor
