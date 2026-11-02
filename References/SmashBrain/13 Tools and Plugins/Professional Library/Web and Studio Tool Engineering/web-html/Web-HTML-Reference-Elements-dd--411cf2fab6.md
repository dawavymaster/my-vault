---
title: MDN — `<dd>` HTML description details element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dd
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 67152dd5c5529da7fa9a8dde5026bb1c8c3ebc44cb84e0b08ac8da3903643d46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
---

# MDN — `<dd>` HTML description details element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<div>` HTML content division element](Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<dl>` HTML description list element](Web-HTML-Reference-Elements-dl--762f20a7df.md) · [`<dt>` HTML description term element](Web-HTML-Reference-Elements-dt--1eb71083f2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dd) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/dd/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/dd/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.dd`

## Reference text

The **`<dd>`** [HTML](Web-HTML--861c0fcac6.md) element provides the description, definition, or value for the preceding term ([dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md)) in a description list ([dl](Web-HTML-Reference-Elements-dl--762f20a7df.md)).

[MDN InteractiveExample — HTML Demo: &lt;dd&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dd)

```html interactive-example
<p>Cryptids of Cornwall:</p>

<dl>
  <dt>Beast of Bodmin</dt>
  <dd>A large feline inhabiting Bodmin Moor.</dd>

  <dt>Morgawr</dt>
  <dd>A sea serpent.</dd>

  <dt>Owlman</dt>
  <dd>A giant owl-like creature.</dd>
</dl>
```

```css interactive-example
p,
dt {
  font-weight: bold;
}

dl,
dd {
  font-size: 0.9rem;
}

dd {
  margin-bottom: 1em;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Examples

For examples, see the [examples provided for the `<dl>` element](Web-HTML-Reference-Elements-dl--762f20a7df.md).

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>None.</td>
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
      <td>
        The start tag is required. The end tag may be omitted if this element is
        immediately followed by another <code>&#x3C;dd></code> element or a
        [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md) element, or if there is no more content in
        the parent element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        A [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md) or a
        [div](Web-HTML-Reference-Elements-div--54711d13fa.md) that is a child of a
        [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md).<br />This element can be used after a
        [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md) or another <code>&lt;dd&gt;</code>
        element.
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
      <th scope="row">DOM interface</th>
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dd)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dd)

## See also

- [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md)
- [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md)
