---
title: MDN — CSSPageRule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 45ac7633b041e3b8a8df76bb0cf876d493c74d4821e014b79d59f14f4383031a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — CSSPageRule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSPageRule: style property](Web-API-CSSPageRule-style--f58014bf89.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSS Declaration Block](Web-API-CSS_Object_Model-CSS_Declaration_Block--e21c48512d.md) · [`@page` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspagerule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspagerule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSPageRule`

## Reference text

**`CSSPageRule`** represents a single CSS [@page](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md) rule.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule)

## Instance properties

_Inherits properties from its ancestors [CSSGroupingRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule) and [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

- [CSSPageRule.selectorText](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule/selectorText)
  - : Represents the text of the page selector associated with the at-rule.
- [CSSPageRule.style](Web-API-CSSPageRule-style--f58014bf89.md) *[read-only]*
  - : Returns the [declaration block](Web-API-CSS_Object_Model-CSS_Declaration_Block--e21c48512d.md) associated with the at-rule.

## Instance methods

_Inherits methods from its ancestors [CSSGroupingRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule) and [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

## Examples

### Filtering for page rules

This example shows how you can find `CSSPageRule` objects for [@page](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md) rules loaded by the document.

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
  height: 220px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### CSS

Below we define styles for the page using a [@page](../web-css/Web-CSS-Reference-At-rules--page--b685b777e3.md) rule.

```css
@page {
  margin: 1cm;
}
```

#### JavaScript

The code iterates through all the sheets in the document, and through all the `cssRules` in each sheet, logging the sheet index, the number of rules, and the type of each rule object.
We then detect `CSSPageRule` objects using their type (doing nothing with the information).

```js
for (
  let sheetCount = 0;
  sheetCount < document.styleSheets.length;
  sheetCount++
) {
  const sheet = document.styleSheets[sheetCount].cssRules;
  log(`styleSheet: ${sheetCount}`);

  const myRules = document.styleSheets[sheetCount].cssRules;
  log(`rules: ${myRules.length}`);
  for (const rule of myRules) {
    log(`rule: ${rule}`);
    if (rule instanceof CSSPageRule) {
      // Do something with CSSPageRule
    }
  }
}
```

#### Results

The results are shown below.
As you can see there are two sheets, corresponding to this main document and the example code frame, and each has a number of rules, only one of which is our `CSSPageRule`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPageRule)
