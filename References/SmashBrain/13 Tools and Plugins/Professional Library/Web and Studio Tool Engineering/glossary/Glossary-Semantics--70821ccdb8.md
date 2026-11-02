---
title: MDN — Semantics
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Semantics
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff837cc8c7a0b2a3025b6e3addb329a05831d8d917f7fa3289a9039a5afb3e8e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 519
---

# MDN — Semantics

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SEO](Glossary-SEO--6229f46bcc.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [Introduction to the CSS cascade](../web-css/Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [HTML elements reference](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md) · [`<h1>–<h6>` HTML section heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<article>` HTML article contents element](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Semantics) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/semantics/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/semantics/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In programming, **Semantics** refers to the _meaning_ of a piece of code — for example "what effect does running that line of JavaScript have?", or "what purpose or role does that HTML element have" (rather than "what does it look like?".)

## Semantics in JavaScript

In JavaScript, consider a function that takes a string parameter, and returns an [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) element with that string as its `textContent`. Would you need to look at the code to understand what the function did if it was called `build('Peach')`, or `createLiWithContent('Peach')`?

## Semantics in CSS

In CSS, consider styling a list with `li` elements representing different types of fruits. Would you know what part of the DOM is being selected with `div > ul > li`, or `.fruits__item`?

## Semantics in HTML

In HTML, for example, the [h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element is a semantic element, which gives the text it wraps around the role (or meaning) of "a top level heading on your page."

```html
<h1>This is a top level heading</h1>
```

By default, most browser's [user agent stylesheet](../web-css/Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) will style an [h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) with a large font size to make it _look_ like a heading (although you could style it to look like anything you wanted).

On the other hand, you could make any element _look_ like a top level heading. Consider the following:

```html
<span style="font-size: 32px; margin: 21px 0;">Not a top-level heading!</span>
```

This will render it to look like a top level heading, but it has no semantic value, so it will not get any extra benefits as described above. It is therefore a good idea to use the right HTML element for the right job.

HTML should be coded to represent the _data_ that will be populated and not based on its default presentation styling. Presentation (how it should look), is the sole responsibility of [CSS](../web-css/Web-CSS--2f6ea8623d.md).

Some of the benefits from writing semantic markup are as follows:

- Search engines will consider its contents as important keywords to influence the page's search rankings (see [SEO](Glossary-SEO--6229f46bcc.md))
- Screen readers can use it as a signpost to help visually impaired users navigate a page
- Finding blocks of meaningful code is significantly easier than searching through endless `div`s with or without semantic or namespaced classes
- Suggests to the developer the type of data that will be populated
- Semantic naming mirrors proper custom element/component naming

When approaching which markup to use, ask yourself, "What element(s) best describe/represent the data that I'm going to populate?" For example, is it a list of data?; ordered, unordered?; is it an article with sections and an aside of related information?; does it list out definitions?; is it a figure or image that needs a caption?; should it have a header and a footer in addition to the global site-wide header and footer?; etc.

## Semantic elements

These are _some_ of the roughly 100 semantic [elements](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md) available:

- [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md)
- [aside](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md)
- [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md)
- [figcaption](../web-html/Web-HTML-Reference-Elements-figcaption--21bee4bf12.md)
- [figure](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md)
- [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md)
- [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
- [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md)
- [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md)
- [mark](../web-html/Web-HTML-Reference-Elements-mark--a3c626a1f4.md)
- [nav](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md)
- [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md)
- [summary](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md)
- [time](../web-html/Web-HTML-Reference-Elements-time--7f69c771f9.md)

## See also

- [HTML element reference](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md) on MDN
- [Using HTML sections and outlines](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) on MDN
- [The meaning of semantics in computer science](https://en.wikipedia.org/wiki/Semantics#Computer_science) on Wikipedia
- Related glossary terms:
  - [SEO](Glossary-SEO--6229f46bcc.md)
