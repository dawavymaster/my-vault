---
title: 'MDN — ARIA: contentinfo role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/contentinfo_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3efba7103dbc4e9d968762ca11e58f94138b6f49b625d9cdb20da018d7d91d14
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 487
---

# MDN — ARIA: contentinfo role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [HTML elements reference](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md) · [`<h1>–<h6>` HTML section heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<body>` HTML document body element](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) · [`<footer>` HTML footer element](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/contentinfo_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/contentinfo_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/contentinfo_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#contentinfo', 'https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/contentinfo.html']`

## Reference text

The `contentinfo` role defines a footer, containing identifying information such as copyright information, navigation links, and privacy statements, found on every document within a site. This section is commonly called a footer.

```html
<div role="contentinfo">
  <h2>Footer</h2>
  <!-- footer content -->
</div>
```

This is a website footer. Using the [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) element instead is recommended:

```html
<footer>
  <h2>Footer</h2>
  <!-- footer content -->
</footer>
```

## Description

The `contentinfo` role is [a landmark](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) used to identify a page footer. Landmarks can be used by assistive technology to quickly identify and navigate to large sections of the document. Pages should only include one top-level `contentinfo` landmark role per page.

Each page should only include one `contentinfo` landmark, created by either using the [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) element or by declaring `role="contentinfo"`. `contentinfo` landmarks present in content embedded via [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) do not count towards this limit.

> [!NOTE]
> Using the [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) element will automatically communicate a section has a role of `contentinfo`. Developers should always prefer using the correct semantic HTML element over using ARIA, making sure to [test for known issues](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) in VoiceOver.

## Examples

```html
<body>
  <!-- other page content -->

  <div role="contentinfo">
    <h2>MDN Web Docs</h2>
    <ul>
      <li><a href="#">Web Technologies</a></li>
      <li><a href="#">Learn Web Development</a></li>
      <li><a href="#">About MDN</a></li>
      <li><a href="#">Feedback</a></li>
    </ul>
    <p>
      © 2005-2012 Mozilla and individual contributors. Content is available
      under <a href="#">these licenses</a>.
    </p>
  </div>
</body>
```

## Accessibility concerns

### Use sparingly

[Landmark roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) are intended to identify larger overall sections of the document. Using too many landmark roles can create "noise" in screen readers, making it difficult to understand the overall layout of the page.

### One `contentinfo` landmark per page

#### The `<body>` element

There should be only one `contentinfo` landmark per document, used as the immediate descendant of the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element.

#### Mega-footers

Do not nest additional [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) elements or `contentinfo` landmarks inside the document's footer. Use other [content sectioning elements](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md) instead.

### Labeling landmarks

#### Multiple landmarks

If there is more than one `contentinfo` landmark role or [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) element in a document, provide a label with the [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) attribute for each landmark. This label will allow assistive technology users to quickly understand the purpose of each landmark.

```html
<body>
  …

  <article>
    <h2>Everyday Pad Thai</h2>
    <!-- article content -->
    <footer aria-label="Everyday Pad Thai metadata">
      <p>
        Posted on <time datetime="2021-09-23 12:17">September 23</time> by
        <a href="#">Lisa</a>.
      </p>
    </footer>
  </article>

  …

  <footer aria-label="Footer">
    <!-- footer content -->
  </footer>
</body>
```

#### Redundant descriptions

Screen readers will announce the type of role the landmark is. Because of this, you do not need to describe what the landmark is in its label. For example, a declaration of `role="contentinfo"` with an `aria-label="Footer"` may be announced redundantly as, "contentinfo footer".

## Best practices

### Prefer HTML

When it is an immediate descendant of the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) using the [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) element will automatically communicate a section has a role of `contentinfo` (save for [a known issue](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) in VoiceOver). If at all possible, prefer using `<footer>` instead. Note that a `footer` element nested within an `article`, `aside`, `main`, `nav`, or `section` is not considered `contentinfo`.

### Added benefits

Certain technologies such as browser extensions can generate lists of all landmark roles present on a page, allowing non-screen reader users to also quickly identify and navigate to large sections of the document.

- [Landmarks browser extension](https://matatk.agrip.org.uk/landmarks/)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/contentinfo_role)

## See also

- The [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) element
- [Using HTML sections and outlines](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)
- [Accessible Landmarks | scottohara.me](https://www.scottohara.me/blog/2018/03/03/landmarks.html)
- [The Footer Element Update | HTML5 Doctor](https://html5doctor.com/the-footer-element-update/)
