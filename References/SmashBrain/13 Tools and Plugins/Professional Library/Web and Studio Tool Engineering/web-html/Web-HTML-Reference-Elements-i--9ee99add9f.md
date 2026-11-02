---
title: MDN — `<i>` HTML idiomatic text element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/i
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3172a0ee53f938c6cd6e9fb11db691b944716b51aa546e73635aa05da99bc41e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 552
---

# MDN — `<i>` HTML idiomatic text element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: generic role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<address>` HTML contact address element](Web-HTML-Reference-Elements-address--cc58e83935.md) · [`<cite>` HTML citation element](Web-HTML-Reference-Elements-cite--0d62321336.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/i) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/i/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/i/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.i`

## Reference text

The **`<i>`** [HTML](Web-HTML--861c0fcac6.md) element represents a range of text that is set off from the normal text for some reason, such as idiomatic text, technical terms, taxonomical designations, among others. Historically, these have been presented using italicized type, which is the original source of the `<i>` naming of this element.

[MDN InteractiveExample — HTML Demo: &lt;i&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/i)

```html interactive-example
<p>I looked at it and thought <i>This can't be real!</i></p>

<p>
  <i>Musa</i> is one of two or three genera in the family <i>Musaceae</i>; it
  includes bananas and plantains.
</p>

<p>
  The term <i>bandwidth</i> describes the measure of how much information can
  pass through a data connection in a given amount of time.
</p>
```

```css interactive-example
i {
  /* Add your styles here */
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

- Use the `<i>` element for text that is set off from the normal prose for readability reasons. This would be a range of text with different semantic meaning than the surrounding text. Among the use cases for the `<i>` element are spans of text representing a different quality or mode of text, such as:
  - Alternative voice or mood
  - Taxonomic designations (such as the genus and species "_Homo sapiens_")
  - Idiomatic terms from another language (such as "_et cetera_"); these should include the [`lang`](Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute to identify the language
  - Technical terms
  - Transliterations
  - Thoughts (such as "She wondered, _What is this writer talking about, anyway?_")
  - Ship or vessel names in Western writing systems (such as "They searched the docks for the _Empress of the Galaxy_, the ship to which they were assigned.")

- In earlier versions of the HTML specification, the `<i>` element was merely a presentational element used to display text in italics, much like the `<b>` element was used to display text in bold letters. This is no longer true, as these tags now define semantics rather than typographic appearance. A browser will typically still display the contents of the `<i>` element in italic type, but is, by definition, no longer required to do so. To display text in italic type, authors should use the CSS [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style) property.
- Be sure the text in question is not actually more appropriately marked up with another element.
  - Use [em](Web-HTML-Reference-Elements-em--dea393b1c3.md) to indicate stress emphasis.
  - Use [strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md) to indicate importance, seriousness, or urgency.
  - Use [mark](Web-HTML-Reference-Elements-mark--a3c626a1f4.md) to indicate relevance.
  - Use [cite](Web-HTML-Reference-Elements-cite--0d62321336.md) to mark up the name of a work, such as a book, play, or song.
  - Use [dfn](Web-HTML-Reference-Elements-dfn--3affc09770.md) to mark up the defining instance of a term.

## Examples

This example demonstrates using the `<i>` element to mark text that is in another language.

```html
<p>
  The Latin phrase <i lang="la">Veni, vidi, vici</i> is often mentioned in
  music, art, and literature.
</p>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/i)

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
          >phrasing content</a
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
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >.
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
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/i)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/i)

## See also

- [em](Web-HTML-Reference-Elements-em--dea393b1c3.md)
- Other italicized elements: [var](Web-HTML-Reference-Elements-var--3d613c94d5.md), [dfn](Web-HTML-Reference-Elements-dfn--3affc09770.md), [cite](Web-HTML-Reference-Elements-cite--0d62321336.md), [address](Web-HTML-Reference-Elements-address--cc58e83935.md)
