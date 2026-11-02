---
title: 'MDN — CSSStyleSheet: replace() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/replace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5a8160283767ef99c1864081f676ed647ad1b91abb2330426d7e1ac071ac0b98
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — CSSStyleSheet: replace() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [CSSStyleSheet: CSSStyleSheet() constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) · [CSSStyleSheet: replaceSync() method](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) · [`@import` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/replace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/replace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/replace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CSSStyleSheet.replace`

## Reference text

The **`replace()`** method of the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) interface asynchronously replaces the content of the stylesheet with the content passed into it. The method returns a promise that resolves with the `CSSStyleSheet` object.

The `replace()` and [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) methods can only be used on a stylesheet created with the [CSSStyleSheet()](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) constructor.

## Syntax

```js-nolint
replace(text)
```

### Parameters

- `text`
  - : A string containing the style rules to replace the content of the stylesheet. If the string does not contain a parsable list of rules, then the value will be set to an empty string.

    > [!NOTE]
    > If any of the rules passed in `text` are an external stylesheet imported with the [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) rule, those rules will be removed, and a warning printed to the console.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md).

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if one of these two conditions is met:
    - The stylesheet was not created using the [CSSStyleSheet()](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) constructor.
    - The stylesheet is flagged as unmodifiable.

## Examples

In the following example a new stylesheet is created and two CSS rules are added using `replace()`. The first rule is then printed to the console, which will return: `body { font-size: 1.4em; }`

```js
const stylesheet = new CSSStyleSheet();

stylesheet
  .replace("body { font-size: 1.4em; } p { color: red; }")
  .then(() => {
    console.log(stylesheet.cssRules[0].cssText);
  })
  .catch((err) => {
    console.error("Failed to replace styles:", err);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/replace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/replace)

## See also

- [Constructable Stylesheets](https://web.dev/articles/constructable-stylesheets) (web.dev)
- [Using the Shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
