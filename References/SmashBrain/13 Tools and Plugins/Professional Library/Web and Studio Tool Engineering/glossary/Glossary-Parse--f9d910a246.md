---
title: MDN — Parse
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Parse
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e4767105b5126ea8bb40f8ebbd43faa9c340a290b119511a27261ffae87bbeb1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 224
---

# MDN — Parse

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [Structuring content with HTML](../learn_web_development/Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [DOMTokenList](../web-api/Web-API-DOMTokenList--3cf287ea19.md) · [async function](../web-javascript/Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Parse) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/parse/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/parse/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Parsing means analyzing and converting a program into an internal format that a runtime environment can actually run, for example the [JavaScript](Glossary-JavaScript--f7bd363848.md) engine inside browsers.

The [browser parses HTML](../learn_web_development/Learn_web_development-Core-Structuring_content--5f44fc4322.md) into a [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) tree. HTML parsing involves [tokenization](../web-api/Web-API-DOMTokenList--3cf287ea19.md) and tree construction. HTML tokens include start and end tags, as well as attribute names and values. If the document is well-formed, parsing it is straightforward and faster. The parser parses tokenized input into the document, building up the document tree.

When the HTML parser finds non-blocking resources, such as an image, the browser will request those resources and continue parsing. Parsing can continue when a CSS file is encountered, but `<script>` tags—particularly those without an [`async`](../web-javascript/Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md) or `defer` attribute—blocks rendering, and pauses parsing of HTML.

When the browser encounters CSS styles, it parses the text into the CSS Object Model (or [CSSOM](https://developer.mozilla.org/en-US/docs/Glossary/CSSOM)), a data structure it then uses for styling layouts and painting. The browser then creates a render tree from both these structures to be able to paint the content to the screen. JavaScript is also downloaded, parsed, and then executed.

JavaScript parsing is done during [compile time](https://developer.mozilla.org/en-US/docs/Glossary/compile%20time) or whenever the [parser](https://developer.mozilla.org/en-US/docs/Glossary/parser) is invoked, such as during a call to a method.

## See also

- [Parse](https://en.wikipedia.org/wiki/Parsing) on Wikipedia
