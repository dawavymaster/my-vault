---
title: MDN — `<search>` HTML generic search element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/search
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e437d137e7f174d183fff9648feff70d523058123ad9b0d58a938f6235e079a6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 620
---

# MDN — `<search>` HTML generic search element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: form role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md) · [ARIA: group role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) · [ARIA: region role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md) · [ARIA: search role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/search) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/search/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/search/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.search`

## Reference text

The **`<search>`** [HTML](Web-HTML--861c0fcac6.md) element is a container representing the parts of the document or application with form controls or other content related to performing a search or filtering operation. The `<search>` element semantically identifies the purpose of the element's contents as having search or filtering capabilities. The search or filtering functionality can be for the website or application, the current web page or document, or the entire Internet or subsection thereof.

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

The `<search>` element is not for presenting search results. Rather, search or filtered results should be presented as part of the main content of that web page. That said, suggestions and links that are part of "quick search" functionality within the search or filtering functionality are appropriately nested within the contents of the `<search>` element as they are search features.

## Accessibility

The `<search>` element defines a [`search`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md) landmark. This removes the need for adding `role=search` to a [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element.

## Examples

### Header search form

This example demonstrates the use of `<search>` as the container for a search within a website header to perform a site-wide search. The `<search>` is a semantic container for the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) that submits the user-entered search query to a server.

#### HTML

```html
<header>
  <h1>Movie website</h1>
  <search>
    <form action="./search/">
      <label for="movie">Find a Movie</label>
      <input type="search" id="movie" name="q" />
      <button type="submit">Search</button>
    </form>
  </search>
</header>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/search)

### Web app search

This example demonstrates potential DOM content when dynamically including JavaScript search functionality in a web application. When search functionality is implemented entirely with JavaScript, if no form is submitted, neither a [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element nor a submit [button](Web-HTML-Reference-Elements-button--7f37a65258.md) is required. For semantics, the `<search>` element is included to contain the search and filtering capabilities.

#### HTML

```html
<search>
  <label>
    Find and filter your query
    <input type="search" id="query" />
  </label>
  <label>
    <input type="checkbox" id="exact-only" />
    Exact matches only
  </label>

  <section>
    <h3>Results:</h3>
    <ul id="results">
      <!-- search result content -->
    </ul>
    <output id="no-results">
      <!-- no results content -->
    </output>
  </section>
</search>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/search)

> [!NOTE]
> Remember that some users don't have JavaScript, and none of your users have JavaScript running until the JavaScript is successfully downloaded, parsed, and executed. Ensure your users can access the content of your site with JavaScript disabled.

### Multiple searches

This example demonstrates a page with two search features. The first is a global site search located on the header. The second is a search and filter based on the page context, in our example a car search.

#### HTML

```html
<body>
  <header>
    <h1>Car rental agency</h1>
    <search title="Website">...</search>
  </header>
  <main>
    <h2>Cars available for rent</h2>
    <search title="Cars">
      <h3>Filter results</h3>
      ...
    </search>
    <article>
      <!-- search result content -->
    </article>
  </main>
</body>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/search)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>, <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">palpable content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md">search</a></code>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md"><code>form</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md"><code>group</code></a>, <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md"><code>region</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md"><code>search</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/search)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/search)

## See also

- Other search-related elements: [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [form](Web-HTML-Reference-Elements-form--e617bd7006.md)
- [ARIA: Search role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md)
