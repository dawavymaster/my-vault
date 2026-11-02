---
title: MDN — `white-space-collapse` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/white-space-collapse
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bac3262d6ad310da05ac3bdb32b93209cd87314701ecc730e39fb68819ee9771
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — `white-space-collapse` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) · [Handling whitespace](Web-CSS-Guides-Text-Whitespace--f739860ad3.md) · [`text-wrap-mode` CSS property](Web-CSS-Reference-Properties-text-wrap-mode--9f31d6e5fb.md) · [`white-space` CSS property](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/white-space-collapse) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/white-space-collapse/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/white-space-collapse/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.white-space-collapse`

## Reference text

The **`white-space-collapse`** [CSS](Web-CSS--2f6ea8623d.md) property controls how [white space](https://developer.mozilla.org/en-US/docs/Glossary/whitespace) inside an element is collapsed.

> [!NOTE]
> The `white-space-collapse` and [text-wrap-mode](Web-CSS-Reference-Properties-text-wrap-mode--9f31d6e5fb.md) properties can be declared together using the [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md) shorthand property.

## Syntax

```css
/* Keyword values */
white-space-collapse: collapse;
white-space-collapse: preserve;
white-space-collapse: preserve-breaks;
white-space-collapse: preserve-spaces;
white-space-collapse: break-spaces;

/* Global values */
white-space-collapse: inherit;
white-space-collapse: initial;
white-space-collapse: revert;
white-space-collapse: revert-layer;
white-space-collapse: unset;
```

The `white-space-collapse` property is specified as a single keyword chosen from the list of values below.

### Values

- `collapse`
  - : White space sequences are [collapsed](Web-CSS-Guides-Text-Whitespace--f739860ad3.md).
- `preserve`
  - : White space sequences and segment break characters are preserved.
- `preserve-breaks`
  - : White space sequences are collapsed, while segment break characters are preserved.
- `preserve-spaces`
  - : White space sequences are preserved, while tabs and segment break characters are converted to spaces.
- `break-spaces`
  - : The behavior is identical to `preserve`, except that:
    - Any sequence of preserved white space always takes up space, including at the end of the line.
    - A line-breaking opportunity exists after every preserved white space character, including between white space characters.
    - Preserved spaces take up space and do not hang, thus affecting the box's intrinsic sizes ([min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) size and [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) size).

> [!NOTE]
> _Segment break characters_ are characters such as line feeds that cause text to break onto new lines.

> [!NOTE]
> The [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) module defines a `discard` value for the `white-space-collapse` property to discard all white space in the element, however, this is not supported in any browsers.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/white-space-collapse)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/white-space-collapse)

## Examples

### HTML

<!-- prettier-ignore-start -->
```html
<h2 class="collapse">Default behavior;
  all   whitespace   is   collapsed
  in    the          heading       .</h2>

<h2 class="preserve">In this case
  all   whitespace   is   preserved
  in    the          heading       .</h2>

<h2 class="preserve-breaks">In this case only
  the   line breaks  are  preserved
  in    the          heading       .</h2>

<h2 class="preserve-spaces">In this case only
  the   spaces       are  preserved
  in    the          heading       .</h2>
```
<!-- prettier-ignore-end -->

### CSS

```css
.collapse {
  white-space-collapse: collapse;
}

.preserve {
  white-space-collapse: preserve;
}

.preserve-breaks {
  white-space-collapse: preserve-breaks;
}

.preserve-spaces {
  white-space-collapse: preserve-spaces;
}

h2 {
  font-size: 1.6rem;
  font-family: monospace;
  border-bottom: 1px dotted #cccccc;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/white-space-collapse)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/white-space-collapse)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/white-space-collapse)

## See also

- Shorthand for `white-space-collapse` and [text-wrap-mode](Web-CSS-Reference-Properties-text-wrap-mode--9f31d6e5fb.md): The [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md) property.
- [CSS text module](Web-CSS-Guides-Text--f85f254c2a.md)
- [Handling whitespace in CSS](Web-CSS-Guides-Text-Whitespace--f739860ad3.md)
