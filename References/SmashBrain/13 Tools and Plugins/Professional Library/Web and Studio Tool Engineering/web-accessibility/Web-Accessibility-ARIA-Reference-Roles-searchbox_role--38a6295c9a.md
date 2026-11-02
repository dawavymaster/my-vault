---
title: 'MDN — ARIA: searchbox role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/searchbox_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 650504352ed8d58678d3ed3a8a0b634bdde8df77d0ab55e398a4982051455385
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 299
---

# MDN — ARIA: searchbox role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: search role](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md) · [ARIA: textbox role](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<input type="search">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/searchbox_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/searchbox_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/searchbox_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#searchbox`

## Reference text

The `searchbox` role indicates an element is a type of `textbox` intended for specifying search criteria.

## Description

The `searchbox` can be used instead of [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md) when the text box is within an element with role [`search`](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md). A `searchbox` is the semantic equivalent is HTML's [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type `search`, [`<input type="search">`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md), which should be used instead if possible.

The `searchbox` must have an accessible name. If the `searchbox` role is applied to an HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element, an associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) should be used.
Otherwise, use [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) if a visible label is present, or [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) if a visible label is not present.

The screen reader will announce "search box", "search edit", or "search field" plus the accessible name. This can be redundant if "search" is included in the label.

## Examples

```html
<div tabindex="0" aria-label="search" role="searchbox" contenteditable></div>
```

While the above is valid, it is simpler, more concise, and less redundant to the screen reader user to write:

```html
<input type="search" />
```

The following is a search form with a searchbox and button, ARIA live region, and container for search results.

```html
<form role="search">
  <input
    type="search"
    role="searchbox"
    aria-description="search results will appear below"
    id="search"
    value="" />
  <label for="search">Search this site</label>
  <button>Submit search</button>
</form>
<div aria-live="polite" role="region" aria-atomic="true">
  <div class="sr-only"></div>
</div>
<div id="search-results"></div>
```

Including `role="searchbox"` when the form is a `search` and the label indicates the element is a search may result in assistive technology announcing something along the lines of "search search this site search box", which is redundant. The inclusion of `role="searchbox"` is not necessary:

```html
<input
  type="search"
  aria-description="search results will appear below"
  id="search"
  value="" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/searchbox_role)

## See also

- [`<input type="search">`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md)
- [ARIA: `search` role](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md)
- [ARIA: `textbox` role](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)
