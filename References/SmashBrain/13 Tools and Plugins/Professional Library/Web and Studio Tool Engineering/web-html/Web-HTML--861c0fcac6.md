---
title: 'MDN — HTML: HyperText Markup Language'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7eb02a20c56391ab4317a5c3d6f4ac740b4ffcf2b2b572a436842d16e6c903fc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1269
---

# MDN — HTML: HyperText Markup Language

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Core learning modules](../learn_web_development/Learn_web_development-Core--4b4607be08.md) · [Structuring content with HTML](../learn_web_development/Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [HTML: Creating the content](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Creating--e91c35dd79.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [Applying color to HTML elements using CSS](../web-css/Web-CSS-Guides-Colors-Applying_color--16154875a8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

**HTML** (HyperText Markup Language) is the most basic building block of the Web. It defines the meaning and structure of web content. Other technologies besides HTML are generally used to describe a web page's appearance/presentation ([CSS](../web-css/Web-CSS--2f6ea8623d.md)) or functionality/behavior ([JavaScript](../web-javascript/Web-JavaScript--814772e047.md)).

"Hypertext" refers to text containing links that connect web pages to one another, either within a single website or between websites. Links are a fundamental aspect of the Web. By uploading content to the Internet and linking it to pages created by other people, you become an active participant in the World Wide Web.

HTML uses "markup" to annotate text, images, and other content for display in a Web browser. HTML markup includes special "elements" such as [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md), [title](Web-HTML-Reference-Elements-title--b784dd339b.md), [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md), [article](Web-HTML-Reference-Elements-article--4ec738c942.md), [section](Web-HTML-Reference-Elements-section--172d75b2e5.md), [p](Web-HTML-Reference-Elements-p--efd25df974.md), [div](Web-HTML-Reference-Elements-div--54711d13fa.md), [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md), [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md), [audio](Web-HTML-Reference-Elements-audio--6720109902.md), [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md), [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md), [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [search](Web-HTML-Reference-Elements-search--efb38fa8a6.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md), [video](Web-HTML-Reference-Elements-video--d2898f71cf.md), [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md), [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md), [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md) and many others.

An HTML element is set off from other text in a document by "tags", which consist of the element name surrounded by `<` and `>`. The name of an element inside a tag is case-insensitive. That is, it can be written in uppercase, lowercase, or a mixture. For example, the `<title>` tag can be written as `<Title>`, `<TITLE>`, or in any other way. However, the convention and recommended practice is to write tags in lowercase.

The articles below can help you learn more about HTML.

## Beginner's tutorials

Our [learn web development core modules](../learn_web_development/Learn_web_development-Core--4b4607be08.md) contain modern, up-to-date tutorials covering HTML fundamentals.

- [Your first website: Creating the content](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Creating--e91c35dd79.md)
  - : This article provides a brief tour of what HTML is and how to use it, aimed at people who are completely new to web development.
- [Structuring content with HTML](../learn_web_development/Learn_web_development-Core-Structuring_content--5f44fc4322.md)
  - : This module covers the basics of the HTML language, before looking at key areas such as document structure, links, lists, images, forms, and more.
- [HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
  - : Forms are a very important part of the Web — these provide much of the functionality you need for interacting with websites, e.g., registering and logging in, sending feedback, buying products, and more. This module gets you started with creating the client-side/front-end parts of forms.

## Guides

The [HTML guides](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides) help you build with HTML on the web. They cover topics such as forms, CORS, content preloading, and responsive images.

- [HTML cheatsheet for syntax and common tasks](Web-HTML-Guides-Cheatsheet--c1976b595c.md)
  - : Quick reference for common HTML syntax and tasks.
- [Using HTML comments `<!-- … -->`](Web-HTML-Guides-Comments--dbd1ce324f.md)
  - : HTML comments are used to add explanatory notes to the markup or to prevent the browser from interpreting specific parts of the document.
- [Using HTML form validation and the Constraint Validation API](Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
  - : HTML5 introduced constraint validation to ease form validation on the client side. Basic constraints can be checked without JavaScript by setting attributes on form elements.
- [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md)
  - : HTML is comprised of several kinds of content, each of which is allowed to be used in certain contexts and is disallowed in others. Similarly, each context has a set of other content categories it can contain and elements that can or can't be used in them. This is a guide to these categories.
- [Using date and time formats in HTML](Web-HTML-Guides-Date_and_time_formats--e336f2d1fd.md)
  - : Certain HTML elements use date and/or time values. This guide describes the formats of the strings that specify these values.
- [Using microdata in HTML](Web-HTML-Guides-Microdata--c94b750191.md)
  - : Microdata is used to nest metadata within existing content on web pages. Search engines and web crawlers can extract and process microdata to provide a richer browsing experience.
- [Using microformats in HTML](Web-HTML-Guides-Microformats--8b601cdf1d.md)
  - : Microformats are standards used to embed semantics and structured data in HTML for use by social web applications, search engines, aggregators, and other tools.
- [Understanding quirks and standards modes](Web-HTML-Guides-Quirks_mode_and_standards_mode--5144fe5e50.md)
  - : Historical information on quirks mode and standards mode.
- [Using responsive images in HTML](Web-HTML-Guides-Responsive_images--7a568dc8f4.md)
  - : Learn about responsive images that work well on devices with widely differing screen sizes, resolutions, and other features, improving performance across different devices.
- [Media types and formats on the web](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)
  - : The [audio](Web-HTML-Reference-Elements-audio--6720109902.md) and [video](Web-HTML-Reference-Elements-video--d2898f71cf.md) elements allow you to play audio and video media natively within your content without the need for external software support.

## How to

- [Define terms with HTML](Web-HTML-How_to-Define_terms_with_HTML--b21b8bb5a8.md)
  - : HTML provides several ways to convey description semantics, whether inline or as structured glossaries. This article shows how to properly mark up keywords when defining them.
- [Use data attributes](Web-HTML-How_to-Use_data_attributes--03342fb2f0.md)
  - : HTML5 is designed with extensibility in mind for data that should be associated with a particular element but need not have any defined meaning. `data-*` attributes allow us to store extra information on standard, semantic HTML elements.
- [Use cross-origin images in a canvas](Web-HTML-How_to-CORS_enabled_image--c7544e165a.md)
  - : Some HTML elements that provide support for [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md), such as [img](Web-HTML-Reference-Elements-img--54b84efd38.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md), have a `crossorigin` attribute (`crossOrigin` property), which lets you configure the CORS requests for the element's fetched data.
- [Add a hitmap on top of an image](Web-HTML-How_to-Add_a_hit_map_on_top_of_an_image--240622f884.md)
  - : Image maps allow hyperlinks to be associated with different parts of an image. This article shows how to create and implement them.
- [Author fast-loading HTML pages](Web-HTML-How_to-Author_fast-loading_HTML_pages--9db1db5b2c.md)
  - : These tips are based on common knowledge and experimentation. An optimized web page not only provides for a more responsive site for your visitors but also reduces the load on your web servers and internet connection.
- [Add JavaScript to your web page](Web-HTML-How_to-Add_JavaScript_to_your_web_page--f5b8fbf08e.md)
  - : This article explains how to add JavaScript code to an HTML file.

## Reference

HTML consists of **elements**, each of which may be modified by some number of **attributes**. HTML documents are connected to each other with **links**. Browse the complete [HTML reference](Web-HTML-Reference--8998f45c43.md) documentation.

- [HTML elements](Web-HTML-Reference-Elements--6f3a470c29.md)
  - : Reference for all HTML [elements](https://developer.mozilla.org/en-US/docs/Glossary/Element).
- [HTML attributes](Web-HTML-Reference-Attributes--abac20c47e.md)
  - : Reference for all HTML attributes. Attributes are additional values that configure elements or adjust their behavior in various ways.
- [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md)
  - : Reference for global attributes that may be specified on all HTML elements, _even those not specified in the standard_. This means that any non-standard elements must still permit these attributes, even though those elements make the document HTML5-noncompliant.

### Attributes by element

- [Input types](Web-HTML-Reference-Elements-input--468e218f3a.md)
  - : Used to create interactive controls for web-based forms.
- [Script types](Web-HTML-Reference-Elements-script-type--df7a3b8fa4.md)
  - : Indicates the type of script represented by the element.
- [meta name](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)
  - : Provides metadata in name-value pairs for the whole page.

### Attribute values

- [rel keywords](Web-HTML-Reference-Attributes-rel--a25936ab9e.md)
  - : Defines the relationship between a linked resource and the current document.

## Related topics

- [Applying color to HTML elements using CSS](../web-css/Web-CSS-Guides-Colors-Applying_color--16154875a8.md)
  - : This article covers most of the ways you use CSS to add color to HTML content, listing what parts of HTML documents can be colored and what CSS properties to use when doing so.
