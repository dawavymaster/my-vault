---
title: 'MDN — Document: adoptedStyleSheets property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/adoptedStyleSheets
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a900492dba8140d28fd52a8f75ca8e1aee6e44ef334686ab734bdc7a8b2a4db3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 412
---

# MDN — Document: adoptedStyleSheets property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [CSSStyleSheet: CSSStyleSheet() constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) · [CSSStyleSheet: insertRule() method](Web-API-CSSStyleSheet-insertRule--34e1738300.md) · [CSSStyleSheet: replace() method](Web-API-CSSStyleSheet-replace--2ca7ad05de.md) · [CSSStyleSheet: replaceSync() method](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/adoptedStyleSheets) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/adoptedstylesheets/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/adoptedstylesheets/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Document.adoptedStyleSheets`

## Reference text

The **`adoptedStyleSheets`** property of the [Document](Web-API-Document--50ea3a2869.md) interface is used for setting an array of constructed stylesheets to be used by the document.

> [!NOTE]
> A constructed stylesheet is a stylesheet created programmatically using the [`CSSStyleSheet()` constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) (as compared to one created by a user-agent when importing a stylesheet from a script, imported using [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) and [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md), or linked to via [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)).

The same constructed stylesheets can also be shared with one or more [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) instances using the [`ShadowRoot.adoptedStyleSheets`](Web-API-ShadowRoot-adoptedStyleSheets--ac70580a45.md) property.
Changing an adopted stylesheet will affect all the objects that adopt it.

Stylesheets in the property are evaluated along with the document's other stylesheets using the [CSS cascade algorithm](../web-css/Web-CSS-Guides-Cascade-Introduction--7e4399a250.md).
Where the resolution of rules considers stylesheet order, `adoptedStyleSheets` are assumed to be ordered after those in [`Document.styleSheets`](https://developer.mozilla.org/en-US/docs/Web/API/Document/styleSheets).

Only _constructed stylesheets_ within the context of the current [Document](Web-API-Document--50ea3a2869.md) may be adopted. You may create constructed stylesheets using the [`CSSStyleSheet()` constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) or by [importing CSS modules](../web-javascript/Web-JavaScript-Reference-Statements-import-with--0ba78b3ade.md).

## Value

The value is an array of [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) instances that must have been created using the [CSSStyleSheet()](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) constructor within the context of the same [Document](Web-API-Document--50ea3a2869.md).

If the array needs to be modified, use in-place mutations like `push()`. The [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) instances themselves can also be modified, and these changes will apply wherever the stylesheet is adopted.

In an earlier version of the specification, the array was not modifiable, so the only way to add new stylesheets was to assign a new array to `adoptedStyleSheets`.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : One of the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) instances in the array was not created using the [`CSSStyleSheet()` constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) or was constructed in a different document than the current document, such as one in a frame.

## Examples

### Adopting a stylesheet

The code below shows a stylesheet being constructed, and then [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) is called to add a rule to the sheet.
The stylesheet is then added to an array and assigned to the `adoptedStyleSheets` property.

```js
// Create an empty "constructed" stylesheet
const sheet = new CSSStyleSheet();
// Apply a rule to the sheet
sheet.replaceSync("a { color: red; }");

// Apply the stylesheet to a document
document.adoptedStyleSheets.push(sheet);
```

We can append a new rule to the stylesheet using [CSSStyleSheet.insertRule()](Web-API-CSSStyleSheet-insertRule--34e1738300.md).

```js
sheet.insertRule("* { background-color: blue; }");
// The document will now have blue background.
```

## Sharing a stylesheet with a shadow DOM

We can share a stylesheet to a shadow root in a similar way.

```js
// Create an element in the document and then create a shadow root:
const node = document.createElement("div");
const shadow = node.attachShadow({ mode: "open" });

// Adopt the same sheet into the shadow DOM
shadow.adoptedStyleSheets = [sheet];
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/adoptedStyleSheets)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/adoptedStyleSheets)

## See also

- [Constructable Stylesheets](https://web.dev/articles/constructable-stylesheets) (web.dev)
- [Using the Shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
- [`CSSStyleSheet()` constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md)
- [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md)
- [CSSStyleSheet.replace()](Web-API-CSSStyleSheet-replace--2ca7ad05de.md)
- [CSSStyleSheet.insertRule()](Web-API-CSSStyleSheet-insertRule--34e1738300.md)
- [CSSStyleSheet.deleteRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/deleteRule)
