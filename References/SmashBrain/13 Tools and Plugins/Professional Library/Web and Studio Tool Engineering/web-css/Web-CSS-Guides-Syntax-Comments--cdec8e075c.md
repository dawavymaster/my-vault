---
title: MDN — Comments
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Comments
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6b3bf5d7687161a521d01e58656128613c12bc6678a06b0860cf643671750fa8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — Comments

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) · [CSS error handling](Web-CSS-Guides-Syntax-Error_handling--fdbab564ee.md) · [Introduction to CSS syntax: declarations, rulesets, and statements](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) · [`<style>` HTML style information element](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Comments) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/syntax/comments/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/syntax/comments/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://drafts.csswg.org/css-syntax-3/#consume-comment`

## Reference text

A CSS **comment** is used to add explanatory notes to the code or to prevent the browser from interpreting specific parts of the style sheet. By design, comments have no effect on the layout of a document.

## Syntax

Comments can be placed wherever white space is allowed within a style sheet. They can be used on a single line, or traverse multiple lines.

```css
/* Comment */
```

## Examples

```css
/* A one-line comment */

/*
A comment
which stretches
over several
lines
*/

/* The comment below is used to
   disable specific styling */
/*
span {
  color: blue;
  font-size: 1.5em;
}
*/
```

## Notes

The `/* */` comment syntax is used for both single and multiline comments. There is no other way to specify comments in external style sheets. However, when using the [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element, you may use `<!-- -->` to hide CSS from older browsers, although this is not recommended. As with most programming languages that use the `/* */` comment syntax, comments cannot be nested. In other words, the first instance of `*/` that follows an instance of `/*` closes the comment.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Comments)

## See also

- [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) module
- [Syntax](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) guide
- [CSS error handling](Web-CSS-Guides-Syntax-Error_handling--fdbab564ee.md)
