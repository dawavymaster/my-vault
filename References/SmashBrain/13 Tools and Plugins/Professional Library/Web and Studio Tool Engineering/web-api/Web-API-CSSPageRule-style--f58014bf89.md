---
title: 'MDN — CSSPageRule: style property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule/style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa397f280ca0052ed8e4139326bf05114f4368df409e84f2067e2bd1be8170f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
---

# MDN — CSSPageRule: style property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSPageDescriptors](Web-API-CSSPageDescriptors--163eb195c1.md) · [CSSPageRule](Web-API-CSSPageRule--43caab0b86.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSSStyleDeclaration: setProperty() method](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md) · [Document: getElementById() method](Web-API-Document-getElementById--c9318a2dca.md) · [`@page` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule/style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspagerule/style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspagerule/style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CSSPageRule.style`

## Reference text

The read-only **`style`** property of the [CSSPageRule](Web-API-CSSPageRule--43caab0b86.md) interface contains a [CSSPageDescriptors](Web-API-CSSPageDescriptors--163eb195c1.md) object representing the descriptors available in the [@page](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md) rule's body.

## Value

A [CSSPageDescriptors](Web-API-CSSPageDescriptors--163eb195c1.md) object.

> [!NOTE]
> Earlier versions of the specification defined this property as a [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md).
> Check the compatibility data below for your browser.

Although the `style` property itself is read-only in the sense that you can't replace the `CSSPageDescriptors` object, you can still assign to the `style` property directly, which is equivalent to assigning to its [cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText) property. You can also modify the `CSSPageDescriptors` object using the [setProperty()](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md) and [removeProperty()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/removeProperty) methods.

## Examples

### Inspecting a page rule

This example uses the Web API to inspect the content of a [@page](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md) rule.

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

```css hidden
#log {
  height: 230px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### CSS

Below we define styles for the page using a [@page](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md) rule.
We assign different values for each margin property using the `margin` shorthand, and also specify the `size`.
We don't set the `page-orientation`.
This allows us to see how the properties map in the Web API object.

```css
@page {
  margin: 1cm 2px 3px 4px;
  /* page-orientation: upright; */
  size: A4;
}
```

#### JavaScript

The MDN [live sample](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Page_structures/Live_samples) infrastructure combines all the CSS blocks in the example into a single inline style with the id `css-output`, so we first use [document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md) to find that sheet.

```js
const myRules = document.getElementById("css-output").sheet.cssRules;
```

We then iterate through the rules defined for the live example and match any that are of type `CSSPageRule`, as these correspond to `@page` rules.
For the matching objects we then log the `style` and all its values.

```js
for (const rule of myRules) {
  if (rule instanceof CSSPageRule) {
    log(`${rule.style}`);
    log(`margin: ${rule.style.margin}`);

    // Access properties using CamelCase properties
    log(`marginTop: ${rule.style.marginTop}`);
    log(`marginRight: ${rule.style.marginRight}`);
    log(`marginBottom: ${rule.style.marginBottom}`);
    log(`marginLeft: ${rule.style.marginLeft}`);
    log(`pageOrientation: ${rule.style.pageOrientation}`);

    // Access properties using snake-case properties
    log(`margin-top: ${rule.style["margin-top"]}`);
    log(`margin-right: ${rule.style["margin-right"]}`);
    log(`margin-left: ${rule.style["margin-left"]}`);
    log(`margin-bottom: ${rule.style["margin-bottom"]}`);
    log(`page-orientation: ${rule.style["page-orientation"]}`);

    log(`size: ${rule.style.size}`);
    log("\n");
  }
}
```

#### Results

The results are shown below.
Note that the object should be a `CSSPageDescriptors` to match the current specification, but may be a `CSSStyleDeclaration` in some browsers.
Note also that the corresponding values for properties in camel- and snake-case match each other and the `@page` declaration, and that `page-orientation` is the empty string `""` because it is not defined in `@page`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule/style)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule/style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule/style)
