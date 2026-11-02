---
title: MDN — Void element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Void_element
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 276eed691844b9c689b44e00f8a02c2c092353ea5cb23e17ef1801f2ca25eb7c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 454
---

# MDN — Void element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG](Glossary-SVG--c3ad06a176.md) · [`<area>` HTML image map area element](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) · [`<base>` HTML document base URL element](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md) · [`<br>` HTML line break element](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md) · [`<col>` HTML table column element](../web-html/Web-HTML-Reference-Elements-col--19342324c8.md) · [`<embed>` HTML embed external content element](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Void_element) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/void_element/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/void_element/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **void element** is an [element](https://developer.mozilla.org/en-US/docs/Glossary/element) in HTML that **cannot** have any child nodes (i.e., nested elements or text nodes). Void elements only have a start tag; end tags must not be specified for void elements.

In HTML, a void element must not have an end tag. For example, `<input type="text"></input>` is invalid HTML. In contrast, SVG or MathML elements that cannot have any child nodes may use an end tag instead of XML self-closing-tag syntax in their start tag.

The [HTML](https://html.spec.whatwg.org/multipage/), [SVG](https://w3c.github.io/svgwg/svg2-draft/), and [MathML](https://w3c.github.io/mathml/spec.html) specifications define very precisely what each element can contain. So, some combinations of tags have no semantic meaning.

Although there is no way to mark up a void element as having any children, child nodes can be added programmatically to the element in the DOM using JavaScript. But that is not a good practice, as the outcome will not be reliable.

The void elements in HTML are as follows:

- [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md)
- [base](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md)
- [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md)
- [col](../web-html/Web-HTML-Reference-Elements-col--19342324c8.md)
- [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)
- [hr](../web-html/Web-HTML-Reference-Elements-hr--77f78e7360.md)
- [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)
- [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)
- [param](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/param) *[deprecated]*
- [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md)
- [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md)
- [wbr](../web-html/Web-HTML-Reference-Elements-wbr--1562e44e71.md)

## Self-closing tags

_Self-closing tags (`<tag />`) do not exist in HTML._

If a trailing `/` (slash) character is present in the start tag of an HTML element, HTML parsers ignore that slash character. This is especially important to remember for elements such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) or [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) that do require a closing tag. In these cases, adding a trailing slash in the start tag does not close the element. Instead, the trailing slash is ignored, and the element is treated as open until an explicit closing tag is encountered or until the parser implicitly closes the element based on the HTML structure and parsing rules. For example, in the case of `<div/>Some text`, browsers interpret this as `<div>Some text</div>`, treating the slash as ignored and considering the div element to encapsulate the text that follows.

However, some code formatters add the trailing slash character to the start tags of void elements to make them XHTML-compatible and more readable. For example, some code formatters will convert `<input type="text">` to `<input type="text" />`.

Self-closing tags are required in void elements in [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML), [XHTML](https://developer.mozilla.org/en-US/docs/Glossary/XHTML), and [SVG](Glossary-SVG--c3ad06a176.md) (e.g., `<circle cx="50" cy="50" r="50" />`).

In SVG and MathML, an element without any child nodes can be marked as self-closing by adding a trailing slash to its start tag. If an element's start tag is marked as self-closing, the element must not have an end tag.

> [!NOTE]
> If a trailing `/` (slash) character in a start tag is directly preceded by an unquoted attribute value — with no space between — the slash becomes a part of the attribute value rather than being discarded by the parser. For example, the markup `<img src=http://www.example.com/logo.svg/>` results in the `src` attribute having the value `http://www.example.com/logo.svg/` — which makes the URL wrong.

## See also

- [Replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/Replaced%20elements)
