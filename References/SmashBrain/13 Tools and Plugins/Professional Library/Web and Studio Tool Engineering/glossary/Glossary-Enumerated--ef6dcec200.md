---
title: MDN — Enumerated
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Enumerated
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 59160520d67f39e334832dfc1af2dd67376b9c2f54bda3ded08c3521f9b1bf89
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 486
---

# MDN — Enumerated

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean attribute (HTML)](Glossary-Boolean-HTML--f99b777725.md) · [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [HTMLElement: dir property](../web-api/Web-API-HTMLElement-dir--8a3ede7584.md) · [`contenteditable` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) · [`dir` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) · [JavaScript data types and data structures](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Enumerated) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/enumerated/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/enumerated/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In computer science, an **enumerated** type is a data type consisting of a limited set of named values.

## HTML enumerated attributes

In HTML, [enumerated attributes](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#enumerated-attribute) are attributes with a limited, predefined set of text values. For example, the global HTML [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) attribute has three valid values: `ltr`, `rtl`, and `auto`. Like for HTML tag names, HTML enumerated attributes and their values are case-insensitive, so `LTR`, `RTL`, and `AUTO` will also work. The IDL-reflected property, [HTMLElement.dir](../web-api/Web-API-HTMLElement-dir--8a3ede7584.md), can also be set using a case-insensitive value, but will always return the canonical format of the value defined in the specification (lowercased values in this example). See [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) for more information.

Each enumerated attribute has a default value for when the attribute is present without a value (the value is missing), and a default value for when the attribute is assigned an invalid value. Unlike [Boolean attribute](Glossary-Boolean-HTML--f99b777725.md) HTML attributes — which are always true when the attribute is present whether the value is present, omitted, or invalid — with enumerated HTML attributes, the default for an omitted value may be different from the default for invalid values. For example, the global HTML [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute has two valid keywords: `true` and `false`. If the attribute is present but no value is set, the value is `true`. If a value is set, but is invalid, such as `contenteditable="contenteditable"`, the value maps to a third state, `inherit`.

## ARIA enumerated attributes

ARIA states and properties, being HTML, also have enumerated attributes. If an ARIA attribute includes a both a `true` and `false` value in the enumerated list, it generally treats an omitted attribute as `false` and an invalid value as `true`, while the default value for the empty string or omitted value depends on the attribute.

For example, the `aria-current` attribute accepts a limited list of values that includes `page`, `step`, `location`, `date`, `time`, `true`, and `false`. In this case, if the attribute is not present, is an empty string, is present with no value, or is set to `aria-current="false"` the attribute is false and is not exposed to the user. Any non-empty string value not in the list of enumerated values is treated as if `aria-current="true"` were set.

## JavaScript enumerable properties

In JavaScript, enumerable properties are those properties whose internal enumerable flag is set to true, which is the default for properties created via simple assignment or via a property initializer. Most iteration mechanisms (such as [`for...in`](../web-javascript/Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loops and [`Object.keys`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)) only visit enumerable keys.

## See also

- [Boolean](https://developer.mozilla.org/en-US/docs/Glossary/Boolean)
- [JavaScript data types and data structures](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
- [enumerated attributes](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#enumerated-attribute) in the HTML Standard
- [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)
