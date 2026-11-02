---
title: MDN — `dir` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a0131d0daab2928424f8488ff391d12a612bca780184b520bb4ccd12879b5ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1088
---

# MDN — `dir` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BiDi](../glossary/Glossary-BiDi--d8dc4916f9.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) · [HTMLElement: dir property](../web-api/Web-API-HTMLElement-dir--8a3ede7584.md) · [ShadowRoot](../web-api/Web-API-ShadowRoot--5907a1a93f.md) · [`direction` CSS property](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/dir/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/dir/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.dir`

## Reference text

The **`dir`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute that sets the element's _base text direction_ and directionally isolates its contents from surrounding text.

[MDN InteractiveExample — HTML Demo: dir](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir)

```html interactive-example
<p dir="rtl">
  This paragraph is in English but incorrectly goes right to left.
</p>
<p dir="ltr">This paragraph is in English and correctly goes left to right.</p>

<hr />

<p lang="ar">هذه الفقرة باللغة العربية ولكن بشكل خاطئ من اليسار إلى اليمين.</p>
<p lang="ar" dir="auto">
  هذه الفقرة باللغة العربية ، لذا يجب الانتقال من اليمين إلى اليسار.
</p>
```

## Values

It can have the following values:

- `ltr`, which sets a _left-to-right_ base direction;
- `rtl`, which sets a _right-to-left_ base direction;
- `auto`, which lets the user agent determine the base direction from the text, generally using the first character with a strong directionality (skipping `<bdi>`, `<script>`, `<style>`, `<textarea>`, and elements with valid `dir` attributes). For [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) and [pre](Web-HTML-Reference-Elements-pre--104b655c5c.md), the rendering direction is determined separately for each paragraph of text.

> [!NOTE]
> The `auto` value should be used for data with an unknown directionality, like data coming from user input or external data.
>
> If the [`dirname`](Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md) attribute is used when users submit input, it may be possible to render the data with a specified directionality instead of relying on automatic detection.

If unspecified or invalid, the direction is generally [inherited](#inheritance) from the parent element. Omitting `dir` does not enable automatic direction detection.

### Inheritance

If an element has no `dir` attribute, it generally inherits the direction of its [parent element](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentElement), or the [host](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/host) if the parent node is a [ShadowRoot](../web-api/Web-API-ShadowRoot--5907a1a93f.md). If no ancestor sets a direction, the default is left-to-right.

There are exceptions:

- A [bdi](Web-HTML-Reference-Elements-bdi--33b5fd337d.md) element determines its direction from its content, as if `dir="auto"` were set.
- An [`<input type="tel">`](Web-HTML-Reference-Elements-input-tel--6ea42513f0.md) element uses left-to-right direction.

## Usage notes

The base direction is used by the Unicode Bidirectional Algorithm ([BiDi](../glossary/Glossary-BiDi--d8dc4916f9.md)). While characters strongly typed as LTR or RTL (such as Latin, Hebrew, or Arabic letters) establish directionality for themselves and all neutral characters in between (creating "runs" of text), the base direction is necessary in two scenarios:

- It is assumed by neutral characters (like spaces or punctuation) at the boundaries of runs of text with different directionalities, often including at the very beginnings or ends.
- It is used to order runs of text.

For example, consider the first English paragraph in the [Try it](#try_it) demo. There are two runs of text: the English text (LTR due to the Latin characters) and the final period (which is at the end of the `p` element, so assumes the base direction RTL). These runs of text are laid out right-to-left, so the text appears first on the right edge, followed to its left by the period. Similarly, the first Arabic paragraph inherits the LTR base direction from the HTML document, so the RTL Arabic text appears on the left edge, followed to its right by the period (with LTR direction). Both paragraphs are typographically incorrect.

Even for documents in a single script, it is recommended to explicitly set `dir` on the root element, which is especially important for RTL scripts, because the default LTR base direction is wrong. The [`lang`](Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute declares the language, but does not imply the base direction.

This attribute can be overridden by the CSS properties [direction](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md) and [unicode-bidi](../web-css/Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md), if a CSS page is active and the element supports these properties.

As the directionality of the text is semantically related to its content and not to its presentation, it is recommended that web developers use this attribute instead of the related CSS properties when possible. That way, the text will display correctly even on a browser that doesn't support CSS or has the CSS deactivated.

An image can have its `dir` property set to `"rtl"` in which case the HTML attributes `title` and `alt` will be formatted and defined as `"rtl"`.

When a table has its `dir` set to `"rtl"`, the column order is arranged from right to left.

The [bdo](Web-HTML-Reference-Elements-bdo--84262a9664.md) element requires `dir="ltr"` or `dir="rtl"`. On this element, the attribute overrides the characters' intrinsic directionality instead of only setting a base direction.

Browsers might allow users to change the directionality of [input](Web-HTML-Reference-Elements-input--468e218f3a.md) and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements in order to assist with authoring content.
Chrome and Safari provide a directionality option in the contextual menu of input fields.
Firefox uses <kbd>Ctrl</kbd> (Windows)/<kbd>Cmd</kbd> (macOS) + <kbd>Shift</kbd> + <kbd>X</kbd> inside a `<textarea>` to toggle text direction.
These features toggle the `dir` attribute value between `ltr` and `rtl`.

## Examples

### Setting document-level direction

Set `dir="rtl"` on the [html](Web-HTML-Reference-Elements-html--8e0215d858.md) element when the page is predominantly written in a right-to-left script, such as Arabic or Hebrew. Use `dir` on a block within the page when that block needs a different base direction.

In this Arabic document, the English paragraph needs both `dir="ltr"` and `lang="en"`.

```html
<!doctype html>
<html dir="rtl" lang="ar">
  <head>
    <meta charset="utf-8" />
    <title>صفحة عربية</title>
  </head>
  <body>
    <p>محتوى الصفحة باللغة العربية.</p>
    <p dir="ltr" lang="en">This paragraph is in English.</p>
  </body>
</html>
```

### Setting text direction explicitly

This example explicitly sets the base direction of two paragraphs. The base direction affects the default alignment and the placement of punctuation.

```html
<p dir="ltr" lang="en">This sentence is in English and reads left to right.</p>
<p dir="rtl" lang="ar">
  هذه الجملة باللغة العربية وتُقرأ من اليمين إلى اليسار.
</p>
```

### Inline bidirectional text

When an inline phrase has a different base direction from the surrounding text, tightly wrap the whole phrase in an element with the appropriate `dir` value. This also isolates the phrase's direction from its surroundings, so punctuation and numbers outside it are not treated as part of the phrase. Use an existing semantic element, such as [cite](Web-HTML-Reference-Elements-cite--0d62321336.md) for a book title, or a [bdi](Web-HTML-Reference-Elements-bdi--33b5fd337d.md) if no other element is appropriate.

```html
<p dir="rtl" lang="ar">
  اقرأ <cite dir="ltr" lang="en">How the Grinch Stole Christmas!</cite> اليوم.
</p>
```

Note that the exclamation mark, a part of the title, is inside the `<cite>` element. If outside, it will adopt the base direction and therefore appear on the left edge of the title.

### Using dir="auto" for user-generated content

When the direction of text is not known in advance, such as for user comments, use `dir="auto"`. The browser uses the first strongly directional character to determine the element's base direction. This is a heuristic, not language detection: a comment that starts with an English name and continues in Arabic will get a left-to-right base direction. Use an explicit direction when it is known.

Here, the paragraphs represent two possible comments. The comments are written by users, so the site is not aware of their languages during rendering.

```html
<p dir="auto">This comment is in English.</p>
<p dir="auto">هذا التعليق باللغة العربية.</p>
```

The [bdi](Web-HTML-Reference-Elements-bdi--33b5fd337d.md) element offers the same effect, and is terser for inline isolation, especially when no semantic element is appropriate.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).
- [HTMLElement.dir](../web-api/Web-API-HTMLElement-dir--8a3ede7584.md) that reflects this attribute.
- [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md)
- [Creating HTML pages in Arabic, Hebrew and other right-to-left scripts](https://www.w3.org/International/tutorials/bidi-xhtml/index.en.html) on w3.org
