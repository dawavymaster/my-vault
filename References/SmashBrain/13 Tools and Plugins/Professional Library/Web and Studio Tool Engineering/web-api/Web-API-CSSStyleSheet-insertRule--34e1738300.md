---
title: 'MDN — CSSStyleSheet: insertRule() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/insertRule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66eb58a94d2c5b37993310edf329de209ef7e6f16534c02a724debbe0d49c37c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — CSSStyleSheet: insertRule() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/insertRule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/insertrule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/insertrule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CSSStyleSheet.insertRule`

## Reference text

The **`CSSStyleSheet.insertRule()`**
method inserts a new [CSS rule](Web-API-CSSRule--b0ce4dbfc0.md) into the [current style sheet](Web-API-CSSStyleSheet--9048d4dd2e.md).

> [!NOTE]
> Although `insertRule()` is exclusively a method of
> [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md), it actually inserts the rule into
> `{{domxref("CSSStyleSheet", "", "", "1")}}.cssRules` — its internal
> [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md).

## Syntax

```js-nolint
insertRule(rule)
insertRule(rule, index)
```

### Parameters

- `rule`
  - : A string containing the rule to be inserted. What the inserted
    rule must contain depends on its type:
    - **For [rule-sets](../web-css/Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)**, both
      a [selector](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) and a
      style declaration.
    - **For [at-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)**, both an
      at-identifier and the rule content.

- `index` *[optional]*
  - : A positive integer less than or equal to `stylesheet.cssRules.length`,
    representing the newly inserted rule's position in
    `{{domxref("CSSStyleSheet", "", "", "1")}}.cssRules`. The default is
    `0`. (In older implementations, this was required. See [Browser compatibility](#browser_compatibility) for details.)

### Return value

The newly inserted rule's index within the stylesheet's rule-list.

### Exceptions

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `index` > `{{domxref("CSSRuleList", "", "", "1")}}.length`.
- `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `rule` cannot be inserted at the specified index due to some CSS constraint; for instance: trying to insert an [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) at-rule after a style rule.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if more than one rule is given in the `rule` parameter.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `rule` is [@namespace](../web-css/Web-CSS-Reference-At-rules--namespace--fe9df6c097.md) and the [rule-list](../web-css/Web-CSS-Reference-Values-rule-list--bec2ed358c.md) contains at-rules other than `@import` and `@namespace` at-rules.

## Examples

### Inserting a new rule

This snippet pushes a new rule onto the top of my stylesheet.

```js
myStyle.insertRule("#blanc { color: white }", 0);
```

### Function to add a stylesheet rule

```js
/**
 * Add a stylesheet rule to the document (it may be better practice
 * to dynamically change classes, so style information can be kept in
 * genuine stylesheets and avoid adding extra elements to the DOM).
 * Note that an array is needed for declarations and rules since ECMAScript does
 * not guarantee a predictable object iteration order, and since CSS is
 * order-dependent.
 * @param {Array} rules Accepts an array of JSON-encoded declarations
 * @example
addStylesheetRules([
  ['h2', // Also accepts a second argument as an array of arrays instead
    ['color', 'red'],
    ['background-color', 'green', true] // 'true' for !important rules
  ],
  ['.myClass',
    ['background-color', 'yellow']
  ]
]);
*/
function addStylesheetRules(rules) {
  const styleEl = document.createElement("style");

  // Append <style> element to <head>
  document.head.appendChild(styleEl);

  // Grab style element's sheet
  const styleSheet = styleEl.sheet;

  for (let rule of rules) {
    let i = 1,
      selector = rule[0],
      propStr = "";
    // If the second argument of a rule is an array of arrays, correct our variables.
    if (Array.isArray(rule[1][0])) {
      rule = rule[1];
      i = 0;
    }

    for (; i < rule.length; i++) {
      const prop = rule[i];
      propStr += `${prop[0]}: ${prop[1]}${prop[2] ? " !important" : ""};\n`;
    }

    // Insert CSS Rule
    styleSheet.insertRule(
      `${selector}{${propStr}}`,
      styleSheet.cssRules.length,
    );
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/insertRule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/insertRule)

## See also

- [CSSStyleSheet.deleteRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/deleteRule)
- [Constructable Stylesheets](https://web.dev/articles/constructable-stylesheets) (web.dev)
