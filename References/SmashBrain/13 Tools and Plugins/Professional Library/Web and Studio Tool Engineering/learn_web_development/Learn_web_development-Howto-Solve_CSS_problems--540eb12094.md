---
title: MDN — Solve common CSS problems
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6cb2ae868ef9cfe8f1d8579a62d521080736f5ba9d07ce150dac7fa0998ccf86
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 549
---

# MDN — Solve common CSS problems

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Practical positioning examples](Learn_web_development-Core-CSS_layout-Practical_positioning_examp--84ee0fafdc.md) · [Backgrounds and borders](Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) · [Basic CSS selectors](Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [The box model](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [Fundamental text and font styling](Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md) · [Styling links](Learn_web_development-Core-Text_styling-Styling_links--aa0f936fa2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

This page rounds up questions and answers, and other material on the MDN site that can help you to solve common CSS problems.

## Styling boxes

- [How do I add a drop-shadow to an element?](Learn_web_development-Howto-Solve_CSS_problems-Add_a_shadow--3ef8fd7d16.md)
  - : Shadows can be added to boxes with the [box-shadow](../web-css/Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) property. This tutorial explains how it works and shows an example.
- [How do I fill a box with an image without distorting the image?](Learn_web_development-Howto-Solve_CSS_problems-Fill_a_box_with_an--31dbc6f54e.md)
  - : The [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) property provides different ways to fit an image into a box which has a different [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio), and you can find out how to use them in this tutorial.
- [Which methods can be used to style boxes?](Learn_web_development-Howto-Solve_CSS_problems-Create_fancy_boxes--7a8de8abbd.md)
  - : A rundown of the different properties that might be useful when styling boxes using CSS.
- [How can I make elements semi-transparent?](Learn_web_development-Howto-Solve_CSS_problems-Make_box_transpare--8ff8208b53.md)
  - : The [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) property and color values with an alpha channel can be used for this; find out which one to use when.

### Box styling lessons and guides

- [The Box Model](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md)
- [Styling backgrounds and borders](Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md)

## CSS and text

- [How do I add a drop-shadow to text?](Learn_web_development-Howto-Solve_CSS_problems-Add_a_text_shadow--c0b67db0ef.md)
  - : Shadows can be added to text with the [text-shadow](../web-css/Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md) property. This tutorial explains how it works and shows an example.
- [How do I highlight the first line of a paragraph?](Learn_web_development-Howto-Solve_CSS_problems-Highlight_first_li--566e5877de.md)
  - : Find out how to target the first line of text in a paragraph with the [::first-line](../web-css/Web-CSS-Reference-Selectors--first-line--ac44483be4.md) pseudo-element.
- [How do I highlight the first paragraph in an article?](Learn_web_development-Howto-Solve_CSS_problems-Highlight_first_pa--0d69188a47.md)
  - : Find out how to target the first paragraph with the [:first-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-child) pseudo-class.
- [How do I highlight a paragraph only if it comes right after a heading?](Learn_web_development-Howto-Solve_CSS_problems-Highlight_para_aft--90621c7bf2.md)
  - : Combinators can help you to precisely target elements based on where they are in the document; this tutorial explains how to use them to apply CSS to a paragraph only if it immediately follows a heading.

### Text styling lessons and guides

- [How to style text](Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md)
- [How to customize a list of elements](Learn_web_development-Core-Text_styling-Styling_lists--5a0266f75f.md)
- [How to style links](Learn_web_development-Core-Text_styling-Styling_links--aa0f936fa2.md)
- [CSS Selectors](Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md)

## CSS Layout

- [How do I center an item?](Learn_web_development-Howto-Solve_CSS_problems-Center_an_item--db49f9ce4d.md)
  - : Centering an item inside another box horizontally and vertically used to be tricky, however flexbox now makes it simple.

### Layout guides

- [Using CSS flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
- [Using CSS multi-column layouts](../web-css/Web-CSS-Guides-Multicol_layout-Using--6af1dc6268.md)
- [Using CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- [Using CSS generated content](Learn_web_development-Howto-Solve_CSS_problems-Generated_content--407ac66190.md)

> [!NOTE]
> We have a cookbook dedicated to [CSS Layout solutions](../web-css/Web-CSS-How_to-Layout_cookbook--fdaf61a6cb.md), with fully working examples and explanations of common layout tasks. Also check out [Practical Positioning Examples](Learn_web_development-Core-CSS_layout-Practical_positioning_examp--84ee0fafdc.md), which shows how you can use positioning to create a tabbed info box, and a sliding hidden panel.
