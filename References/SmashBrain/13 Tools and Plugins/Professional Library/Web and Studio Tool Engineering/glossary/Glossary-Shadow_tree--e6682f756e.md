---
title: MDN — Shadow tree
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Shadow_tree
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3805eafbf73fea8e74c94572240fe6e39a3f80c3615f0c41f5c8a1773908bf4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — Shadow tree

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: attachShadow() method](../web-api/Web-API-Element-attachShadow--bf9aad782b.md) · [Element: shadowRoot property](../web-api/Web-API-Element-shadowRoot--b736c65181.md) · [ShadowRoot](../web-api/Web-API-ShadowRoot--5907a1a93f.md) · [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) · [CSS scoping](../web-css/Web-CSS-Guides-Scoping--cc160388a4.md) · [CSS shadow parts](../web-css/Web-CSS-Guides-Shadow_parts--d695c26759.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Shadow_tree) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/shadow_tree/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/shadow_tree/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **shadow tree** is a hidden set of [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) nodes whose topmost [node](https://developer.mozilla.org/en-US/docs/Glossary/node/dom) is a **shadow root**. The shadow root is the topmost node of a **shadow DOM** and not part of the regular document's DOM tree.

The shadow root is attached to another node tree through a specific DOM node referred to as its **host**. This host may be part of another shadow tree or part of the regular DOM tree. The node tree of a shadow root's host is sometimes referred to as the **light tree**.

The hidden DOM nodes of a shadow tree are generally not affected by anything applied outside the shadow tree, and vice versa. The **shadow boundary**, where the shadow DOM ends and the regular DOM begins, can be traversed, but only very intentionally:

- Scripting shadow tree nodes from outside requires the use of a special [Shadow DOM API](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) to be accessed.
- Styling a shadow tree from outside can be achieved via [CSS scoping](../web-css/Web-CSS-Guides-Scoping--cc160388a4.md) and [CSS shadow parts](../web-css/Web-CSS-Guides-Shadow_parts--d695c26759.md).

## See also

- [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
- [Element.shadowRoot](../web-api/Web-API-Element-shadowRoot--b736c65181.md) and [Element.attachShadow()](../web-api/Web-API-Element-attachShadow--bf9aad782b.md)
- [ShadowRoot](../web-api/Web-API-ShadowRoot--5907a1a93f.md)
- [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md)
- [CSS shadow parts](../web-css/Web-CSS-Guides-Shadow_parts--d695c26759.md) module
- [CSS scoping](../web-css/Web-CSS-Guides-Scoping--cc160388a4.md) module
- Related glossary terms:
  - [Accessibility tree](https://developer.mozilla.org/en-US/docs/Glossary/Accessibility%20tree)
