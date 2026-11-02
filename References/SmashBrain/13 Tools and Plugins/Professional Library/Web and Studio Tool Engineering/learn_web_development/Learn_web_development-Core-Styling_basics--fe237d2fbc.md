---
title: MDN — CSS styling basics
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 32f0280594b4f0858cba44a53aea611cfb0ef78aae32f25de1fcbfef087f37ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1605
---

# MDN — CSS styling basics

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [Advanced styling effects](Learn_web_development-Core-Styling_basics-Advanced_styling_effect--e6334b2834.md) · [Attribute selectors](Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md) · [Backgrounds and borders](Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) · [Basic CSS selectors](Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [The box model](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module`

## Reference text

[MDN NextMenu — Learn_web_development/Core/Styling_basics/What_is_CSS](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics)

CSS (Cascading Style Sheets) is used to style and layout web pages — for example, to alter the font, color, size, and spacing of your content, split it into multiple columns, or add animations and other decorative features. This module provides all the CSS fundamentals you'll need for now, including syntax, features, and techniques.

## Prerequisites

Before starting this module, you should have a basic work environment set up (as detailed in [Installing basic software](Learn_web_development-Getting_started-Environment_setup-Installin--1c1ca8c770.md)), and understand how to create and manage files (as detailed in [Dealing with files](Learn_web_development-Getting_started-Environment_setup-Dealing_w--984cd23977.md)). You should also be familiar with HTML (work through our [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) module if not).

> [!NOTE]
> If you are working on a computer, tablet, or another device where you can't create files, you can try running the code in an online editor such as [CodePen](https://codepen.io/) or [JSFiddle](https://jsfiddle.net/).

## Tutorials and challenges

- [What is CSS?](Learn_web_development-Core-Styling_basics-What_is_CSS--e240e22020.md)
  - : CSS allows you to create great-looking web pages, but how does it work under the hood? This article explains what CSS is, what the basic syntax looks like, and how your browser applies CSS to HTML to style it.
- [Getting started with CSS](Learn_web_development-Core-Styling_basics-Getting_started--175a533665.md)
  - : In this article, we will take a simple HTML document and apply CSS to it, learning some practical details of the language along the way. We will also review the CSS syntax features you've not looked at yet.
- [Styling a biography page](Learn_web_development-Core-Styling_basics-Styling_a_bio_page--b6ec2a6a8a.md) <sup>Challenge</sup>
  - : In this challenge you will style a simple biography page, testing you on some of the skills you learned in the last couple of lessons including writing selectors, coloring backgrounds, and text styling. We will also invite you to look up some basic CSS features that we haven't covered, to test your research skills.
- [Basic CSS selectors](Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md)
  - : In this article we'll recap some selector fundamentals, including the basic type, class, and ID selectors.
- [Attribute selectors](Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md)
  - : As you know from your study of HTML, elements can have attributes that give further detail about the element being marked up. In CSS you can use attribute selectors to target elements with certain attributes. This lesson will show you how to use these very useful selectors.
- [Pseudo-classes and pseudo-elements](Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md)
  - : The next set of selectors we will look at are referred to as **pseudo-classes** and **pseudo-elements**. There are a large number of these, and they often serve quite specific purposes. Once you know how to use them, you can look through the different types to see if there is something which works for the task you are trying to achieve.
- [Combinators](Learn_web_development-Core-Styling_basics-Combinators--559ec5cac0.md)
  - : The final selectors we will look at are called combinators. Combinators are used to combine other selectors in a way that allows us to select elements based on their location in the DOM relative to other elements (for example, child or sibling).
- [The box model](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md)
  - : Everything in CSS has a box around it, and understanding these boxes is key to being able to create more complex layouts with CSS, or to align items with other items. In this lesson, we will take a look at the CSS _Box model_. You'll get an understanding of how it works and the terminology that relates to it.
- [Handling conflicts](Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md)
  - : The aim of this lesson is to develop your understanding of some of the most fundamental concepts of CSS — the cascade, specificity, and inheritance — which control how CSS is applied to HTML and how conflicts between style declarations are resolved.
- [Fixing blog page styles](Learn_web_development-Core-Styling_basics-Fixing_blog_styles--2dfc2df148.md) <sup>Challenge</sup>
  - : In this challenge we give you a basic blog page example that is partially styled. We need you to fix some problems with the existing CSS and add some styles to finish it off. Along the way we will test your knowledge of selectors, the box model, and conflicts/cascade.
- [Values and units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)
  - : CSS rules contain [declarations](../web-css/Web-CSS-Guides-Syntax-Introduction--bff64a3652.md), which in turn are composed of properties and values. Each property used in CSS has a **value type** that describes what kind of values it is allowed to have. In this lesson, we will take a look at some of the most frequently used value types, what they are, and how they work.
- [Sizing items in CSS](Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md)
  - : Understanding how big the different features in your design will be is important. In this lesson we will summarize the various ways elements get a size via CSS and define a few terms about sizing that will help you in the future.
- [Backgrounds and borders](Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md)
  - : In this lesson, we will take a look at some of the creative things you can do with CSS backgrounds and borders. From adding gradients, background images, and rounded corners, backgrounds and borders are the answer to a lot of styling questions in CSS.
- [Challenge: Sizing and decorating a content panel](Learn_web_development-Core-Styling_basics-Size_decorate_content_p--3df58f3753.md) <sup>Challenge</sup>
  - : In this challenge you are provided with a lightly styled page structure that renders a content panel, with a heading at the top and a button bar at the bottom. We want you to follow the instructions to size and decorate it, producing an interesting layout as a result. Along the way, we'll test your knowledge of CSS values and units, sizing, and backgrounds and borders.
- [Overflowing content](Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md)
  - : Overflow is what happens when there is too much content to fit inside an element box. In this lesson, you will learn how to manage overflow using CSS.
- [Images, media, and form elements](Learn_web_development-Core-Styling_basics-Images_media_forms--43b1aa9205.md)
  - : In this lesson we will take a look at how certain special elements are treated in CSS. Images, other media, and form elements behave a little differently from regular boxes in terms of your ability to style them with CSS. Understanding what is and isn't possible can save some frustration, and this lesson will highlight some of the main things that you need to know.
- [Styling tables](Learn_web_development-Core-Styling_basics-Tables--8d8f0768ad.md)
  - : Styling an HTML table isn't the most glamorous job in the world, but sometimes we all have to do it. This article explains how to make HTML tables look good, with some specific table styling techniques highlighted.
- [Debugging CSS](Learn_web_development-Core-Styling_basics-Debugging_CSS--d351ec7626.md)
  - : This article will give you guidance on how to go about debugging a CSS problem, and show you how the DevTools included in all modern browsers can help you to find out what is going on.

## Test your skills

You will find "Test your skills" articles placed between the tutorial articles to check whether you have retained the most important information before you move on. If you want to explore all of these together, you can find them listed at [Test your skills: CSS styling basics](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Test_your_skills).

## Additional tutorials

These tutorials are not part of the learning pathway, but they are interesting nonetheless — you should consider these as stretch goals, to optionally study when you are done with the main Core articles.

- [Advanced styling effects](Learn_web_development-Core-Styling_basics-Advanced_styling_effect--e6334b2834.md)
  - : This article acts as a box of tricks, providing an introduction to some interesting advanced styling features such as box shadows, blend modes, and filters.
- [Cascade layers](Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md)
  - : This lesson aims to introduce you to [cascade layers](../web-css/Web-CSS-Reference-At-rules--layer--f3dc42e736.md), a more advanced feature that builds on the fundamental concepts of the [CSS cascade](../web-css/Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) and [CSS specificity](../web-css/Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md).
- [Handling different text directions](Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md)
  - : In recent years, CSS has evolved in order to better support different directionality of content, including right-to-left but also top-to-bottom content (such as Japanese) — these different directionalities are called writing modes. As you progress in your study and begin to work with layout, an understanding of writing modes will be very helpful to you, therefore we will introduce them in this article.
- [Organizing CSS](Learn_web_development-Core-Styling_basics-Organizing--4c8c243c94.md)
  - : As you start to work on larger stylesheets and big projects you will discover that maintaining a huge CSS file can be challenging. In this article we will take a brief look at some best practices for writing your CSS to make it easily maintainable, and some of the solutions you will find in use by others to help improve maintainability.

## See also

- [Learn HTML and CSS](https://scrimba.com/learn-html-and-css-c0p?via=mdn), Scrimba <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup>
  - : [Scrimba's](https://scrimba.com/?via=mdn) _Learn HTML and CSS_ course teaches you HTML and CSS through building and deploying five awesome projects, with fun interactive lessons and challenges taught by knowledgeable teachers.
- [Write your first lines of CSS!](https://scrimba.com/the-frontend-developer-career-path-c0j/~015?via=mdn), Scrimba <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup>
  - : This interactive lesson provides a useful introduction to CSS syntax.

[MDN NextMenu — Learn_web_development/Core/Styling_basics/What_is_CSS](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics)
