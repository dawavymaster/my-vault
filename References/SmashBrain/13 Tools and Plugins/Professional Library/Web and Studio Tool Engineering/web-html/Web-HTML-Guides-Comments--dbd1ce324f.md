---
title: MDN — Using HTML comments <!-- … -->
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Comments
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 382c8d46433c3ce3b402e81e74c727eded293ff2f955364adea03d15d0ecb17c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 365
---

# MDN — Using HTML comments <!-- … -->

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute](../glossary/Glossary-Attribute--2c768efc91.md) · [Node](../web-api/Web-API-Node--b814dc1657.md) · [Comments](../web-css/Web-CSS-Guides-Syntax-Comments--cdec8e075c.md) · [`<html>` HTML document root element](Web-HTML-Reference-Elements-html--8e0215d858.md) · [`<script>` HTML script element](Web-HTML-Reference-Elements-script--95b9671d49.md) · [`<style>` HTML style information element](Web-HTML-Reference-Elements-style--95c6887f65.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Comments) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/guides/comments/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/guides/comments/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://html.spec.whatwg.org/multipage/syntax.html#comments`

## Reference text

An HTML **comment** is used to add explanatory notes to the markup or to prevent the browser from interpreting specific parts of the document.

Comments start with the string `<!--` and end with the string `-->`, generally with text in between. This text cannot start with the string `>` or `->`, cannot contain the strings `-->` or `--!>`, nor end with the string `<!-`, though `<!` is allowed.

The browser ignores comments as it renders the code. In other words, they are not visible on the page - just in the code. HTML comments are a way for you to write helpful notes about your code or logic.

The above is true for [XML](https://developer.mozilla.org/en-US/docs/Web/XML) comments as well. In addition, in XML, such as in [SVG](../web-svg/Web-SVG--08f1599d21.md) or [MathML](../web-mathml/Web-MathML--414559e9bd.md) markup, a comment cannot contain the character sequence `--`.

Comments can be used on a single line, or span multiple lines. They can be used in the following places:

- Before and after the [Doctype](https://developer.mozilla.org/en-US/docs/Glossary/Doctype)
- Before and after the [html](Web-HTML-Reference-Elements-html--8e0215d858.md) element
- As the content of most elements except: [script](Web-HTML-Reference-Elements-script--95b9671d49.md), [style](Web-HTML-Reference-Elements-style--95c6887f65.md), [title](Web-HTML-Reference-Elements-title--b784dd339b.md), [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), because these elements interpret their content as raw text

> [!NOTE]
> While `<script>` elements should not have HTML comments and should use [JavaScript comments](../web-javascript/Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) instead, there was a legacy practice to enclose the whole script content in an HTML comment so ancient browsers that don't support JavaScript don't render it as text. This is now a [legacy feature of JavaScript itself](../web-javascript/Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) and you should not rely on it.

## Syntax

```html
<!-- Comment -->
```

## Examples

```html
<!-- A one-line comment -->

<!--
A comment
that stretches
over several
lines
-->

<!-- The comment below disables
   the HTML contained within -->
<!--
<p>
   This content will not be rendered.
</p>
-->
```

## Notes

HTML comments are only permitted as content. You cannot use it within a tag, such as before an HTML [attribute](../glossary/Glossary-Attribute--2c768efc91.md).

As with most programming languages that use the `<!-- -->` comment syntax, comments cannot be nested. In other words, the first instance of `-->` that follows an instance of `<!--` closes the comment.

While comments do start with a `<` and end in a `>`, a comment is not an HTML element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Comments)

## See also

- [Comments in JavaScript](../web-javascript/Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md)
- [Comments in CSS](../web-css/Web-CSS-Guides-Syntax-Comments--cdec8e075c.md)
- [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment) API (`Comment` inherits from [Node](../web-api/Web-API-Node--b814dc1657.md))
