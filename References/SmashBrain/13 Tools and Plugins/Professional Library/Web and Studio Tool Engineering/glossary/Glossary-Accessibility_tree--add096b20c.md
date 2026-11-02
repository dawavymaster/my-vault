---
title: MDN — Accessibility tree
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Accessibility_tree
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5144b55e024264d174698b8efe583623274395475e61b556b5c12fd7e690a8e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 336
---

# MDN — Accessibility tree

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility on the web](../learn_web_development/Learn_web_development-Core-Accessibility--7907b908f5.md) · [Document Object Model (DOM)](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) · [Accessibility](../web-accessibility/Web-Accessibility--6f26081573.md) · [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md) · [ARIA states and properties (attributes)](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility_tree) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/accessibility_tree/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/accessibility_tree/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **accessibility tree** contains [accessibility](https://developer.mozilla.org/en-US/docs/Glossary/accessibility)-related information for most HTML elements.

Browsers convert markup into an internal representation called the _[DOM tree](../web-api/Web-API-Document_Object_Model--aeb1a18583.md)_. The DOM tree contains objects representing all the markup's elements, attributes, and text nodes. Browsers then create an accessibility tree based on the DOM tree, which is used by platform-specific Accessibility APIs to provide a representation that can be understood by assistive technologies, such as screen readers.

There are four properties in an accessibility tree object:

- **name**
  - : How can we refer to this thing? For instance, a link with the text "Read more" will have "Read more" as its name (find more on how names are computed in the [Accessible Name and Description Computation spec](https://w3c.github.io/accname/)).
- **description**
  - : How do we describe this thing, if we want to provide more description beyond the name? The description of a table could explain what kind of information the table contains.
- [**role**](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)
  - : What kind of thing is it? For example, is it a button, a nav bar, or a list of items?
- [**state**](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md)
  - : Does it have a state? Examples include checked or unchecked checkbox states and collapsed or expanded states for the [`<summary>`](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md) element.

Additionally, the accessibility tree often contains information on what can be done with an element: a link can be _followed_, a text input can be _typed into_, etc.

While still in draft form within the Web Incubator Community Group as of April 2022, the **[Accessibility Object Model](https://wicg.github.io/aom/explainer.html) (AOM)** intends to incubate APIs to express accessibility semantics and potentially allow read access to the computed accessibility tree.

## See also

- [Accessibility](../web-accessibility/Web-Accessibility--6f26081573.md)
- [Learn accessibility](../learn_web_development/Learn_web_development-Core-Accessibility--7907b908f5.md)
- [Web accessibility](https://en.wikipedia.org/wiki/Web_accessibility) on Wikipedia
- [Web Accessibility In Mind](https://webaim.org/)
- [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md)
- [The W3C Web Accessibility Initiative (WAI)](https://www.w3.org/WAI/)
- [Accessible Rich Internet Applications (WAI-ARIA)](https://w3c.github.io/aria/)
- Related glossary terms:
  - [Accessibility](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility)
  - [Accessible description](https://developer.mozilla.org/en-US/docs/Glossary/Accessible%20description)
  - [Accessible name](https://developer.mozilla.org/en-US/docs/Glossary/Accessible%20name)
  - [ARIA](https://developer.mozilla.org/en-US/docs/Glossary/ARIA)
