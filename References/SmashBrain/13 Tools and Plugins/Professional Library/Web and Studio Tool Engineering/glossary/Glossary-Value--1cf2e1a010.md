---
title: MDN — Value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Value
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d8a14e61d34b181dad3f8c194067d324c5092a7004b9a1f8e645ce36f5318ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — Value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Primitive](Glossary-Primitive--bafe050827.md) · [CSS property value processing](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [CSS values and units](../web-css/Web-CSS-Guides-Values_and_units--907911575e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Value) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/value/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/value/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In the context of data or an object **[wrapper](https://developer.mozilla.org/en-US/docs/Glossary/Wrapper)** around that data, the value is the **[primitive value](Glossary-Primitive--bafe050827.md)** that the object wrapper contains. In the context of a **[variable](https://developer.mozilla.org/en-US/docs/Glossary/Variable)** or **[property](https://developer.mozilla.org/en-US/docs/Glossary/Property)**, the value can be either a primitive or an **[object reference](https://developer.mozilla.org/en-US/docs/Glossary/Object%20reference)**.

In the context of CSS property values, there are specified, computed, and actual values. The final value for every CSS property applied to every element and pseudo-element is the result of a four-step calculation: the value is determined through specification (the "[specified value](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)", then resolved into a value that is used for inheritance (the "[computed value](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)"), then converted into an absolute value if necessary (the "[used value](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)"), and finally transformed according to the limitations of the local environment (the "[actual value](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)").

For CSS data types, see [CSS values and units](../web-css/Web-CSS-Guides-Values_and_units--907911575e.md).

## See also

- [Primitive wrapper class](https://en.wikipedia.org/wiki/Primitive_wrapper_class) on Wikipedia
