---
title: MDN — Accessible description
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Accessible_description
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1733e5addcadbd061d2368955f9758cf675fd14e5165e4a39a8ab555e4c4bed7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 583
---

# MDN — Accessible description

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Screen reader](Glossary-Screen_reader--c30a9743eb.md) · [Accessibility on the web](../learn_web_development/Learn_web_development-Core-Accessibility--7907b908f5.md) · [Accessibility](../web-accessibility/Web-Accessibility--6f26081573.md) · [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md) · [ARIA: aria-describedby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-description attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Accessible_description) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/accessible_description/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/accessible_description/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An **accessible description** is the description of a user interface element that provides additional information to help users of assistive technology understand the UI element and its context. It's associated with an HTML or SVG element and gives users additional context about its purpose beyond what is provided by the element's [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name). This is particularly important for users who rely on assistive technologies like [screen readers](Glossary-Screen_reader--c30a9743eb.md). An element's accessible description is part of the [accessibility tree](https://developer.mozilla.org/en-US/docs/Glossary/accessibility%20tree).

For example, the accessible name of a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) is provided by its first [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md). In the case of complex data tables, a sentence or two describing the table can provide a description. This can be a paragraph right before or after the table, both visually and in source code order. If elsewhere in source order, or to make the associate explicit, the [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) attribute can be used to associate the table with its description.

Similarly, when a user is asked to create a password, the `<label>` for the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type `password` provides its accessible name. A good accessible description includes the requirements for the password is a way that is visible to all users. It can be explicitly associated with the input via its `aria-describedby` attribute, which adds it to the accessibility tree as the 'description' for that node.

Descriptions are reduced to text strings. In our password example, if the inputs's `aria-describedby` attribute value is the `id` of an HTML [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) with a list of requirements, the description is concatenated text and text equivalents of all the list items.

You can inspect the accessible description for any element on your page: look at your browser's developer tools' accessibility tab, which provides the accessibility information for the currently selected element.

## Accessible description computation

For HTML elements, if an element doesn't have an accessible description, the description needs to be programmatically associated with the related element. The accessibility object model (AOM) computes the accessible description by checking this features, in order, until it is defined:

1. [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) attribute.

2. [`aria-description`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md) attribute.

3. Language-specific features that participate in the description computation if the feature is not already being used to define the [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name). For example:
   - A [summary](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md) is described by the content of [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) it is nested in.
   - [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) buttons (with type attribute `button`, `submit` or `reset`) are described by their `value` attribute's value.
   - In SVG, the content of the [desc](../web-svg/Web-SVG-Reference-Element-desc--fab9750d9b.md) element, if present, otherwise, the text contained in descendant text container elements (i.e., [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md)), if they are not already used for the [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name)

4. If none of the above provide a description, the [`title`](../web-html/Web-HTML-Reference-Global_attributes-title--47469b3d06.md) attribute is used, if the `title` is not the [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name) for that element.

5. If none of the above defines an accessible description, the accessible description is empty.

The steps for defining accessible description in HTML are defined in the [HTML-AAM Accessible Description](https://w3c.github.io/html-aam/#accdesc-computation). Accessible description for SVG elements follow the same steps with small differences that are enumerated at [SVG-AAM Accessible Description](https://w3c.github.io/svg-aam/#mapping_additional_nd).

## See also

- [Accessible Name and Description Computation 1.2 (accname)](https://w3c.github.io/accname/#mapping_additional_nd_description)
- [Accessibility](../web-accessibility/Web-Accessibility--6f26081573.md)
- [Learn accessibility](../learn_web_development/Learn_web_development-Core-Accessibility--7907b908f5.md)
- [Web accessibility](https://en.wikipedia.org/wiki/Web_accessibility) on Wikipedia
- [Web Accessibility In Mind](https://webaim.org/)
- [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md)
- [The W3C Web Accessibility Initiative (WAI)](https://www.w3.org/WAI/)
- [Accessible Rich Internet Applications (WAI-ARIA)](https://w3c.github.io/aria/)
- Related glossary terms:
  - [Accessibility](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility)
  - [Accessibility tree](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility%20tree)
  - [Accessible name](https://developer.mozilla.org/en-US/docs/Glossary/Accessible%20name)
  - [ARIA](https://developer.mozilla.org/en-US/docs/Glossary/ARIA)
