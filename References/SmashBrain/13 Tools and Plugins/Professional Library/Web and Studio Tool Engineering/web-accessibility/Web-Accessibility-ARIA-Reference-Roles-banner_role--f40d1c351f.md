---
title: 'MDN — ARIA: banner role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/banner_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3602f7e88b2c3d2843349c08e4661fc8e15cf70e8af6c37f2800f9770d9a0351
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 485
---

# MDN — ARIA: banner role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: generic role](Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) · [`<article>` HTML article contents element](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) · [`<aside>` HTML aside element](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md) · [`<body>` HTML document body element](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) · [`<header>` HTML header element](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md) · [`<main>` HTML main element](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/banner_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/banner_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/banner_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#banner', 'https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/banner.html']`

## Reference text

The `banner` role is for defining a global site header, which usually includes a logo, company name, search feature, and possibly the global navigation or a slogan. It is generally located at the top of the page.

By default, the HTML's [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md) element has an identical meaning to the `banner` landmark, unless it is a descendant of [aside](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md), [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md), [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md), [nav](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md), or [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md), at which point [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md) exposes a [`generic`](Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) role, and not the equivalent of the site-wide banner.

## Description

A `banner` landmark role overwrites the implicit ARIA role of the container element upon which it is applied. It should be reserved for globally repeating site-wide content that is generally located at the top of every page.

The banner typically includes things such as a logo or corporate identity, or possibly a site-specific search tool, and is generally what your marketing team would call the "header" or "top banner" of the site. If the [`header` element](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md) technique is not being used for that banner, a declaration of `role="banner"` should be used to define a banner landmark to assistive technologies.

Assistive technologies can identify the `header` element of a page as the `banner` if it is a descendant of the [`body` element](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md), and not nested within an `article`, `aside`, `main`, `nav` or `section` subsection.

Each page may have a `banner` landmark, but each page should generally be limited to a single element with the role of banner. In the case of a page containing nested `document` and/or `application` roles, each nested `document` or `application` role may also have one `banner` landmark. If a page includes more than one `banner` landmark, each should have a unique accessible name.

### Associated ARIA roles, states, and properties

None.

### Keyboard interactions

None.

### Required JavaScript features

None.

## Examples

Here's a fake banner with a skip to navigation link, a logo, a title and a subtitle. As this is the main header for the site, we've added the `banner` landmark role to the container element.

```html
<div role="banner">
  <a href="#main" id="skipToMain" class="skiptocontent">Skip To main content</a>
  <img src="images/w3c.png" alt="W3C Logo" />
  <h1>ARIA Landmarks</h1>
  <p>Identifying page subsections for easy navigation</p>
  <nav>…</nav>
</div>
```

We could also have written the above with the HTML `header` element:

```html
<header>
  <a href="#main" id="skipToMain" class="skiptocontent">Skip To main content</a>
  <img src="images/w3c.png" alt="W3C Logo" />
  <h1>ARIA Landmarks</h1>
  <p>Identifying page subsections for easy navigation</p>
  <nav>…</nav>
</header>
```

## Best practices

Using the [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md) element will automatically communicate that the element has a role of `banner`. If possible, prefer using the semantic `<header>` element instead of the `banner` role.

While it is best to use the `header` element and ensure it is not a descendant of any subsection of the page, sometimes you don't have access to the underlying HTML. If this is the case, you can add the role of `banner` to the element of the page which should be exposed as a `banner` with JavaScript. Identifying the page's banner in this way will help improve the site's accessibility.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/banner_role)

## See also

- [HTML `header` element](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md)
- [WC3 Landmarks Example](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/banner.html)
