---
title: MDN — `<article>` HTML article contents element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/article
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b6e55b0401c51edf764b7b31c8a35df4f1bb85f4adb2e4bb839e1a999b61ec9f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 571
---

# MDN — `<article>` HTML article contents element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: application role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md) · [ARIA: article role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md) · [ARIA: document role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md) · [ARIA: feed role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-feed_role--9c6266a184.md) · [ARIA: main role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/article) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/article/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/article/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.article`

## Reference text

The **`<article>`** [HTML](Web-HTML--861c0fcac6.md) element represents a self-contained composition in a document, page, application, or site, which is intended to be independently distributable or reusable (e.g., in syndication). Examples include: a forum post, a magazine or newspaper article, or a blog entry, a product card, a user-submitted comment, an interactive widget or gadget, or any other independent item of content.

[MDN InteractiveExample — HTML Demo: &lt;article&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/article)

```html interactive-example
<article class="forecast">
  <h1>Weather forecast for Seattle</h1>
  <article class="day-forecast">
    <h2>03 March 2018</h2>
    <p>Rain.</p>
  </article>
  <article class="day-forecast">
    <h2>04 March 2018</h2>
    <p>Periods of rain.</p>
  </article>
  <article class="day-forecast">
    <h2>05 March 2018</h2>
    <p>Heavy rain.</p>
  </article>
</article>
```

```css interactive-example
.forecast {
  margin: 0;
  padding: 0.3rem;
  background-color: #eeeeee;
}

.forecast > h1,
.day-forecast {
  margin: 0.5rem;
  padding: 0.3rem;
  font-size: 1.2rem;
}

.day-forecast {
  background: right/contain content-box border-box no-repeat
    url("/shared-assets/images/examples/rain.svg") white;
}

.day-forecast > h2,
.day-forecast > p {
  margin: 0.2rem;
  font-size: 1rem;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

A given document can have multiple articles in it; for example, on a blog that shows the text of each article one after another as the reader scrolls, each post would be contained in an `<article>` element, possibly with one or more `<section>`s within.

- Each `<article>` should be identified, typically by including a heading ([`<h1>` - `<h6>`](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element) as a child of the `<article>` element.
- When an `<article>` element is nested, the inner element represents an article related to the outer element. For example, the comments of a blog post can be `<article>` elements nested in the `<article>` representing the blog post.
- Author information of an `<article>` element can be provided through the [address](Web-HTML-Reference-Elements-address--cc58e83935.md) element, but it doesn't apply to nested `<article>` elements.
- The publication date and time of an `<article>` element can be described using the [`datetime`](Web-HTML-Reference-Elements-time--7f69c771f9.md) attribute of a [time](Web-HTML-Reference-Elements-time--7f69c771f9.md) element.

## Examples

```html
<article class="film_review">
  <h2>Jurassic Park</h2>
  <section class="main_review">
    <h3>Review</h3>
    <p>Dinos were great!</p>
  </section>
  <section class="user_reviews">
    <h3>User reviews</h3>
    <article class="user_review">
      <h4>Too scary!</h4>
      <p>Way too scary for me.</p>
      <footer>
        <p>
          Posted on
          <time datetime="2015-05-16 19:00">May 16</time>
          by Lisa.
        </p>
      </footer>
    </article>
    <article class="user_review">
      <h4>Love the dinos!</h4>
      <p>I agree, dinos are my favorite.</p>
      <footer>
        <p>
          Posted on
          <time datetime="2015-05-17 19:00">May 17</time>
          by Tom.
        </p>
      </footer>
    </article>
  </section>
  <footer>
    <p>
      Posted on
      <time datetime="2015-05-15 19:00">May 15</time>
      by Staff.
    </p>
  </footer>
</article>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/article)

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
          >sectioning content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >palpable content</a
        >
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
        >. Note that an <code>&#x3C;article></code> element must not be a
        descendant of an [address](Web-HTML-Reference-Elements-address--cc58e83935.md) element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md"
            >article</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md"><code>application</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md"><code>document</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-feed_role--9c6266a184.md"><code>feed</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md"><code>main</code></a>,
        <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md"><code>region</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/article)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/article)

## See also

- Other section-related elements: [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [section](Web-HTML-Reference-Elements-section--172d75b2e5.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md), [h1](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h2](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h3](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h4](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h5](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h6](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [hgroup](Web-HTML-Reference-Elements-hgroup--b7fcd9310d.md), [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md), [address](Web-HTML-Reference-Elements-address--cc58e83935.md)
- [Using HTML sections and outlines](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)
