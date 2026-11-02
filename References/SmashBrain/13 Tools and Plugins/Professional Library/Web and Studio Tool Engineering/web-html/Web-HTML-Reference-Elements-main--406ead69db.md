---
title: MDN — `<main>` HTML main element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/main
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c0c36949dcc9b4531efde076e743ce6f18e482c94a3dc3c7a379bc0488a6209b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 572
---

# MDN — `<main>` HTML main element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [Using ARIA: Roles, states, and properties](../web-accessibility/Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md) · [ARIA: main role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [HTML elements reference](Web-HTML-Reference-Elements--6f3a470c29.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/main) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/main/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/main/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.main`

## Reference text

The **`<main>`** [HTML](Web-HTML--861c0fcac6.md) element represents the dominant content of the [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md) of a document. The main content area consists of content that is directly related to or expands upon the central topic of a document, or the central functionality of an application.

[MDN InteractiveExample — HTML Demo: &lt;main&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/main)

```html interactive-example
<header>Gecko facts</header>

<main>
  <p>
    Geckos are a group of usually small, usually nocturnal lizards. They are
    found on every continent except Antarctica.
  </p>

  <p>
    Many species of gecko have adhesive toe pads which enable them to climb
    walls and even windows.
  </p>
</main>
```

```css interactive-example
header {
  font:
    bold 7vw "Arial",
    sans-serif;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

A document mustn't have more than one `<main>` element that doesn't have the [`hidden`](Web-HTML-Reference-Global_attributes-hidden--c03c0dd4bf.md) attribute specified.

The content of a `<main>` element should be unique to the document. Content that is repeated across a set of documents or document sections such as sidebars, navigation links, copyright information, site logos, and search forms shouldn't be included unless the search form is the main function of the page.

`<main>` doesn't contribute to the document's outline; that is, unlike elements such as [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), headings such as [h2](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), and such, `<main>` doesn't affect the [DOM's](https://developer.mozilla.org/en-US/docs/Glossary/DOM) concept of the structure of the page. It's strictly informative.

## Accessibility

### Landmark

The `<main>` element behaves like a [`main` landmark](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md) role. [Landmarks](../web-accessibility/Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md) can be used by assistive technology to quickly identify and navigate to large sections of the document. Prefer using the `<main>` element over declaring `role="main"`, unless there are [legacy browser support concerns](#browser_compatibility).

### Skip navigation

Skip navigation, also known as "skipnav", is a technique that allows an assistive technology user to quickly bypass large sections of repeated content (main navigation, info banners, etc.). This lets the user access the main content of the page faster.

Adding an [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute to the `<main>` element lets it be a target of a skip navigation link.

```html
<body>
  <a href="#main-content">Skip to main content</a>

  <!-- navigation and header content -->

  <main id="main-content">
    <!-- main page content -->
  </main>
</body>
```

- [WebAIM: "Skip Navigation" Links](https://webaim.org/techniques/skipnav/)

### Reader mode

Browser reader mode functionality looks for the presence of the `<main>` element, as well as [heading](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) and [content sectioning elements](Web-HTML-Reference-Elements--6f3a470c29.md) when converting content into a specialized reader view.

- [Building websites for Safari Reader Mode and other reading apps.](https://medium.com/@mandy.michael/building-websites-for-safari-reader-mode-and-other-reading-apps-1562913c86c9)

## Examples

```html
<!-- other content -->

<main>
  <h1>Apples</h1>
  <p>The apple is the pomaceous fruit of the apple tree.</p>

  <article>
    <h2>Red Delicious</h2>
    <p>
      These bright red apples are the most common found in many supermarkets.
    </p>
    <p>…</p>
    <p>…</p>
  </article>

  <article>
    <h2>Granny Smith</h2>
    <p>These juicy, green apples make a great filling for apple pies.</p>
    <p>…</p>
    <p>…</p>
  </article>
</main>

<!-- other content -->
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/main)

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
        >, palpable content.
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
      <td>None; both the starting and ending tags are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Where
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >flow content</a
        >
        is expected, but only if it is a
        <a
          href="https://html.spec.whatwg.org/multipage/grouping-content.html#hierarchically-correct-main-element"
          >hierarchically correct <code>main</code> element</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md"
            >main</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/main)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/main)

## See also

- Basic structural elements: [html](Web-HTML-Reference-Elements-html--8e0215d858.md), [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md), [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md)
- Section-related elements: [article](Web-HTML-Reference-Elements-article--4ec738c942.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md), [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md), [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md), or [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md)
- [ARIA: Main role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md)
