---
title: MDN — Structuring content with HTML
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df2786ab5a767e30f8fb0c8eeb1f2fa521f6f70e0cab0be9364dd2dc2b5f4b18
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1647
---

# MDN — Structuring content with HTML

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [Advanced text features](Learn_web_development-Core-Structuring_content-Advanced_text_feat--db58b75a28.md) · [Basic HTML syntax](Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md) · [Creating links](Learn_web_development-Core-Structuring_content-Creating_links--9975a3db83.md) · [Debugging HTML](Learn_web_development-Core-Structuring_content-Debugging_HTML--d1705e5750.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/structuring_content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/structuring_content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

[MDN NextMenu — Learn_web_development/Core/Structuring_content/Basic_HTML_syntax](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content)

HTML is the technology that defines the content and structure of any website. Written properly, it should also define the semantics (meaning) of the content in a machine-readable way, which is vital for accessibility, search engine optimization, and making use of the built-in features browsers provide for content to work optimally. This module covers the basics of the language, before looking at key areas such as document structure, links, lists, images, forms, and more.

## Prerequisites

Before starting this module, you don't need any previous HTML knowledge, but you should have at least basic familiarity with using computers and using the web passively (i.e., just looking at it and consuming content). You should have a basic work environment set up (as detailed in [Installing basic software](Learn_web_development-Getting_started-Environment_setup-Installin--1c1ca8c770.md)), and understand how to create and manage files (as detailed in [Dealing with files](Learn_web_development-Getting_started-Environment_setup-Dealing_w--984cd23977.md)). Both are parts of our [Getting started with the web](Learn_web_development-Getting_started-Your_first_website--6f77292e46.md) complete beginner's module.

> [!NOTE]
> If you are working on a computer, tablet, or another device where you can't create files, you can try running the code in an online editor such as [CodePen](https://codepen.io/) or [JSFiddle](https://jsfiddle.net/).

## Tutorials and challenges

- [Basic HTML syntax](Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md)
  - : Covers the absolute basics of [HTML](../glossary/Glossary-HTML--e5274ed210.md), to get you started — we define elements, attributes, and other important terms, and show where they fit in the language. We also show how a typical HTML page is structured and how an HTML element is structured, and explain other important basic language features. Along the way, we'll play with some HTML to get you interested!
- [What's in the head? Web page metadata](Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md)
  - : The [head](https://developer.mozilla.org/en-US/docs/Glossary/Head) of an HTML document is the part that **is not** displayed in the web browser when the page is loaded. It contains metadata information such as the page [title](../web-html/Web-HTML-Reference-Elements-title--b784dd339b.md), links to [CSS](../glossary/Glossary-CSS--1deefa136a.md) (if you want to style your HTML content with CSS), links to custom favicons, and metadata (data about the HTML, such as who wrote it, and important keywords that describe the document).
- [Headings and paragraphs](Learn_web_development-Core-Structuring_content-Headings_and_parag--91e0674571.md)
  - : One of HTML's main jobs is to give text structure so that a browser can display an HTML document the way its developer intends. This article explains how HTML can be used to provide fundamental page structure by defining headings and paragraphs.
- [Emphasis and importance](Learn_web_development-Core-Structuring_content-Emphasis_and_impor--d7860bd222.md)
  - : The previous article looked at why semantics are important in HTML, and focused on headings and paragraphs. This article continues on the theme of semantics, looking at HTML elements that apply emphasis and importance to text (parallel to italics and bold text in print media).
- [Lists](Learn_web_development-Core-Structuring_content-Lists--a495ee5743.md)
  - : Lists are everywhere in life—from your shopping list to the list of directions you subconsciously follow to get to your house every day, to the lists of instructions you are following in these tutorials! It may not surprise you that HTML has a convenient set of elements that allows us to define different types of list. On the web, we have three types of lists: unordered, ordered, and description lists. This lesson shows you how to use the different types.
- [Advanced text features](Learn_web_development-Core-Structuring_content-Advanced_text_feat--db58b75a28.md)
  - : There are many other elements in HTML for defining text semantics, which we didn't get to in the [Emphasis and importance](Learn_web_development-Core-Structuring_content-Emphasis_and_impor--d7860bd222.md) article. The elements described in this article are less known, but still useful to know about (and this is still not a complete list by any means). Here you'll learn about marking up quotations, computer code and other related text, subscript and superscript, contact information, and more.

- [Marking up a letter](Learn_web_development-Core-Structuring_content-Marking_up_a_lette--a878e7dcb4.md) <sup>Challenge</sup>
  - : We all learn to write a letter sooner or later; it is also a useful example to test our text formatting skills. In this challenge, you'll have a letter to mark up as a test for your HTML text formatting skills, as well as hyperlinks and proper use of the HTML `<head>` element.

- [Structuring documents](Learn_web_development-Core-Structuring_content-Structuring_docume--f88a0e39eb.md)
  - : In addition to defining individual parts of your page (such as "a paragraph" or "an image"), HTML also boasts a number of block level elements used to define areas of your website (such as "the header", "the navigation menu", "the main content column"). This article looks into how to plan a basic website structure, and write the HTML to represent this structure.

- [Creating links](Learn_web_development-Core-Structuring_content-Creating_links--9975a3db83.md)
  - : Links (also known as hyperlinks) are really important — they are what makes the Web _a web_. This article shows the syntax required to make a link, and discusses link best practices.

- [Structuring a page of content](Learn_web_development-Core-Structuring_content-Structuring_a_page--116484a041.md) <sup>Challenge</sup>
  - : Structuring a page of content ready for laying it out using CSS is a very important skill to master, so in this challenge you'll be tested on your ability to think about how a page might end up looking, and choose appropriate structural semantics to build a layout on top of.
- [HTML images](Learn_web_development-Core-Structuring_content-HTML_images--e7bc42efc0.md)
  - : In the beginning, the web was just text, and it was really quite boring. Fortunately, it wasn't too long before the ability to embed images (and other more interesting types of content) inside web pages was added. In this article we'll look at how to use the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element in depth, including the basics, annotating it with captions using [figure](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md), and detailing how it relates to [CSS](../glossary/Glossary-CSS--1deefa136a.md) background images.
- [HTML video and audio](Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md)
  - : Now that we are comfortable with adding simple images to a webpage, the next step is to start adding video and audio players to your HTML documents! In this article we'll look at doing just that with the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements; we'll then finish off by looking at how to add captions/subtitles to your videos.
- [Creepy-crawly splash page](Learn_web_development-Core-Structuring_content-Splash_page--ba19ee96b4.md) <sup>Challenge</sup>
  - : In this challenge, we'll test your knowledge of some of the techniques discussed in the last couple of lessons, getting you to add some images and video to a splash page all about bugs and other creepy crawlies.
- [HTML table basics](Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
  - : This article gets you started with HTML tables, covering the very basics such as rows, cells, headings, making cells span multiple columns and rows, and how to group together all the cells in a column for styling purposes.
- [HTML table accessibility](Learn_web_development-Core-Structuring_content-Table_accessibilit--0dd536a691.md)
  - : In this article we look at more HTML table accessibility features such as captions/summaries, grouping your rows into table head, body and footer sections, and scoping columns and rows.
- [Structuring a planet data table](Learn_web_development-Core-Structuring_content-Planet_data_table--bf030a0b14.md) <sup>Challenge</sup>
  - : In this challenge, we provide you with some data on the planets in our solar system. Your job is to structure it into an accessible HTML table.
- [Forms and buttons in HTML](Learn_web_development-Core-Structuring_content-HTML_forms--440e9c1a5c.md)
  - : HTML forms and buttons are powerful tools for interacting with users — most commonly they are used for collecting data from users or allowing them to control a user interface. In this article we provide an introduction to the basics of forms and buttons.
- [Debugging HTML](Learn_web_development-Core-Structuring_content-Debugging_HTML--d1705e5750.md)
  - : Writing HTML is fine, but what if something goes wrong, and you can't work out where the error in the code is? This article will introduce you to some tools that can help you find and fix errors in HTML.

## Test your skills

You will find "Test your skills" articles placed between the tutorial articles to check whether you have retained the most important information before you move on. If you want to explore all of these together, you can find them listed at [Test your skills: HTML](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills).

## Additional tutorials

These tutorials are not part of the learning pathway, but they are interesting nonetheless — you should consider these as stretch goals, to optionally study when you are done with the main Core articles.

- [Including vector graphics in HTML](Learn_web_development-Core-Structuring_content-Including_vector_g--92600fcbef.md)
  - : Vector graphics are very useful in many circumstances — they have small file sizes and are highly scalable, so they don't pixelate when zoomed in or blown up to a large size. In this article we'll show you how to include one in your webpage.
- [From object to iframe — general embedding technologies](Learn_web_development-Core-Structuring_content-General_embedding_--44642f9290.md)
  - : Developers commonly think of embedding media such as images, video and audio into web pages. In this article we take somewhat of a sideways step, looking at some elements that allow you to embed a wide variety of content types into your webpages: the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) and [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) elements. These elements allow you to embed external resources such as other web pages and PDF files.

## See also

- [Learn HTML and CSS](https://scrimba.com/learn-html-and-css-c0p?via=mdn), Scrimba <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup>
  - : [Scrimba's](https://scrimba.com?via=mdn) _Learn HTML and CSS_ course teaches you HTML and CSS through building and deploying five awesome projects, with fun interactive lessons and challenges taught by knowledgeable teachers.
- [Learn HTML](https://www.codecademy.com/learn/learn-html), Codecademy
  - : Another useful resource for learning HTML basics.
- [The basics of semantic HTML](https://scrimba.com/the-frontend-developer-career-path-c0j/~0xid?via=mdn), Scrimba <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup>
  - : This interactive lesson provides a useful description of HTML, with particular emphasis on why the _semantic_ aspect of it is important.

[MDN NextMenu — Learn_web_development/Core/Structuring_content/Basic_HTML_syntax](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content)
