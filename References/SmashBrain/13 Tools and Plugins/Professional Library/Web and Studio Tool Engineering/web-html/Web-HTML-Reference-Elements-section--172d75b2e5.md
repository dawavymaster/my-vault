---
title: MDN — `<section>` HTML generic section element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bf144ed18c48606de90325b8454e8c002f85f6b1002f7346805d741a8830aae4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 978
---

# MDN — `<section>` HTML generic section element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessible name](../glossary/Glossary-Accessible_name--71e33c7353.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: alert role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md) · [ARIA: alertdialog role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md) · [ARIA: application role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md) · [ARIA: banner role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/section/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/section/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.section`

## Reference text

The **`<section>`** [HTML](Web-HTML--861c0fcac6.md) element represents a generic standalone section of a document, which doesn't have a more specific semantic element to represent it. Sections should always have a heading, with very few exceptions.

[MDN InteractiveExample — HTML Demo: &lt;section&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section)

```html interactive-example
<h1>Choosing an Apple</h1>
<section>
  <h2>Introduction</h2>
  <p>
    This document provides a guide to help with the important task of choosing
    the correct Apple.
  </p>
</section>

<section>
  <h2>Criteria</h2>
  <p>
    There are many different criteria to be considered when choosing an Apple —
    size, color, firmness, sweetness, tartness...
  </p>
</section>
```

```css interactive-example
h1,
h2 {
  margin: 0;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

As mentioned above, `<section>` is a generic sectioning element, and should only be used if there isn't a more specific element to represent it. As an example, a navigation menu should be wrapped in a [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md) element, but a list of search results or a map display and its controls don't have specific elements, and could be put inside a `<section>`.

Also consider these cases:

- If the contents of the element represent a standalone, atomic unit of content that makes sense syndicated as a standalone piece (e.g., a blog post or blog comment, or a newspaper article), the [article](Web-HTML-Reference-Elements-article--4ec738c942.md) element would be a better choice.
- If the contents represent useful tangential information that works alongside the main content, but is not directly part of it (like related links, or an author bio), use an [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md).
- If the contents represent the main content area of a document, use [main](Web-HTML-Reference-Elements-main--406ead69db.md).
- If you are only using the element as a styling wrapper, use a [div](Web-HTML-Reference-Elements-div--54711d13fa.md) instead.

To reiterate, each `<section>` should be identified, typically by including a heading ([h1](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) - [h6](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element) as a child of the `<section>` element, wherever possible. See below for examples of where you might see a `<section>` without a heading.

## Examples

### Basic usage example

#### Before

```html
<div>
  <h2>Heading</h2>
  <p>Bunch of awesome content</p>
</div>
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section)

#### After

```html
<section>
  <h2>Heading</h2>
  <p>Bunch of awesome content</p>
</section>
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section)

### Using a section without a heading

Circumstances where you might see `<section>` used without a heading are typically found in web application/UI sections rather than in traditional document structures. In a document, it doesn't really make any sense to have a separate section of content without a heading to describe its contents. Such headings are useful for all readers, but particularly useful for users of assistive technologies like screen readers, and they are also good for SEO.

Consider however a secondary navigation mechanism. If the global navigation is already wrapped in a `<nav>` element, you could conceivably wrap a previous/next menu in a `<section>`:

```html
<section>
  <a href="#">Previous article</a>
  <a href="#">Next article</a>
</section>
```

Or what about some kind of button bar for controlling your app? This might not necessarily want a heading, but it is still a distinct section of the document:

```html
<section>
  <button class="reply">Reply</button>
  <button class="reply-all">Reply to all</button>
  <button class="fwd">Forward</button>
  <button class="del">Delete</button>
</section>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section)

Depending on the content, including a heading could also be good for SEO, so it is an option to consider.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >,
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Sectioning content</a
        >, <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">palpable content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >flow content</a
        >. Note that a <code>&#x3C;section></code> element must not be a
        descendant of an [address](Web-HTML-Reference-Elements-address--cc58e83935.md) element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md"
            >region</a
          ></code
        >
        if the element has an
        <a
          href="../glossary/Glossary-Accessible_name--71e33c7353.md"
          >accessible name</a
        >, otherwise
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md"
            >generic</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md"><code>alert</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md"><code>alertdialog</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md"><code>application</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md"><code>banner</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md"><code>complementary</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md"><code>contentinfo</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md"><code>dialog</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md"><code>document</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-feed_role--9c6266a184.md"><code>feed</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-log_role--fa8dda98ce.md"><code>log</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md"><code>main</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md"><code>marquee</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-navigation_role--ed99706f45.md"><code>navigation</code></a>,
        <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-note_role--cef3ea0f31.md"><code>note</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md"><code>search</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md"><code>status</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md"><code>tabpanel</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section)

## See also

- Other section-related elements: [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [article](Web-HTML-Reference-Elements-article--4ec738c942.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md), [h1](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h2](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h3](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h4](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h5](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h6](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [hgroup](Web-HTML-Reference-Elements-hgroup--b7fcd9310d.md), [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md), [address](Web-HTML-Reference-Elements-address--cc58e83935.md)
- [Using HTML sections and outlines](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)
- [ARIA: Region role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md)
- [Why You Should Choose HTML5 article Over section](https://www.smashingmagazine.com/2020/01/html5-article-section/), by Bruce Lawson
