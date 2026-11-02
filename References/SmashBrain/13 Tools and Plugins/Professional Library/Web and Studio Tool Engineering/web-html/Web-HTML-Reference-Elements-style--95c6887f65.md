---
title: MDN — `<style>` HTML style information element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e0a08c2212743becc3a0c513ca69472be2f106d33c01389ab0a5deb44232e44c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 731
---

# MDN — `<style>` HTML style information element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLStyleElement](../web-api/Web-API-HTMLStyleElement--5cb618ea4a.md) · [HTMLTemplateElement: content property](../web-api/Web-API-HTMLTemplateElement-content--d461203e1c.md) · [Specificity](../web-css/Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [CSS media queries](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md) · [Using media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`@import` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.style`

## Reference text

The **`<style>`** [HTML](Web-HTML--861c0fcac6.md) element contains style information for a document, or part of a document. It contains CSS, which is applied to the contents of the document containing the `<style>` element.

[MDN InteractiveExample — HTML Demo: &lt;style&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/style)

```html interactive-example
<style>
  p {
    color: #26b72b;
  }
  code {
    font-weight: bold;
  }
</style>

<p>
  This text will be green. Inline styles take precedence over CSS included
  externally.
</p>

<p style="color: blue">
  The <code>style</code> attribute can override it, though.
</p>
```

```css interactive-example
p {
  color: red;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `blocking`
  - : This attribute explicitly indicates that certain operations should be blocked on the fetching of critical subresources and the application of the stylesheet to the document. [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md)-ed stylesheets are generally considered as critical subresources, whereas [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) and fonts are not. The operations that are to be blocked must be a space-separated list of blocking tokens listed below. Currently there is only one token:
    - `render`: The rendering of content on the screen is blocked.

    > [!NOTE]
    > Only `style` elements in the document's `<head>` can possibly block rendering. By default, a `style` element in the `<head>` blocks rendering when the browser discovers it during parsing. If such a `style` element is added dynamically via script, you must additionally set `blocking = "render"` for it to block rendering.

- `media`
  - : This attribute defines which media the style should be applied to. Its value is a [media query](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md), which defaults to `all` if the attribute is missing.
- `nonce`
  - : A cryptographic [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) (number used once) used to allow inline styles in a [style-src Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-style-src--c54e0c85ae.md). The server must generate a unique nonce value each time it transmits a policy. It is critical to provide a nonce that cannot be guessed as bypassing a resource's policy is otherwise trivial.
- `title`
  - : This attribute specifies [alternative style sheet](Web-HTML-Reference-Attributes-rel-alternate_stylesheet--489939d126.md) sets.

### Deprecated attributes

- `type` *[deprecated]*
  - : This attribute should not be provided: if it is, the only permitted values are the empty string or a case-insensitive match for `text/css`.

## Usage notes

The `<style>` element is typically included inside the [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) of the document. It can also be used in the [template contents](../web-api/Web-API-HTMLTemplateElement-content--d461203e1c.md) of a [template](Web-HTML-Reference-Elements-template--d459404402.md) element, which can include any elements.

If you include multiple `<style>` and `<link>` elements in your document, they will be applied to the DOM in the order they are included in the document — make sure you include them in the correct order, to avoid unexpected cascade issues.

In the same manner as `<link>` elements, `<style>` elements can include `media` attributes that contain [media queries](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md), allowing you to selectively apply internal stylesheets to your document depending on media features such as viewport width.

## Examples

### A basic stylesheet

In the following example, we apply a short stylesheet to a document:

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="UTF-8" />
    <title>Test page</title>
    <style>
      p {
        color: red;
      }
    </style>
  </head>
  <body>
    <p>This is my paragraph.</p>
  </body>
</html>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/style)

### Using `<style>` inside `<template>`

A `<style>` element can also be placed inside a [template](Web-HTML-Reference-Elements-template--d459404402.md) element. The styles remain inactive until the template content is instantiated and inserted into the document.

```html
<template id="card-template">
  <style>
    .card {
      border: 1px solid #cccccc;
      padding: 1rem;
      border-radius: 0.5rem;
    }
  </style>

  <div class="card">Template content</div>
</template>
```

### Multiple style elements

In this example we've included two `<style>` elements — notice how the conflicting declarations in the later `<style>` element override those in the earlier one, if they have equal [specificity](../web-css/Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md).

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="UTF-8" />
    <title>Test page</title>
    <style>
      p {
        color: white;
        background-color: blue;
        padding: 5px;
        border: 1px solid black;
      }
    </style>
    <style>
      p {
        color: blue;
        background-color: yellow;
      }
    </style>
  </head>
  <body>
    <p>This is my paragraph.</p>
  </body>
</html>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/style)

### Including a media query

In this example we build on the previous one, including a `media` attribute on the second `<style>` element so it is only applied when the viewport is less than 500px in width.

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="UTF-8" />
    <title>Test page</title>
    <style>
      p {
        color: white;
        background-color: blue;
        padding: 5px;
        border: 1px solid black;
      }
    </style>
    <style media="(width < 500px)">
      p {
        color: blue;
        background-color: yellow;
      }
    </style>
  </head>
  <body>
    <p>This is my paragraph.</p>
  </body>
</html>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/style)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Metadata content</a
        >.
      </td>
    </tr>
    <tr>
      <th>Permitted content</th>
      <td>
        Text content matching the <code>type</code> attribute, that is
        <code>text/css</code>.
      </td>
    </tr>
    <tr>
      <th>Tag omission</th>
      <td>Neither tag is omissible.</td>
    </tr>
    <tr>
      <th>Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >metadata content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th>DOM interface</th>
      <td>[HTMLStyleElement](../web-api/Web-API-HTMLStyleElement--5cb618ea4a.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/style)

## See also

- The [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) element, which allows us to apply external stylesheets to a document.
- [Alternative Style Sheets](Web-HTML-Reference-Attributes-rel-alternate_stylesheet--489939d126.md)
