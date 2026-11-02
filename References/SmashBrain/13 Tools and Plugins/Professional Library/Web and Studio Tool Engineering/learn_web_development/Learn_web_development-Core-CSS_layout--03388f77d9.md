---
title: MDN — CSS layout
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2f115a95e407fe1e67c9d09aa91ebf3dc780c1a1d214e416e0e48e7711c7bb4d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1086
---

# MDN — CSS layout

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flexbox](Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) · [Floats](Learn_web_development-Core-CSS_layout-Floats--d99717fe1d.md) · [Challenge: Fundamental layout comprehension](Learn_web_development-Core-CSS_layout-Fundamental_Layout_Comprehe--35208eb278.md) · [CSS grid layout](Learn_web_development-Core-CSS_layout-Grids--edaf7ad79c.md) · [Introduction to CSS layout](Learn_web_development-Core-CSS_layout-Introduction--b3b3c7facd.md) · [Legacy layout methods](Learn_web_development-Core-CSS_layout-Legacy_Layout_Methods--a73376cfe0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/css_layout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/css_layout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module`

## Reference text

[MDN NextMenu — Learn_web_development/Core/CSS_layout/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout)

In previous modules we looked at how to style and manipulate the boxes that your content sits inside. Now it's time to look at how to correctly lay out your boxes in relation to one another, and the browser viewport. This module looks at floats, positioning, other modern layout tools, and building responsive designs that will adapt to different devices, screen sizes, and resolutions.

## Prerequisites

Before starting this module, you should be familiar with [HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md), the [basic fundamentals of CSS](Learn_web_development-Core-Styling_basics--fe237d2fbc.md), and [CSS text styling](Learn_web_development-Core-Text_styling--e827ad21d9.md).

> [!NOTE]
> If you are working on a computer, tablet, or another device where you can't create files, you can try running the code in an online editor such as [CodePen](https://codepen.io/) or [JSFiddle](https://jsfiddle.net/).

## Tutorials and challenges

- [Introduction to CSS layout](Learn_web_development-Core-CSS_layout-Introduction--b3b3c7facd.md)
  - : This lesson recaps some of the CSS layout features we've already touched upon in previous modules, such as different [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) values, as well as introducing some of the concepts we'll be covering throughout this module. It also covers the concept of normal flow in depth.
- [Floats](Learn_web_development-Core-CSS_layout-Floats--d99717fe1d.md)
  - : Originally for floating images inside blocks of text, the [float](../web-css/Web-CSS-Reference-Properties-float--aff2662e61.md) property became one of the most commonly used tools for creating multiple column layouts on webpages. With the advent of flexbox and grid it has now returned to its original purpose, as this article explains.
- [Positioning](Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md)
  - : Positioning allows you to take elements out of normal document flow and make them behave differently, for example, sitting on top of one another or always remaining in the same place inside the browser viewport. This article explains the different [position](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md) values and how to use them.
- [Flexbox](Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md)
  - : [Flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout-Use_cases--c25ab51f5c.md) is a one-dimensional layout method for laying out items in rows or columns. Items flex to fill additional space and shrink to fit into smaller spaces. This article explains all the fundamentals.
- [CSS grid layout](Learn_web_development-Core-CSS_layout-Grids--edaf7ad79c.md)
  - : CSS grid layout is a two-dimensional layout system for the web. It lets you organize content into rows and columns and offers many features to simplify the creation of complex layouts. This article will explain all you need to know to get started with grid layout.
- [Fundamental layout comprehension](Learn_web_development-Core-CSS_layout-Fundamental_Layout_Comprehe--35208eb278.md) <sup>Challenge</sup>
  - : This challenge will test your knowledge of the layout features we've covered so far in the module, namely flexbox, floats, grid, and positioning. By the end you will have developed a webpage layout using a variety of techniques.
- [Responsive design](Learn_web_development-Core-CSS_layout-Responsive_Design--2133b888e0.md)
  - : As more diverse screen sizes have appeared on web-enabled devices, the concept of responsive web design (RWD) has appeared: a set of practices that allows web pages to alter their layout and appearance to suit different screen widths, resolutions, etc. It is an idea that changed the way we design for a multi-device web, and in this article we'll help you understand the main techniques you need to know to master it.
- [Media query fundamentals](Learn_web_development-Core-CSS_layout-Media_queries--e5ae2dec11.md)
  - : The **CSS Media Query** gives you a way to apply CSS only when the browser and device environment matches rules that you specify. Media queries are a key part of responsive web design because they allow you to create different layouts depending on the size of the viewport. In this lesson, you will learn about the syntax used in media queries then use them in an interactive example showing how a simple design might be made responsive.

## Test your skills

You will find "Test your skills" articles placed between the tutorial articles to check whether you have retained the most important information before you move on. If you want to explore all of these together, you can find them listed at [Test your skills: CSS layout](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Test_your_skills).

## Additional tutorials

These tutorials are not part of the learning pathway, but they are interesting nonetheless — you should consider these as stretch goals, to optionally study when you are done with the main Core articles.

- [Multiple-column layout](Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md)
  - : The multiple-column layout specification provides you with a method for laying content out in columns, as you might see in a newspaper. This article explains how to use this feature.
- [Practical positioning examples](Learn_web_development-Core-CSS_layout-Practical_positioning_examp--84ee0fafdc.md)
  - : This article shows how to build some real-world examples to illustrate what kinds of things you can do with positioning.
- [Legacy layout methods](Learn_web_development-Core-CSS_layout-Legacy_Layout_Methods--a73376cfe0.md)
  - : Grid systems are a very common feature used in CSS layouts, and before CSS grid layout they tended to be implemented using floats or other layout features. You imagine your layout as a set number of columns (e.g., 4, 6, or 12), and then fit your content columns inside these imaginary columns. In this article we'll explore how these older methods work, in order that you understand how they were used if you work on an older project.
- [Supporting older browsers](Learn_web_development-Core-CSS_layout-Supporting_Older_Browsers--366f88252e.md)
  - : Visitors to your website may include users who either use older browsers or use browsers that do not support the CSS features you've implemented. This is a common scenario on the web, where new features are continuously being added to CSS. Browsers differ in their support for these features because different browsers tend to prioritize implementing different features. This article explains how you as a web developer can use modern web techniques to ensure that your website remains accessible to users with older technology.

## See also

- [CSS layout cookbook](../web-css/Web-CSS-How_to-Layout_cookbook--fdaf61a6cb.md)
  - : The CSS layout cookbook aims to bring together recipes for common layout patterns, things you might need to implement in your sites. In addition to providing code you can use as a starting point in your projects, these recipes highlight the different ways layout specifications can be used and the choices you can make as a developer.
- [Learn Flexbox](https://scrimba.com/learn-flexbox-c0k?via=mdn) and [Learn CSS Grid](https://scrimba.com/learn-css-grid-c02k?via=mdn) <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup>
  - : These courses from Scrimba provide interactive lessons teaching you all you need to know about Flexbox and Grid.

[MDN NextMenu — Learn_web_development/Core/CSS_layout/Introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout)
