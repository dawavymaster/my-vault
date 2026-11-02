---
title: MDN — `<div>` HTML content division element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/div
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3d60849e5a2cd755c973f1b5120acac6ce374c594aa22ab6b46b718d04488d5a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 518
---

# MDN — `<div>` HTML content division element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [Flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) · [ARIA: generic role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) · [CSS flexible box layout](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/div) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/div/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/div/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.div`

## Reference text

The **`<div>`** [HTML](Web-HTML--861c0fcac6.md) element is the generic container for flow content. It has no effect on the content or layout until styled in some way using [CSS](../glossary/Glossary-CSS--1deefa136a.md) (e.g., styling is directly applied to it, or some kind of layout model like [Flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) is applied to its parent element).

[MDN InteractiveExample — HTML Demo: &lt;div&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/div)

```html interactive-example
<div class="warning">
  <img
    src="/shared-assets/images/examples/leopard.jpg"
    alt="An intimidating leopard." />
  <p>Beware of the leopard</p>
</div>
```

```css interactive-example
.warning {
  border: 10px ridge red;
  background-color: yellow;
  padding: 0.5rem;
  display: flex;
  flex-direction: column;
}

.warning img {
  width: 100%;
}

.warning p {
  font: small-caps bold 1.2rem sans-serif;
  text-align: center;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

> [!NOTE]
> The `align` attribute is obsolete; do not use it anymore. Instead, you should use CSS properties or techniques such as [CSS Grid](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) or [CSS Flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) to align and position `<div>` elements on the page.

## Usage notes

As a "pure" container, the `<div>` element does not inherently represent anything. Instead, it's used to group content so it can be easily styled using the [`class`](Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) or [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attributes, marking a section of a document as being written in a different language (using the [`lang`](Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute), and so on.

The `<div>` element should be used only when no other semantic element (such as [article](Web-HTML-Reference-Elements-article--4ec738c942.md) or [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md)) is appropriate.

## Accessibility

The `<div>` element has [an implicit role of `generic`](https://w3c.github.io/aria/#generic), and not none. This may affect certain ARIA combination declarations that expect a direct descendant element with a certain role to function properly.

## Examples

### A basic example

```html
<div>
  <p>
    Any kind of content here. Such as &lt;p&gt;, &lt;table&gt;. You name it!
  </p>
</div>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/div)

### A styled example

This example creates a shadowed box by applying a style to the `<div>` using CSS. Note the use of the [`class`](Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) attribute on the `<div>` to apply the style named `"shadowbox"` to the element.

#### HTML

```html
<div class="shadowbox">
  <p>Here's a very interesting note displayed in a lovely shadowed box.</p>
</div>
```

#### CSS

```css
.shadowbox {
  width: 15em;
  border: 1px solid #333333;
  box-shadow: 8px 8px 5px #444444;
  padding: 8px 12px;
  background-image: linear-gradient(180deg, white, #dddddd 40%, #cccccc);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/div)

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
        >, <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">palpable content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >.<br />Or (in [WHATWG](https://developer.mozilla.org/en-US/docs/Glossary/WHATWG) HTML): If the parent is a
        [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md) element: one or more
        [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md) elements followed by one or more
        [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) elements, optionally intermixed with
        [script](Web-HTML-Reference-Elements-script--95b9671d49.md) and
        [template](Web-HTML-Reference-Elements-template--d459404402.md) elements.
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
        >.<br />Or (in [WHATWG](https://developer.mozilla.org/en-US/docs/Glossary/WHATWG) HTML):
        [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md) element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md"
            >generic</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>Any</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLDivElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDivElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/div)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/div)

## See also

- Semantic sectioning elements: [section](Web-HTML-Reference-Elements-section--172d75b2e5.md), [article](Web-HTML-Reference-Elements-article--4ec738c942.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md)
- [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element for styling of phrasing content
