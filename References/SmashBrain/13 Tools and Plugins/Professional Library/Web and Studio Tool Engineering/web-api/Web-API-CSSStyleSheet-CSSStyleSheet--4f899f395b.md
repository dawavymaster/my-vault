---
title: 'MDN — CSSStyleSheet: CSSStyleSheet() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/CSSStyleSheet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5e9d92fe5c1d57d8c5f65bed95b110f96e792496451d405c5f2c6b241b61bf0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
---

# MDN — CSSStyleSheet: CSSStyleSheet() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [CSSStyleSheet: insertRule() method](Web-API-CSSStyleSheet-insertRule--34e1738300.md) · [CSSStyleSheet: replace() method](Web-API-CSSStyleSheet-replace--2ca7ad05de.md) · [CSSStyleSheet: replaceSync() method](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) · [Document: adoptedStyleSheets property](Web-API-Document-adoptedStyleSheets--5d47095134.md) · [MediaList](Web-API-MediaList--7e15f21003.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/CSSStyleSheet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/cssstylesheet/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/cssstylesheet/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.CSSStyleSheet.CSSStyleSheet`

## Reference text

The **`CSSStyleSheet()`** constructor creates a new [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) object which represents a single [Stylesheet](https://developer.mozilla.org/en-US/docs/Glossary/Style_sheet).

After constructing a stylesheet the [CSSStyleSheet.replace()](Web-API-CSSStyleSheet-replace--2ca7ad05de.md), [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md), [CSSStyleSheet.insertRule()](Web-API-CSSStyleSheet-insertRule--34e1738300.md), and [CSSStyleSheet.deleteRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/deleteRule) methods can be used to modify the rules of the new stylesheet.

A stylesheet created using this method is referred to as a "constructed stylesheet".
A constructed stylesheet can be shared between a document and its shadow DOM subtrees using [ShadowRoot.adoptedStyleSheets](Web-API-ShadowRoot-adoptedStyleSheets--ac70580a45.md) and [Document.adoptedStyleSheets](Web-API-Document-adoptedStyleSheets--5d47095134.md).

## Syntax

```js-nolint
new CSSStyleSheet()
new CSSStyleSheet(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing the following:
    - `baseURL` *[optional]*
      - : A string containing the `baseURL` used to resolve relative URLs in the stylesheet.
    - `media` *[optional]*
      - : A [MediaList](Web-API-MediaList--7e15f21003.md) containing a list of media rules, or a string containing a single rule.
    - `disabled` *[optional]*
      - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) indicating whether the stylesheet is disabled. False by default.

## Examples

In the following example, a new [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) is constructed with a media rule of `"print"`.
Printing [StyleSheet.media](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet/media) to the console returns a [MediaList](Web-API-MediaList--7e15f21003.md) with a single entry for this print rule.

```js
let stylesheet = new CSSStyleSheet({ media: "print" });
console.log(stylesheet.media);
```

### Sharing stylesheets with a shadow DOM

The code below shows the sheet being constructed and then [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) is called to add a rule to the sheet.

```js
// Create an empty "constructed" stylesheet
const sheet = new CSSStyleSheet();
// Apply a rule to the sheet
sheet.replaceSync("a { color: red; }");
```

We then create a [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) and pass the sheet object to the [ShadowRoot.adoptedStyleSheets](Web-API-ShadowRoot-adoptedStyleSheets--ac70580a45.md) property inside an array.

```js
// Create an element in the document and then create a shadow root:
const node = document.createElement("div");
const shadow = node.attachShadow({ mode: "open" });

// Adopt the sheet into the shadow DOM
shadow.adoptedStyleSheets = [sheet];
```

We can modify the stylesheets after they have been added to the array.
Below we append a new rule to the same sheet using [CSSStyleSheet.insertRule()](Web-API-CSSStyleSheet-insertRule--34e1738300.md).

```js
sheet.insertRule("* { background-color: blue; }");
// The document will now have blue background.
```

The same sheet can be shared with multiple shadow subtrees in the same document.
For more examples see [ShadowRoot.adoptedStyleSheets](Web-API-ShadowRoot-adoptedStyleSheets--ac70580a45.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/CSSStyleSheet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/CSSStyleSheet)

## See also

- [Document.adoptedStyleSheets](Web-API-Document-adoptedStyleSheets--5d47095134.md)
- [Constructable Stylesheets](https://web.dev/articles/constructable-stylesheets) (web.dev)
- [Using the Shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
- [construct-style-sheets-polyfill](https://www.npmjs.com/package/construct-style-sheets-polyfill)
