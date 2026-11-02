---
title: MDN — Accessible name
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Accessible_name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3f1a5092da145d888974e0c11950465d1ca2c941878d81e4c629a1faffc02eb9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 649
---

# MDN — Accessible name

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility on the web](../learn_web_development/Learn_web_development-Core-Accessibility--7907b908f5.md) · [Accessibility](../web-accessibility/Web-Accessibility--6f26081573.md) · [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md) · [ARIA states and properties (attributes)](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md) · [ARIA: aria-label attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Accessible_name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/accessible_name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/accessible_name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An **accessible name** is the name of a user interface element; it is the text associated with an HTML element that provides users of assistive technology with a label for the element.

Accessible names convey the purpose or intent of the element. This helps users understand what the element is for and how they can interact with it. In general, accessible names for elements should be unique to a page. This helps users distinguish an element from other elements and helps users identify the element they want to interact with.

Depending on the element and the HTML markup, the value of the accessible name may be derived from visible (e.g., the text within [figcaption](../web-html/Web-HTML-Reference-Elements-figcaption--21bee4bf12.md)) or invisible (e.g., the `aria-label` attribute set on an element) content, or a combination of both. How an element's accessible name is determined is based on the [accessible name calculation](https://www.w3.org/WAI/ARIA/apg/practices/names-and-descriptions/#name_calculation), which is different for different elements.

It is best to use visible text as the accessible name. Many elements, including [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md), [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) and [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), can get their accessible name from their content. For example, given `<a href="foo.html">Bar</a>`, the accessible name of this hyperlink is "Bar."

Other elements get their accessible name from the content of associated elements. For example, when a [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) or [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element contains a descendant [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md) or [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) element, respectively, the association of the nested element providing an accessible name for the parent is automatic. For form elements like [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) and [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), the accessible name comes from the associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element. The association needs to be explicitly defined by setting the `for` attribute in the `<label>` element to match the form element's `id`. Alternatively, an implicit association is created when the form control is directly nested within the `<label>` element.

For some elements, the accessible name comes from the element's attributes; for example, the `alt` attribute in the case of [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md). Given `<img src="grape.jpg" alt="banana"/>`, the image's accessible name is "banana."

To create an association between visible content and an element or multiple text nodes and an element, the [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute can be used. If there is no visible text to associate with a UI element needing an accessible name, the [`aria-label`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) attribute can be used. Names should not be added to elements marking up inline text, like [code](../web-html/Web-HTML-Reference-Elements-code--e62b37f4b3.md), [del](../web-html/Web-HTML-Reference-Elements-del--17efd5484a.md), and [mark](../web-html/Web-HTML-Reference-Elements-mark--a3c626a1f4.md).

Many elements, such as sections of textual content, don't need an accessible name. All controls should have an accessible name. All images that convey information and aren't purely presentational do too.

Assistive technologies provide users with the accessibility name property, which includes the accessible name along with the element's role. While many elements don't need an accessible name, it's necessary to provide an accessible name to override or supplement the content of elements with specified [roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md). For example, a [`tabpanel`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md) is a section of content that appears after a user activates the associated element with a [`tab`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) role. This role can be set on an element with no needed name, like the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element. The `tab` is the control and must have an accessible name. The `tabpanel` is the child (content section) of the `tab`. Adding `aria-labelledby` to the `tabpanel` is a best practice.

## See also

- [ARIA roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)
- [ARIA attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md)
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
  - [Accessible description](https://developer.mozilla.org/en-US/docs/Glossary/Accessible%20description)
  - [ARIA](https://developer.mozilla.org/en-US/docs/Glossary/ARIA)
