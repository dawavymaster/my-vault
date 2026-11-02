---
title: 'MDN — CSS: Cascading Style Sheets'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a41005dce98e9612aa97c6651ae1de21112fbcd906b3152950c34a94aa808939
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1079
---

# MDN — CSS: Cascading Style Sheets

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Core learning modules](../learn_web_development/Learn_web_development-Core--4b4607be08.md) · [CSS layout](../learn_web_development/Learn_web_development-Core-CSS_layout--03388f77d9.md) · [CSS styling basics](../learn_web_development/Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [CSS text styling](../learn_web_development/Learn_web_development-Core-Text_styling--e827ad21d9.md) · [CSS: Styling the content](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Styling_--212f04433a.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

**Cascading Style Sheets** (**CSS**) is a [stylesheet](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet) language used to describe the presentation of a document written in [HTML](../web-html/Web-HTML--861c0fcac6.md) or [XML](../web-xml/Web-XML-Guides-XML_introduction--8f22d218c4.md) (including XML dialects such as [SVG](../web-svg/Web-SVG--08f1599d21.md), [MathML](../web-mathml/Web-MathML--414559e9bd.md) or [XHTML](https://developer.mozilla.org/en-US/docs/Glossary/XHTML)). CSS describes how elements should be rendered on screen, on paper, in speech, or on other media.

CSS is among the core languages of the **open web** and is standardized across web browsers according to [W3C specifications](https://www.w3.org/Style/CSS/#specs). Previously, the development of various parts of CSS specification was done synchronously, which allowed the versioning of the latest recommendations. You might have heard about CSS1, CSS2.1, or even CSS3. There will never be a CSS3 or a CSS4; rather, everything is now just "CSS" with individual CSS modules having version numbers.

After CSS 2.1, the scope of the specification increased significantly and the progress on different CSS modules started to differ so much, that it became more effective to [develop and release recommendations separately per module](https://www.w3.org/Style/CSS/current-work). Instead of versioning the CSS specification, W3C now periodically takes a snapshot of [the latest stable state of the CSS specification](https://www.w3.org/TR/css/) and individual modules progress. CSS modules now have version numbers, or levels, such as [CSS Color Module Level 5](https://drafts.csswg.org/css-color-5/).

## Beginner's tutorials

Our [learn web development core modules](../learn_web_development/Learn_web_development-Core--4b4607be08.md) contain modern, up-to-date tutorials covering CSS fundamentals.

- [Your first website: Styling the content](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Styling_--212f04433a.md)
  - : This article provides a brief tour of what CSS is and how to use it, aimed at people who are completely new to web development.
- [CSS styling basics](../learn_web_development/Learn_web_development-Core-Styling_basics--fe237d2fbc.md)
  - : This module provides all the CSS fundamentals you'll need to start learning the technology effectively, including syntax, features, and techniques.
- [CSS text styling](../learn_web_development/Learn_web_development-Core-Text_styling--e827ad21d9.md)
  - : Here we look at CSS text fundamentals including setting font, boldness, italics, line and letter spacing, and drop shadows. We round off the module by looking at applying custom fonts to your page, and styling lists and links.
- [CSS layout](../learn_web_development/Learn_web_development-Core-CSS_layout--03388f77d9.md)
  - : This module looks at floats, positioning, other modern layout tools, and building responsive designs that will adapt to different devices, screen sizes, and resolutions.

## Guides

CSS guides are organized by modules and are there to help you learn what you can achieve using CSS. Browse the complete list at [CSS guides](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides), which includes topics such as:

- [CSS syntax](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) including declarations and rulesets.
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md), [inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md), and [cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [Nesting](Web-CSS-Guides-Nesting--06bde183d7.md), [scoping](Web-CSS-Guides-Scoping--cc160388a4.md) and [shadow parts](Web-CSS-Guides-Shadow_parts--d695c26759.md)
- [Media](Web-CSS-Guides-Media_queries--5f79203313.md) and [container](Web-CSS-Guides-Containment--7e7f415270.md) queries
- [Numeric](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) and [textual](Web-CSS-Guides-Values_and_units-Textual_data_types--cb5860f93c.md) data types
- [Box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) and [margin collapse](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md)
- [Containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)
- [Stacking](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) and [block-formatting](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) contexts
- [Property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)
- [Flexible box](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md), [multi-column](Web-CSS-Guides-Multicol_layout--8f627d03da.md) and [grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) layouts
- [Animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md), [transitions](Web-CSS-Guides-Transitions-Using--eab0150103.md), and [transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md)

## How to

- [CSS layout cookbook](Web-CSS-How_to-Layout_cookbook--fdaf61a6cb.md)
  - : Recipes for common layout patterns you might need to implement in your sites. These recipes provide code you can use as a starting point in your projects. These recipes also highlight the different ways layout specifications can be used and the choices you can make as a developer.

## Tools

- [Border-image generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Border-image_generator)
  - : Generate CSS [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md) values.
- [Border-radius generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Border-radius_generator)
  - : Generate CSS [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) effects.
- [Box-shadow generator](Web-CSS-Guides-Backgrounds_and_borders-Box-shadow_generator--816a0e3408.md)
  - : Add [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) effects to your CSS objects.
- [Color format converter](Web-CSS-Guides-Colors-Color_format_converter--3ffd9b5e2f.md)
  - : Enter or pick a color and copy its corresponding value in any CSS [color format](Web-CSS-Reference-Values-color_value--d48afe8bad.md).
- [Color mixer](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors/Color_mixer)
  - : Mix two colors in any color space using the [color-mix()](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md) function and copy the resulting color in any CSS color format.
- [Shape generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Shapes/Shape_generator)
  - : Define coordinates and syntax for [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) features.

You can also use the following resources:

- [W3C CSS Validation Service](https://jigsaw.w3.org/css-validator/): To check if your CSS is valid. This is an invaluable debugging tool.
- [Firefox Developer Tools](https://firefox-source-docs.mozilla.org/devtools-user/index.html): To view and edit a page's live CSS via the [Inspector](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/index.html) and the [Style Editor](https://firefox-source-docs.mozilla.org/devtools-user/style_editor/index.html) tools.
- [Web Developer extension](https://addons.mozilla.org/en-US/firefox/addon/web-developer/): To track and edit live CSS on websites in Firefox.

## Reference

Browse the complete [CSS reference](Web-CSS-Reference--80e800cf7b.md) documentation.

- [CSS properties](Web-CSS-Reference-Properties--f760a64d3d.md)
  - : Reference for all CSS properties.
- [CSS selectors](Web-CSS-Reference-Selectors--59b772d61c.md)
  - : Reference for CSS selectors, [combinators](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Combinators), [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), and [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md).
- [CSS at-rules](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules)
  - : Reference for CSS at-rules including media queries.
- [CSS values](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values)
  - : Reference for CSS keywords, [data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md), and [functions](Web-CSS-Reference-Values-Functions--3a99218b28.md).

## See also

- Web languages to which CSS is often applied: [HTML](../web-html/Web-HTML--861c0fcac6.md), [SVG](../web-svg/Web-SVG--08f1599d21.md), [MathML](../web-mathml/Web-MathML--414559e9bd.md), [XHTML](https://developer.mozilla.org/en-US/docs/Glossary/XHTML), and [XML](../web-xml/Web-XML-Guides-XML_introduction--8f22d218c4.md).
- [Stack Overflow questions about CSS](https://stackoverflow.com/questions/tagged/css)
