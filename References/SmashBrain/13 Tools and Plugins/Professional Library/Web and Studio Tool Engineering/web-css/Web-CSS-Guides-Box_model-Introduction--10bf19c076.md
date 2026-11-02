---
title: MDN — Introduction to the CSS box model
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 675209ca41032c9f473490962638212862bbb9c5958cca3ea69bf5b11c709f5e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 608
---

# MDN — Introduction to the CSS box model

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Layout mode](../glossary/Glossary-Layout_mode--5b131dc781.md) · [Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Mastering margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_model/introduction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/box_model/introduction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

When laying out a document, the browser's rendering engine represents each element as a rectangular box according to the standard **CSS basic box model**. CSS determines the size, position, and properties (color, background, border size, etc.) of these boxes.

Every box is composed of four parts (or _areas_), defined by their respective edges: the _content edge_, _padding edge_, _border edge_, and _margin edge_.

[Source image: CSS Box model](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction/boxmodel.png)

## Content area

The **content area**, bounded by the content edge, contains the "real" content of the element, such as text, an image, or a video player. Its dimensions are the _content width_ (or _content-box width_) and the _content height_ (or _content-box height_). It often has a background color or background image.

If the [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md) property is set to `content-box` (default) and if the element is a block element, the content area's size can be explicitly defined with the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md), [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md), and [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md) properties.

## Padding area

The **padding area**, bounded by the padding edge, extends the content area to include the element's padding. Its dimensions are the _padding-box width_ and the _padding-box height_.

The thickness of the padding is determined by the [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md), [padding-right](Web-CSS-Reference-Properties-padding-right--b9df97082f.md), [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md), [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md), and shorthand [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) properties.

## Border area

The **border area**, bounded by the border edge, extends the padding area to include the element's borders. Its dimensions are the _border-box width_ and the _border-box height_.

The thickness of the borders is determined by the [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) and shorthand [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) properties. If the [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md) property is set to `border-box`, the border area's size can be explicitly defined with the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md), [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md), and [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md) properties. When there is a background ([background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) or [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)) set on a box, it extends to the outer edge of the border (i.e., extends underneath the border in z-ordering). This default behavior can be altered with the [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) CSS property.

## Margin area

The **margin area**, bounded by the margin edge, extends the border area to include an empty area used to separate the element from its neighbors. Its dimensions are the _margin box width_ and the _margin box height_.

The size of the margin area is determined by the [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md), [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md), [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md), [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md), and shorthand [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) properties. When [margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md) occurs, the margin area is not clearly defined since margins are shared between boxes.

Finally, note that for non-replaced inline elements, the amount of space taken up (the contribution to the height of the line) is determined by the [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md) property, even though the borders and padding are still displayed around the content.

## See also

- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
- [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md)
- [Introducing the CSS Cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [Learn: Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md)
- CSS key concepts:
  - [CSS syntax](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)
  - [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)
  - [Comments](Web-CSS-Guides-Syntax-Comments--cdec8e075c.md)
  - [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
  - [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
  - [Layout modes](../glossary/Glossary-Layout_mode--5b131dc781.md)
  - [Visual formatting model](Web-CSS-Guides-Display-Visual_formatting_model--150a803093.md)
  - [Margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md)
  - Values:
    - [Initial values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
    - [Computed values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
    - [Used values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
    - [Actual values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
  - [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
  - [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)
  - [Replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/Replaced%20elements)
