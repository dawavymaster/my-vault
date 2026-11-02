---
title: MDN — CSS
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/CSS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2918e1dab8f7ccdcb15307dd1432f799c7f33caad05bac48e815a163819611ba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — CSS

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](Glossary-HTML--e5274ed210.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [SVG](Glossary-SVG--c3ad06a176.md) · [CSS styling basics](../learn_web_development/Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/CSS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/css/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/css/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**CSS** (Cascading Style Sheets) is a declarative language that controls how webpages look in the [browser](https://developer.mozilla.org/en-US/docs/Glossary/browser).

The browser applies CSS style declarations to selected elements to display them properly. A style declaration contains the properties and their values, which determine how a webpage looks.

CSS is one of the three core Web technologies, along with [HTML](Glossary-HTML--e5274ed210.md) and [JavaScript](Glossary-JavaScript--f7bd363848.md). CSS usually styles [HTML elements](https://developer.mozilla.org/en-US/docs/Glossary/Element), but can be also used with other markup languages like [SVG](Glossary-SVG--c3ad06a176.md) or [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML).

A CSS rule is a set of [properties](https://developer.mozilla.org/en-US/docs/Glossary/property/CSS) associated with a [selector](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20selector). Here is an example that makes every HTML paragraph yellow against a black background:

```css
/* The selector "p" indicates that all paragraphs in the document will be affected by that rule */
p {
  /* The "color" property defines the text color, in this case yellow. */
  color: yellow;

  /* The "background-color" property defines the background color, in this case black. */
  background-color: black;
}
```

"Cascading" refers to the rules that govern how selectors are prioritized to change a page's appearance. This is a very important feature, since a complex website can have thousands of CSS rules.

## See also

- [Learn CSS](../learn_web_development/Learn_web_development-Core-Styling_basics--fe237d2fbc.md)
- [The CSS documentation](../web-css/Web-CSS--2f6ea8623d.md)
- [CSS](https://en.wikipedia.org/wiki/CSS) on Wikipedia
- [The CSS Working Group current work](https://www.w3.org/Style/CSS/current-work)
