---
title: 'MDN — ShadowRoot: adoptedStyleSheets property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/adoptedStyleSheets
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 366cf12b8007dec4379e01fed149095bbecde4115aca9fb19618dd957fed5a58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 363
---

# MDN — ShadowRoot: adoptedStyleSheets property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [CSSStyleSheet: CSSStyleSheet() constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) · [CSSStyleSheet: insertRule() method](Web-API-CSSStyleSheet-insertRule--34e1738300.md) · [CSSStyleSheet: replace() method](Web-API-CSSStyleSheet-replace--2ca7ad05de.md) · [CSSStyleSheet: replaceSync() method](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) · [Document](Web-API-Document--50ea3a2869.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/adoptedStyleSheets) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/adoptedstylesheets/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/adoptedstylesheets/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ShadowRoot.adoptedStyleSheets`

## Reference text

The **`adoptedStyleSheets`** property of the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) interface sets an array of constructed stylesheets to be used by the shadow DOM subtree.

> [!NOTE]
> A constructed stylesheet is a stylesheet created programmatically using the [`CSSStyleSheet()` constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) (as compared to one created by a user-agent when importing a stylesheet from a script, imported using [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) and [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md), or linked to via [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)).

The same constructed stylesheet can be adopted by multiple [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) instances, and by the parent document (using the [Document.adoptedStyleSheets](Web-API-Document-adoptedStyleSheets--5d47095134.md) property).
Changing an adopted stylesheet will affect all the adopting objects.

Stylesheets in the `adoptedStyleSheets` property are considered along with the shadow DOM's other stylesheets.
For the purpose of determining the final computed CSS of any element, they are considered to have been added _after_ the other stylesheets in the shadow DOM ([`ShadowRoot.styleSheets`](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/styleSheets)).

Only stylesheets created using the [`CSSStyleSheet()` constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md), and from within the same parent [Document](Web-API-Document--50ea3a2869.md) as the shadow root, may be adopted.

## Value

The value is an array of [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) instances that must have been created using the [CSSStyleSheet()](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) constructor within the context of the shadow root's parent [Document](Web-API-Document--50ea3a2869.md).

If the array needs to be modified, use in-place mutations like `push()`. The [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) instances themselves can also be modified, and these changes will apply wherever the stylesheet is adopted.

In an earlier version of the specification, the array was not modifiable, so the only way to add new stylesheets was to assign a new array to `adoptedStyleSheets`.

## Examples

### Adopting a stylesheet

The code below first shows a stylesheet being constructed, and then [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) is called to add a rule to the sheet.

```js
// Create an empty "constructed" stylesheet
const sheet = new CSSStyleSheet();
// Apply a rule to the sheet
sheet.replaceSync("a { color: red; }");
```

We then create a [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) and pass the sheet object to `adoptedStyleSheets` inside an array.

```js
// Create an element in the document and then create a shadow root:
const node = document.createElement("div");
const shadow = node.attachShadow({ mode: "open" });

// Adopt the sheet into the shadow DOM
shadow.adoptedStyleSheets = [sheet];
```

We can still modify the stylesheets after they have been added to the array.
Below we append a new rule to the same sheet using [CSSStyleSheet.insertRule()](Web-API-CSSStyleSheet-insertRule--34e1738300.md).

```js
sheet.insertRule("* { background-color: blue; }");
// The document will now have blue background.
```

### Append a new stylesheet

New stylesheets can be _appended_ to the document or shadow root by using `adoptedStyleSheets.push()`:

```js
const extraSheet = new CSSStyleSheet();
extraSheet.replaceSync("p { color: green; }");

// Concat the new sheet.
shadow.adoptedStyleSheets.push(extraSheet);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/adoptedStyleSheets)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/adoptedStyleSheets)

## See also

- [Constructable Stylesheets](https://web.dev/articles/constructable-stylesheets) (web.dev)
- [Using the Shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
- [`CSSStyleSheet()` constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md)
- [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md)
- [CSSStyleSheet.replace()](Web-API-CSSStyleSheet-replace--2ca7ad05de.md)
- [CSSStyleSheet.insertRule()](Web-API-CSSStyleSheet-insertRule--34e1738300.md)
- [CSSStyleSheet.deleteRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/deleteRule)
