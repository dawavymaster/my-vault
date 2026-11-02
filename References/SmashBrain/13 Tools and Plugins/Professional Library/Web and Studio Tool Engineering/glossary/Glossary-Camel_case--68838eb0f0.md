---
title: MDN — Camel case
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Camel_case
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4a07c57af37427258899d9fb870b0bd5c46401834db5f17c530380325a8dd38
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
---

# MDN — Camel case

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) · [console](../web-api/Web-API-console--614132cbee.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [encodeURIComponent()](../web-javascript/Web-JavaScript-Reference-Global_Objects-encodeURIComponent--7baa4d1656.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Camel_case) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/camel_case/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/camel_case/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Camel case** is a way of writing phrases without spaces, where the first letter of each word is capitalized, except for the first letter of the entire compound word, which may be either upper or lower case. The name comes from the similarity of the capital letters to the humps of a camel's back. It's often stylized as "camelCase" to remind the reader of its appearance.

Camel casing is often used as a variable naming convention. The following variables are in camel case: [console](../web-api/Web-API-console--614132cbee.md), [encodeURIComponent](../web-javascript/Web-JavaScript-Reference-Global_Objects-encodeURIComponent--7baa4d1656.md), [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), and [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md).

<!-- cSpell:ignore XMLHTTP -->

Note that if the phrase contains acronyms (such as `URI` and `HTML`), camel casing practices vary. Some prefer to keep all of them capitalized, such as `encodeURIComponent` above. This may sometimes lead to ambiguity with multiple consecutive acronyms, such as `XMLHTTPRequest`. Others prefer to only capitalize the first letter, as `XmlHttpRequest`. The actual global variable, [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md), uses a mix of both.

When the first letter of the entire phrase is upper case, it is called _upper camel case_ or _Pascal case_. Otherwise, it is called _lower camel case_.

Camel case is the most popular convention in JavaScript, Java, and various other languages.

## See also

- Related glossary terms:
  - [Snake case](https://developer.mozilla.org/en-US/docs/Glossary/Snake%20case)
  - [Kebab case](https://developer.mozilla.org/en-US/docs/Glossary/Kebab%20case)
- [typescript-eslint rule: `naming-convention`](https://typescript-eslint.io/rules/naming-convention/)
