---
title: MDN — Canonical order
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Canonical_order
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71d589299c46ceb9713fe293d19801f4734f8df42eb30ea798742b5457adb0a2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — Canonical order

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Parse](Glossary-Parse--f9d910a246.md) · [Syntax](Glossary-Syntax--975b22bf2e.md) · [Value definition syntax](../web-css/Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md) · [`background` CSS property](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-attachment` CSS property](../web-css/Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md) · [`background-clip` CSS property](../web-css/Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Canonical_order) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/canonical_order/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/canonical_order/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In CSS, **canonical order** is used to refer to the order in which separate values need to be specified (or [parsed](Glossary-Parse--f9d910a246.md)) or are to be [serialized](https://developer.mozilla.org/en-US/docs/Glossary/serialization) as part of a CSS property value. It is defined by the formal [syntax](Glossary-Syntax--975b22bf2e.md) of the property and normally refers to the order in which longhand values should be specified as part of a single shorthand value.

For example, [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) shorthand property values are made up of several `background-*` longhand properties. The canonical order of those longhand values is defined as

1. [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
2. [background-position](../web-css/Web-CSS-Reference-Properties-background-position--996f99cb33.md)
3. [background-size](../web-css/Web-CSS-Reference-Properties-background-size--f011659a8f.md)
4. [background-repeat](../web-css/Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md)
5. [background-attachment](../web-css/Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md)
6. [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin)
7. [background-clip](../web-css/Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)
8. [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

Furthermore, its syntax defines, that if a value for the [background-size](../web-css/Web-CSS-Reference-Properties-background-size--f011659a8f.md) is given, it **must** be specified **after** the value for the [background-position](../web-css/Web-CSS-Reference-Properties-background-position--996f99cb33.md), separated by a slash. Other values may appear in any order.

## See also

- [CSS value definition syntax](../web-css/Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
- [What does "canonical order" mean with respect to CSS properties?](https://stackoverflow.com/questions/28963536/what-does-canonical-order-mean-with-respect-to-css-properties) on Stack Overflow provides useful further discussion.
