---
title: MDN — CSSPageDescriptors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSPageDescriptors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 88b02377ed3d9eedd5593f3d54acb52130e7b3accc143c61d423ec38b3ff8307
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 533
---

# MDN — CSSPageDescriptors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript object basics](../learn_web_development/Learn_web_development-Core-Scripting-Object_basics--7562cec689.md) · [CSSPageRule: style property](Web-API-CSSPageRule-style--f58014bf89.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@page` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageDescriptors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspagedescriptors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspagedescriptors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSPageDescriptors`

## Reference text

The **`CSSPageDescriptors`** interface represents a CSS declaration block for an [@page](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).

The interface exposes style information and various style-related methods and properties for the page.
Each multi-word property has versions in camel- and snake-case.
This means, for example, that you can access the `margin-top` CSS property using the syntax `style["margin-top"]` or `style.marginTop` (where `style` is a `CSSPageDescriptor`).

A `CSSPageDescriptors` object is accessed through the [style](Web-API-CSSPageRule-style--f58014bf89.md) property of the `CSSPageRule` interface, which can in turn be found using the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) API.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageDescriptors)

## Instance properties

_This interface also inherits properties of its parent, [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md)._

The following property names, in kebab-case (accessed using [bracket notation](../learn_web_development/Learn_web_development-Core-Scripting-Object_basics--7562cec689.md)) and camel-case (accessed using [dot notation](../learn_web_development/Learn_web_development-Core-Scripting-Object_basics--7562cec689.md)), each represent the value of a descriptor in the corresponding `@page` at-rule:

- `margin`
  - : A string representing the `margin` property of the corresponding `@page` at-rule.
- `margin-top` or `marginTop`
  - : A string representing the `margin-top` property of the corresponding `@page` at-rule.
- `margin-right` or `marginRight`
  - : A string representing the `margin-right` property of the corresponding `@page` at-rule.
- `margin-bottom` or `marginBottom`
  - : A string representing the `margin-bottom` property of the corresponding `@page` at-rule.
- `margin-left` or `marginLeft`
  - : A string representing the `margin-left` property of the corresponding `@page` at-rule.
- `page-orientation` or `pageOrientation` *[experimental]*
  - : A string representing the `page-orientation` property of the corresponding `@page` at-rule.
- `size`
  - : A string representing the `size` property of the corresponding `@page` at-rule.

## Instance methods

_This interface inherits the methods of its parent, [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md)._

## Examples

### Inspecting a page at-rule

This example gets the `CSSPageDescriptors` for a [@page](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md) at-rule, if the object is supported on the browser, and then logs its properties.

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
  height: 280px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### CSS

Below we define styles for the page using a [@page](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md) at-rule.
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

First we check if `CSSPageDescriptors` is defined on the global window object, and if not we log that the interface is not supported.

If `CSSPageDescriptors` is supported, we get the target stylesheet, and then gets the `cssRules` defined in that stylesheet.
We need to get this stylesheet because the example is embedded in a separate frame with its own sheet (index `0` is the CSS for this page).

We then iterate through the rules defined for the live example and match any that are of type `CSSPageRule`, as these correspond to `@page` rules.
For the matching objects we then log the `style` and all its values.

```js
if (typeof window.CSSPageDescriptors === "undefined") {
  log("CSSPageDescriptors is not supported on this browser.");
} else {
  // Get stylesheets for example and then get its cssRules
  const myRules = document.getElementById("css-output").sheet.cssRules;
  for (const rule of myRules) {
    if (rule instanceof CSSPageRule) {
      log(`${rule.style}`);
      log(`margin: ${rule.style.margin}`);

      // Access properties using CamelCase syntax
      log(`marginTop: ${rule.style.marginTop}`);
      log(`marginRight: ${rule.style.marginRight}`);
      log(`marginBottom: ${rule.style.marginBottom}`);
      log(`marginLeft: ${rule.style.marginLeft}`);
      log(`pageOrientation: ${rule.style.pageOrientation}`);

      // Access properties using snake-case syntax
      log(`margin-top: ${rule.style["margin-top"]}`);
      log(`margin-right: ${rule.style["margin-right"]}`);
      log(`margin-left: ${rule.style["margin-left"]}`);
      log(`margin-bottom: ${rule.style["margin-bottom"]}`);
      log(`page-orientation: ${rule.style["page-orientation"]}`);

      log(`size: ${rule.style.size}`);

      // Log the original CSS text using inherited property: cssText
      log(`cssText: ${rule.style.cssText}`);
      log("\n");
    }
  }
}
```

#### Results

The results are shown below.
Note that the `style` object displayed at the top of the log should be a `CSSPageDescriptors` to match the current specification, but may be a `CSSStyleDeclaration` in some browsers.
Note also that the corresponding values for properties in camel- and snake-case match each other and the `@page` declaration, and that `page-orientation` is the empty string `""` because it is not defined in `@page`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageDescriptors)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageDescriptors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageDescriptors)
