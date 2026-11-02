---
title: MDN — `<header>` HTML header element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/header
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6f3efdd59350db4674bd2219344f53dcc10b0eb4961743b719ad2de01a0baf0c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 766
---

# MDN — `<header>` HTML header element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: aria-label attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: article role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md) · [ARIA: banner role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md) · [ARIA: complementary role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/header) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/header/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/header/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.header`

## Reference text

The **`<header>`** [HTML](Web-HTML--861c0fcac6.md) element represents introductory content, typically a group of introductory or navigational aids. It may contain some heading elements but also a logo, a search form, an author name, and other elements.

[MDN InteractiveExample — HTML Demo: &lt;header&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/header)

```html interactive-example
<header>
  <a class="logo" href="#">Cute Puppies Express!</a>
</header>

<article>
  <header>
    <h1>Beagles</h1>
    <time>08.12.2014</time>
  </header>
  <p>
    I love beagles <em>so</em> much! Like, really, a lot. They're adorable and
    their ears are so, so snugly soft!
  </p>
</article>
```

```css interactive-example
.logo {
  background: left / cover
    url("/shared-assets/images/examples/puppy-header.jpg");
  display: flex;
  height: 120px;
  align-items: center;
  justify-content: center;
  font:
    bold calc(1em + 2 * (100vw - 120px) / 100) "Dancing Script",
    fantasy;
  color: #ff0083;
  text-shadow: black 2px 2px 0.2rem;
}

header > h1 {
  margin-bottom: 0;
}

header > time {
  font: italic 0.7rem sans-serif;
}
```

## Usage notes

When not nested within [sectioning content](Web-HTML-Guides-Content_categories--d5aed06c6f.md), [main](Web-HTML-Reference-Elements-main--406ead69db.md), or an element with the same ARIA role as these elements' implicit ARIA role, then the `<header>` element has an identical meaning to the site-wide [`banner`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md) landmark role. It defines a global site header, which usually includes a logo, company name, search feature, and possibly the global navigation or a slogan. It is generally located at the top of the page.

Otherwise, when nested within said elements, it loses its landmark status and represents a group of introductory or navigational aids for the surrounding section. It usually contains the surrounding section's heading (an `h1` – `h6` element) and optional subheading, but this is **not** required.

### Historical Usage

The `<header>` element originally existed at the very beginning of HTML for headings. It is seen in [the very first website](https://info.cern.ch/). At some point, headings became [`<h1>` through `<h6>`](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), allowing `<header>` to be free to fill a different role.

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Accessibility

The `<header>` element defines a [`banner`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md) landmark when its context is the [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md) element.

When placed inside an [article](Web-HTML-Reference-Elements-article--4ec738c942.md), [main](Web-HTML-Reference-Elements-main--406ead69db.md), [section](Web-HTML-Reference-Elements-section--172d75b2e5.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md), or an element with the same ARIA role as these elements' implicit ARIA role, the `<header>` element has the [`generic`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) role instead, and is no longer considered a landmark. In this case, it cannot be labeled with [`aria-label`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) or [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md).

## Examples

### Page Header

```html
<header>
  <h1>Main Page Title</h1>
  <img src="mdn-logo-sm.png" alt="MDN logo" />
</header>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/header)

### Article Header

```html
<article>
  <header>
    <h2>The Planet Earth</h2>
    <p>
      Posted on Wednesday, <time datetime="2017-10-04">4 October 2017</time> by
      Jane Smith
    </p>
  </header>
  <p>
    We live on a planet that's blue and green, with so many things still unseen.
  </p>
  <p><a href="https://example.com/the-planet-earth/">Continue reading…</a></p>
</article>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/header)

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
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >palpable content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >, but with no <code>&#x3C;header></code> or
        [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md) descendant.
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
        >. Note that a <code>&#x3C;header></code> element must not be a
        descendant of an [address](Web-HTML-Reference-Elements-address--cc58e83935.md),
        [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md) or another
        <code>&lt;header&gt;</code> element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md">banner</a
        >, or
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md"
          >generic</a
        >
        if a descendant of an
        <code><a href="Web-HTML-Reference-Elements-article--4ec738c942.md">article</a></code
        >, <code><a href="Web-HTML-Reference-Elements-aside--187f1b8086.md">aside</a></code
        >, <code><a href="Web-HTML-Reference-Elements-main--406ead69db.md">main</a></code
        >, <code><a href="Web-HTML-Reference-Elements-nav--d0fb363bf0.md">nav</a></code> or
        <code><a href="Web-HTML-Reference-Elements-section--172d75b2e5.md">section</a></code>
        element, or an element with
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md"
            >article</a
          ></code
        >,
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md"
            >complementary</a
          ></code
        >,
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md"
            >main</a
          ></code
        >,
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-navigation_role--ed99706f45.md"
            >navigation</a
          ></code
        >
        or
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md"
            >region</a
          ></code
        > role
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md"><code>group</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a> or
        <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/header)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/header)

## See also

- Other section-related elements: [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [article](Web-HTML-Reference-Elements-article--4ec738c942.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md), [h1](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h2](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h3](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h4](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h5](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h6](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md), [section](Web-HTML-Reference-Elements-section--172d75b2e5.md), [address](Web-HTML-Reference-Elements-address--cc58e83935.md).
