---
title: MDN — CSSFontFaceDescriptors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceDescriptors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 037d1517b78c6cc0df9f7a068e0d798c2c2e81283c3bae2ba4dab9d44f98bde5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 309
---

# MDN — CSSFontFaceDescriptors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript object basics](../learn_web_development/Learn_web_development-Core-Scripting-Object_basics--7562cec689.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@font-face` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) · [`font-display` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) · [`font-feature-settings` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--font-face-font-feature-settings--a0c4710707.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceDescriptors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontfacedescriptors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontfacedescriptors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSFontFaceDescriptors`

## Reference text

The **`CSSFontFaceDescriptors`** interface represents a CSS declaration block for an [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).

Each descriptor in the body of the corresponding [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) at-rule can be accessed using either its kebab-case property name in [bracket notation](../learn_web_development/Learn_web_development-Core-Scripting-Object_basics--7562cec689.md) or the camel-case version of the property name in [dot notation](../learn_web_development/Learn_web_development-Core-Scripting-Object_basics--7562cec689.md).
For example, you can access the `font-family` CSS descriptor as `style["font-family"]` or `style.fontFamily`, where `style` is a `CSSFontFaceDescriptors` instance.

> [!NOTE]
> The [CSSFontFaceRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceRule) interface represents a [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) at-rule, and the [CSSFontFaceRule.style](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceRule/style) property is an instance of this object.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceDescriptors)

## Instance properties

_Inherits properties from its ancestor [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md)._

The following property names, in kebab-case (accessed using bracket notation) and camel-case (accessed using dot notation), each represent the value of a descriptor in the corresponding `@font-face` at-rule:

- `font-display` or `fontDisplay`
  - : A string representing the value of the [font-display](../web-css/Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) descriptor.
- `font-family` or `fontFamily`
  - : A string representing the value of the [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family) descriptor.
- `font-feature-settings` or `fontFeatureSettings`
  - : A string representing the value of the [font-feature-settings](../web-css/Web-CSS-Reference-At-rules--font-face-font-feature-settings--a0c4710707.md) descriptor.
- `font-stretch` or `fontStretch`
  - : A string representing the value of the [font-stretch](../web-css/Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md) descriptor.
- `font-style` or `fontStyle`
  - : A string representing the value of the [font-style](../web-css/Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md) descriptor.
- `font-weight` or `fontWeight`
  - : A string representing the value of the [font-weight](../web-css/Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md) descriptor.
- `font-width` or `fontWidth`
  - : A string representing the value of the [font-width](../web-css/Web-CSS-Reference-At-rules--font-face-font-width--5dbac628c9.md) descriptor.
- `size-adjust` or `sizeAdjust`
  - : A string representing the value of the [size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/size-adjust) descriptor.
- `src`
  - : A string representing the value of the [src](../web-css/Web-CSS-Reference-At-rules--font-face-src--d9b4737fbe.md) descriptor.
- `unicode-range` or `unicodeRange`
  - : A string representing the value of the [unicode-range](../web-css/Web-CSS-Reference-At-rules--font-face-unicode-range--c102ffd251.md) descriptor.

## Instance methods

_No specific methods; inherits methods from its ancestor [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md)._

## Examples

### Accessing @font-face descriptor values

This example defines a [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) rule and then uses `CSSFontFaceDescriptors` to read back the descriptor values.

#### CSS

```css
@font-face {
  font-family: "MyHelvetica";
  src:
    local("Helvetica Neue Bold"),
    local("HelveticaNeue-Bold"),
    url("MgOpenModernaBold.woff2") format("woff2");
  font-weight: bold;
  font-style: normal;
  font-display: swap;
}
```

```css hidden
#log {
  height: 200px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```html hidden
<pre id="log"></pre>
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

#### JavaScript

```js
const myRules = document.getElementById("css-output").sheet.cssRules;
for (const rule of myRules) {
  if (rule instanceof CSSFontFaceRule) {
    const style = rule.style; // a CSSFontFaceDescriptors
    log(`font-family: ${style.fontFamily}`);
    log(`src: ${style.src}`);
    log(`font-weight: ${style["font-weight"]}`);
    log(`font-style: ${style.fontStyle}`);
    log(`font-display: ${style["font-display"]}`);
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceDescriptors)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceDescriptors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceDescriptors)

## See also

- [CSSFontFaceRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceRule)
- [CSSFontFaceRule.style](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceRule/style)
- [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md)
