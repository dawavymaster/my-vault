---
title: 'MDN — Navigator: languages property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/languages
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d5fc1bbec80c5f779eaee1554349650b8ac1c2da9142cba5fd2f24e5cf74fcfc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — Navigator: languages property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Window](Web-API-Window--0813be973f.md) · [Accept-Language header](../web-http/Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) · [Intl](../web-javascript/Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/languages) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/languages/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/languages/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Navigator.languages`

## Reference text

The **`languages`** read-only property of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface
returns an array of strings representing the user's preferred
languages. The language is described using a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag). In the returned
array they are ordered by preference with the most preferred language first.

The value of [navigator.language](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/language) is the
first element of the returned array.

When its value changes, as the user's preferred languages are changed a
[languagechange](https://developer.mozilla.org/en-US/docs/Web/API/Window/languagechange_event) event is fired on the [Window](Web-API-Window--0813be973f.md) object.

The [Accept-Language](../web-http/Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) HTTP header in every HTTP request from the user's browser generally lists the same locales as the `navigator.languages` property, with decreasing `q` values (quality values). Some browsers (Chrome and Safari) add language-only fallback tags in `Accept-Language`—for example, `en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7` when `navigator.languages` is `["en-US", "zh-CN"]`. For privacy purposes (reducing [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md)), both `Accept-Language` and `navigator.languages` may not include the full list of user preferences, such as in Safari (always) and Chrome's incognito mode, where only one language is listed.

## Value

An array of strings.

## Examples

### Listing the contents of navigator.language and navigator.languages

```js
navigator.language; // "en-US"
navigator.languages; // ["en-US", "zh-CN", "ja-JP"]
```

### Using Intl constructors to do language-specific formatting, with fallback

The array of language identifiers contained in `navigator.languages` can be passed directly to the [Intl](../web-javascript/Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) constructors to implement preference-based fallback selection of locales, where the first entry in the list that matches a locale supported by `Intl` is used:

```js
const date = new Date("2012-05-24");

const formattedDate = new Intl.DateTimeFormat(navigator.languages).format(date);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/languages)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/languages)

## See also

- [navigator.language](https://developer.mozilla.org/en-US/docs/Web/API/navigator/language)
- [navigator](Web-API-Navigator--b2cd0cceb8.md)
- [languagechange](https://developer.mozilla.org/en-US/docs/Web/API/Window/languagechange_event) event
- [Intl](../web-javascript/Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md)
