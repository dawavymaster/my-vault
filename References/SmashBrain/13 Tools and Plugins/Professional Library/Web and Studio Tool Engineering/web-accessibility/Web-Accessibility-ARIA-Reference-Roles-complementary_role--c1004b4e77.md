---
title: 'MDN — ARIA: complementary role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/complementary_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7748fe1b6d1e313281ac4c20d64cda4fc0f50ac34fa73ba8d6945bc9a5fc227d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 484
---

# MDN — ARIA: complementary role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using ARIA: Roles, states, and properties](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [Content categories](../web-html/Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<h1>–<h6>` HTML section heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/complementary_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/complementary_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/complementary_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#complementary', 'https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/complementary.html']`

## Reference text

The `complementary` [landmark role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) is used to designate a supporting section that relates to the main content, yet can stand alone when separated. These sections are frequently presented as sidebars or call-out boxes. If possible, use the [HTML \<aside> element](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md) instead.

```html
<div role="complementary">
  <h2>Our partners</h2>
  <!-- complementary section content -->
</div>
```

This is a sidebar containing links to project sponsors.

## Description

The `complementary` role is [a landmark](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md) role. Landmarks can be used by assistive technology to quickly identify and navigate to large sections of the document. Content listed within a container with the `complementary` landmark role should make sense if separated from the main content of the document.

> [!NOTE]
> The [aside](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md) element has an implicit role of `complementary`, unless it has no [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name) and is nested in [sectioning content](../web-html/Web-HTML-Guides-Content_categories--d5aed06c6f.md). Developers should always prefer using the correct semantic HTML element over using ARIA.

## Examples

```html
<div role="complementary">
  <h2>Trending articles</h2>
  <ul>
    <li><a href="#">18 tweets that will make you feel all the feels</a></li>
    <li>
      <a href="#">Stop searching! I've found the perfect lunch containers.</a>
    </li>
    <li>
      <a href="#">The time has come to decide how to call these foods</a>
    </li>
    <li><a href="#">17 really good posts we saw on Tumblr this week</a></li>
    <li><a href="#">10 parent hacks we know work because we tried them</a></li>
  </ul>
</div>
```

## Accessibility concerns

[Landmark roles](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md) are intended to be used sparingly, to identify larger overall sections of the document. Using too many landmark roles can create "noise" in screen readers, making it difficult to understand the overall layout of the page.

## Best practices

### Prefer HTML

The [aside](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md) element has an implicit role of `complementary`, unless it has no [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name) and is nested in [sectioning content](../web-html/Web-HTML-Guides-Content_categories--d5aed06c6f.md). If possible, prefer using the semantic `<aside>` element instead of the `complementary` role.

### Labeling landmarks

#### Multiple landmarks

If there is more than one `complementary` landmark role or [aside](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md) element in a document, provide a label for each landmark using the [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) attribute, or, if the aside has an appropriately descriptive title, point to it with the [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute. This label will allow an assistive technology user to be able to quickly understand the purpose of each landmark.

```html
<aside aria-label="Note about usage">
  <!-- content -->
</aside>

…

<aside id="sidebar" aria-label="Sponsors">
  <!-- content -->
</aside>
```

#### Redundant descriptions

Screen readers will announce the type of role the landmark is. Because of this, you do not need to describe what the landmark is in its label. For example, a declaration of `role="complementary"` with an `aria-label="Sidebar"` may be announced redundantly as, "complementary sidebar".

### Added benefits

Certain technologies such as browser extensions can generate lists of all landmark roles present on a page, allowing non-screen reader users to also quickly identify and navigate to large sections of the document.

- [Landmarks browser extension](https://matatk.agrip.org.uk/landmarks/)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/complementary_role)

## See also

- [\<aside>: The Aside element](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md)
- [Using HTML sections and outlines](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)
- [Landmark roles: Using ARIA: Roles, States, and Properties](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md)
- [Accessible Landmarks | scottohara.me](https://www.scottohara.me/blog/2018/03/03/landmarks.html)
- [Aside Revisited | HTML5 Doctor](https://html5doctor.com/aside-revisited/)
