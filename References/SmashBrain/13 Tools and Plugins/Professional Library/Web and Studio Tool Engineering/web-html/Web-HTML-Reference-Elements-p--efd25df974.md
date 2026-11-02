---
title: MDN — `<p>` HTML paragraph element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/p
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4f9a4afcd42a559800f70b2bc26996a777f58b218350ebf758ae5a51dd9da0bd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 460
---

# MDN — `<p>` HTML paragraph element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Block-level content](../glossary/Glossary-Block-level_content--87c8df3077.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [ARIA: document structural roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md) · [`margin` CSS property](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/p) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/p/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/p/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.p`

## Reference text

The **`<p>`** [HTML](Web-HTML--861c0fcac6.md) element represents a paragraph. Paragraphs are usually represented in visual media as blocks of text separated from adjacent blocks by blank lines and/or first-line indentation, but HTML paragraphs can be any structural grouping of related content, such as images or form fields.

Paragraphs are [block-level elements](../glossary/Glossary-Block-level_content--87c8df3077.md), and notably will automatically close if another block-level element is parsed before the closing `</p>` tag. See "Tag omission" below.

[MDN InteractiveExample — HTML Demo: &lt;p&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/p)

```html interactive-example
<p>
  Geckos are a group of usually small, usually nocturnal lizards. They are found
  on every continent except Antarctica.
</p>

<p>
  Some species live in houses where they hunt insects attracted by artificial
  light.
</p>
```

```css interactive-example
p {
  margin: 10px 0;
  padding: 5px;
  border: 1px solid #999999;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

> [!NOTE]
> The `align` attribute on `<p>` tags is obsolete and shouldn't be used.

## Accessibility

Breaking up content into paragraphs helps make a page more accessible. Screen-readers and other assistive technology provide shortcuts to let their users skip to the next or previous paragraph, letting them skim content like how white space lets visual users skip around.

Using empty `<p>` elements to add space between paragraphs is problematic for people who navigate with screen-reading technology. Screen readers may announce the paragraph's presence, but not any content contained within it — because there is none. This can confuse and frustrate the person using the screen reader.

If extra space is desired, use [CSS](../glossary/Glossary-CSS--1deefa136a.md) properties like [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) to create the effect:

```css
p {
  margin-bottom: 2em; /* increase white space after a paragraph */
}
```

## Examples

### HTML

```html
<p>
  This is the first paragraph of text. This is the first paragraph of text. This
  is the first paragraph of text. This is the first paragraph of text.
</p>
<p>
  This is the second paragraph. This is the second paragraph. This is the second
  paragraph. This is the second paragraph.
</p>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/p)

## Styling paragraphs

By default, browsers separate paragraphs with a single blank line. Alternate separation methods, such as first-line indentation, can be achieved with [CSS](../glossary/Glossary-CSS--1deefa136a.md):

### HTML

```html
<p>
  Separating paragraphs with blank lines is easiest for readers to scan, but
  they can also be separated by indenting their first lines. This is often used
  to take up less space, such as to save paper in print.
</p>

<p>
  Writing that is intended to be edited, such as school papers and rough drafts,
  uses both blank lines and indentation for separation. In finished works,
  combining both is considered redundant and amateurish.
</p>

<p>
  In very old writing, paragraphs were separated with a special character: ¶,
  the <i>pilcrow</i>. Nowadays, this is considered claustrophobic and hard to
  read.
</p>

<p>
  How hard to read? See for yourself:
  <button data-toggle-text="Oh no! Switch back!">
    Use pilcrow for paragraphs
  </button>
</p>
```

### CSS

```css
p {
  margin: 0;
  text-indent: 3ch;
}

p.pilcrow {
  text-indent: 0;
  display: inline;
}
p.pilcrow + p.pilcrow::before {
  content: " ¶ ";
}
```

### JavaScript

```js
document.querySelector("button").addEventListener("click", (event) => {
  document.querySelectorAll("p").forEach((paragraph) => {
    paragraph.classList.toggle("pilcrow");
  });

  [event.target.innerText, event.target.dataset.toggleText] = [
    event.target.dataset.toggleText,
    event.target.innerText,
  ];
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/p)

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
          >Phrasing content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The start tag is required. The end tag may be omitted if the
        <code>&lt;p&gt;</code> element is immediately followed by an
        [address](Web-HTML-Reference-Elements-address--cc58e83935.md),
        [article](Web-HTML-Reference-Elements-article--4ec738c942.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md),
        [blockquote](Web-HTML-Reference-Elements-blockquote--506412081b.md), [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md), [div](Web-HTML-Reference-Elements-div--54711d13fa.md),
        [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md),
        [figcaption](Web-HTML-Reference-Elements-figcaption--21bee4bf12.md), [figure](Web-HTML-Reference-Elements-figure--c1406edaad.md),
        [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md), [form](Web-HTML-Reference-Elements-form--e617bd7006.md),
        [h1](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h2](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md),
        [h3](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h4](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md),
        [h5](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h6](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md),
        [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [hgroup](Web-HTML-Reference-Elements-hgroup--b7fcd9310d.md), [hr](Web-HTML-Reference-Elements-hr--77f78e7360.md),
        [main](Web-HTML-Reference-Elements-main--406ead69db.md), [menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md),
        [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md), [pre](Web-HTML-Reference-Elements-pre--104b655c5c.md), [search](Web-HTML-Reference-Elements-search--efb38fa8a6.md),
        [section](Web-HTML-Reference-Elements-section--172d75b2e5.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md),
        [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md) or another <code>&lt;p&gt;</code>
        element, or if there is no more content in the parent element and the
        parent element is not an [a](Web-HTML-Reference-Elements-a--07936cb586.md), [audio](Web-HTML-Reference-Elements-audio--6720109902.md),
        [del](Web-HTML-Reference-Elements-del--17efd5484a.md), [ins](Web-HTML-Reference-Elements-ins--dcd3bab53b.md), [map](Web-HTML-Reference-Elements-map--a82af7414c.md),
        [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md) or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md) element,
        or an autonomous custom element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >flow content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md"
          >paragraph</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>Any</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLParagraphElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLParagraphElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/p)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/p)

## See also

- [hr](Web-HTML-Reference-Elements-hr--77f78e7360.md)
- [br](Web-HTML-Reference-Elements-br--35cca3ccf8.md)
