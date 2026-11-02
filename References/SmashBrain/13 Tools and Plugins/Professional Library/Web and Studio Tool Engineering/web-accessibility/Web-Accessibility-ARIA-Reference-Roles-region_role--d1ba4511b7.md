---
title: 'MDN — ARIA: region role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/region_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18121e4f0149138eccf1d13dbe589865383c115a9c839afa31fb62a5d89a75e6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 758
---

# MDN — ARIA: region role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using ARIA: Roles, states, and properties](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: banner role](Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md) · [ARIA: complementary role](Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/region_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/region_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/region_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#region', 'https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/region.html']`

## Reference text

The **`region`** role is used to identify document areas the author deems significant. It is a generic landmark available to aid in navigation when none of the other landmark roles are appropriate.

```html
<div role="region" aria-label="Example">
  <!-- region content -->
</div>
```

## Description

The `region` role is an [ARIA landmark](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) role.
The `region` role should be reserved for sections of content sufficiently important that users will likely want to navigate to the section easily and to have it listed in a summary of the page. A region role is a more generic term, and should only be used if the section needing to be identified is not accurately described by one of the other landmark roles, such as [`banner`](Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md), [`main`](Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md), [`contentinfo`](Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md), [`complementary`](Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md), or [`navigation`](Web-Accessibility-ARIA-Reference-Roles-navigation_role--ed99706f45.md).

Every element with a `region` role should include a label that describes the purpose of the content in the region, preferably with an [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) referencing a visible header. If no visible appropriate header is present, [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) should be used.

The `region` landmark role's content should make sense if separated from the main content of the document.

Using the [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element will automatically communicate a section has a role of `region` if it is given an accessible name. Developers should always prefer using the correct semantic HTML element, in this case `<section>`, over using ARIA.

### Associated WAI-ARIA roles, states, and properties

- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
  - : Use this attribute to label the region. Often, the value of the `aria-labelledby` attribute will be the id of the element used to title the section. If no visible appropriate header is present, `aria-label` should be used.

## Examples

```html
<div role="region" aria-labelledby="region-heading">
  <h2 id="region-heading">
    This heading's `id` attribute helps this region have an accessible name
  </h2>
  <!-- region content -->
</div>
```

## Accessibility concerns

Use sparingly! [Landmark roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) are intended to be used sparingly, to identify larger overall sections of the document. Using too many landmark roles can create "noise" in screen readers, making it difficult to understand the overall layout of the page.

Only use the `region` role if no other relevant [content sectioning](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md) element or [landmark role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) applies. If multiple regions exist on a page, it may be worth reinvestigating the page's overall structure.

## Best practices

### Prefer HTML

Using the [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element will automatically communicate that the element has a role of `region`. If possible, prefer using the semantic `<section>` element instead of the `region` role.

### Labeling landmarks

If there is more than one `region` landmark role in a document, provide a unique label for each one. This label will allow an assistive technology user to be able to quickly understand the purpose of each landmark.

```html
<div role="region" aria-labelledby="use-discretion">
  <h3 id="use-discretion">Please use the `region` role with discretion</h3>
  <!-- content -->
</div>

…

<div role="region" aria-labelledby="please-reconsider">
  <h3 id="please-reconsider">Please reconsider your document structure</h3>
  <!-- content -->
</div>
```

In this example, the region's label is being generated by the [`aria-labelledby` attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md).

### Scrolling content areas with overflow text

A scrollable area may need `tabindex="0"` to let keyboard-only users focus and scroll it. This does not, by itself, make the area a landmark. Reserve `role="region"` for a sufficiently important section of the page that users should be able to find through landmark navigation, and give each such region a descriptive, unique accessible name (for example, with `aria-labelledby`). For ordinary scrollable content that does not warrant a landmark, see the [`group` role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md).

### SVG

`role="region"` can be declared on areas of [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) along with an `aria-label` to allow individual sections of the SVG to be described.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/region_role)

## See also

- The [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element
- [ARIA: `banner` role](Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md)
- [ARIA: `main` role](Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md)
- [ARIA: `contentinfo` role](Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md)
- [ARIA: `complementary` role](Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md)
- [ARIA: `navigation` role](Web-Accessibility-ARIA-Reference-Roles-navigation_role--ed99706f45.md)
- [Landmark roles: Using ARIA: Roles, States, and Properties](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md)
- [Accessible Landmarks | scottohara.me](https://www.scottohara.me/blog/2018/03/03/landmarks.html)
