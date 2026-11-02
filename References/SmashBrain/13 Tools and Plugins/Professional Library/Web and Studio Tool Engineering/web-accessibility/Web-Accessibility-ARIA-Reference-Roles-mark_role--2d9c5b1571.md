---
title: 'MDN — ARIA: mark role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/mark_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69c0dad0eb9bf39e657a14f51a894b6bf7b86e86ff0b965a20f8622d6f106d25
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
---

# MDN — ARIA: mark role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-details attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: comment role](Web-Accessibility-ARIA-Reference-Roles-comment_role--68a7f28e7c.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<mark>` HTML mark text element](../web-html/Web-HTML-Reference-Elements-mark--a3c626a1f4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/mark_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/mark_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/mark_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`

## Reference text

The `mark` role denotes content which is marked or highlighted for reference or notation purposes, due to the content's relevance in the enclosing context.

## Description

The `mark` role semantically denotes HTML elements containing text that is marked/highlighted for reference purposes. This is semantically equivalent to the HTML [mark](../web-html/Web-HTML-Reference-Elements-mark--a3c626a1f4.md) element. If possible, you should use this element instead.

Example uses for `mark` are the exact same as the `<mark>` element. They include highlighting text in a quotation which is of special interest but is not marked in the original source material, comparable to using a highlighter pen to mark passages of a print article and indicating portions of the content that are relevant to the user's current activity, such as highlighting text matches found by a search feature.

Don't use `mark` for purely decorative styling such as syntax highlighting.

The `mark` element should not be given an accessible name; both [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) and [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attributes are prohibited on `mark`.

## Examples

In the following example we have a document section that has been commented. The commented section is marked up using `<span role="mark">`.

```html
<p>
  The last half of the song is a slow-rising crescendo that peaks at the
  <span role="mark" aria-details="thread-1">end of the guitar solo</span>,
  before fading away sharply.
</p>

<div role="comment" id="thread-1" data-author="chris">
  <h3>Chris said</h3>
  <p class="comment-text">I really think this moment could use more cowbell.</p>
  <p><time datetime="2022-03-30T19:29">March 30 2022, 19:29</time></p>
</div>
```

The related comment is marked up using an HTML structure wrapped with a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) containing [`role="comment"`](Web-Accessibility-ARIA-Reference-Roles-comment_role--68a7f28e7c.md).

To associate the comment with the text being commented, we need to wrap the commented text with an element containing the [`aria-details`](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) attribute, the value of which should be the ID of the comment.

## Best practices

### Prefer HTML

Using the [mark](../web-html/Web-HTML-Reference-Elements-mark--a3c626a1f4.md) element will automatically communicate a node has a role of `mark`. If at all possible, prefer using it instead.

## Specifications

Will be part of [WAI-ARIA 1.3](https://w3c.github.io/aria/#mark), which is still being drafted.

## See also

- HTML [mark](../web-html/Web-HTML-Reference-Elements-mark--a3c626a1f4.md) element
