---
title: 'MDN — ARIA: search role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/search_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82db6117efad5e84a8dd13f6b7b039bf7773f70f5b2808c7ea9352220e0c72cc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 467
---

# MDN — ARIA: search role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: form role](Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md) · [`<h1>–<h6>` HTML section heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/search_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/search_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/search_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#search', 'https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/search.html']`

## Reference text

The `search` role is used to identify the search functionality; the section of the page used to search the page, site, or collection of sites.

```html
<form role="search">
  <!-- search input -->
</form>
```

## Description

The `search` role is [a landmark](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) role that can be added to the container element that encompasses all of the elements that combined to form the search feature of the document or application, including a descendant [`<input type="search">`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md). If a document includes more than one search, each should have a unique label, unless they are the same search repeated, then use the same name. There is an [`input` of type `search`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md), though this does not define a search landmark by itself. Using [search](../web-html/Web-HTML-Reference-Elements-search--efb38fa8a6.md) is an alternative way to define a search landmark.

## Examples

When a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) is a search form, use the `search` role instead of [`form`](Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md) role.

```html
<form id="search" role="search">
  <label for="search-input">Search this site</label>
  <input type="search" id="search-input" name="search" spellcheck="false" />
  <input value="Submit" type="submit" />
</form>
```

## Accessibility concerns

[Landmark roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) are intended to be used sparingly, to identify larger overall sections of the document. Using too many landmark roles can create "noise" in screen readers, making it difficult to understand the overall layout of the page.

## Best practices

### Prefer HTML

Using the [search](../web-html/Web-HTML-Reference-Elements-search--efb38fa8a6.md) element will automatically communicate that the element has a role of `search`. If possible, prefer using the semantic `<search>` element instead of the `search` role.

If your `<input>` of type `search` is already contained within a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md), then wrapping the form in another `<search>` element may be unnecessary markup. In this case, using `role="search"` on the `<form>` itself is acceptable.

### Labeling landmarks

#### Multiple landmarks

If there is more than one `search` landmark role in a document, provide a label for each landmark. This label will allow an assistive technology user to be able to quickly understand the purpose of each landmark.

```html
<form id="site-search" role="search" aria-label="Sitewide">
  <!-- search input -->
</form>

…

<form id="page-search" role="search" aria-label="On this page">
  <!-- search input -->
</form>
```

#### Repeated landmarks

If a `search` landmark role in a document is repeated in a document, and both landmarks have identical content, use the same label for each landmark. An example of this would be repeating the sitewide search at the top and bottom of the page.

```html
<header>
  <form id="site-search-top" role="search" aria-label="Sitewide">
    <!-- search input -->
  </form>
</header>

…

<footer>
  <form id="site-search-bottom" role="search" aria-label="Sitewide">
    <!-- search input -->
  </form>
</footer>
```

#### Redundant descriptions

Screen readers will announce the type of role the landmark is. Because of this, you do not need to describe what the landmark is in its label. For example, a declaration of `role="search"` with an [`aria-label="Sitewide search"`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) may be announced redundantly as, "sitewide search search".

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/search_role)

## See also

- The [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element
- The [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element
- The [search](../web-html/Web-HTML-Reference-Elements-search--efb38fa8a6.md) element
- [`<input type="search">`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md)
- [Using HTML sections and outlines](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)
