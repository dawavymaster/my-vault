---
title: 'MDN — CSSStyleSheet: replaceSync() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/replaceSync
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f20c60297e9fd4ffb04d105c2cc7ee66a2534fc599831617531af2c05a030fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — CSSStyleSheet: replaceSync() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [CSSStyleSheet: CSSStyleSheet() constructor](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) · [CSSStyleSheet: replace() method](Web-API-CSSStyleSheet-replace--2ca7ad05de.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) · [`@import` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/replaceSync) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/replacesync/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylesheet/replacesync/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CSSStyleSheet.replaceSync`

## Reference text

The **`replaceSync()`** method of the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) interface synchronously replaces the content of the stylesheet with the content passed into it.

The `replaceSync()` and [CSSStyleSheet.replace()](Web-API-CSSStyleSheet-replace--2ca7ad05de.md) methods can only be used on a stylesheet created with the [CSSStyleSheet()](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) constructor.

## Syntax

```js-nolint
replaceSync(text)
```

### Parameters

- `text`
  - : A string containing the style rules to replace the content of the stylesheet. If the string does not contain a parsable list of rules, then the value will be set to an empty string.

    > [!NOTE]
    > If any of the rules passed in `text` are an external stylesheet imported with the [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) rule, those rules will be removed, and a warning printed to the console.

### Return value

None (`undefined`).

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the stylesheet was not created using the [CSSStyleSheet()](Web-API-CSSStyleSheet-CSSStyleSheet--4f899f395b.md) constructor or if the stylesheet is flagged as unmodifiable.

## Examples

In the following example a new stylesheet is created and two CSS rules are added using `replaceSync`.

```js
const stylesheet = new CSSStyleSheet();

stylesheet.replaceSync("body { font-size: 1.4em; } p { color: red; }");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/replaceSync)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/replaceSync)

## See also

- [Constructable Stylesheets](https://web.dev/articles/constructable-stylesheets) (web.dev)
- [Using the Shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
