---
title: MDN — `<dl>` HTML description list element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9837bb6df8f649b1755990d204ff341d6a91f792dcb82f813d0a94fd053a005f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 641
---

# MDN — `<dl>` HTML description list element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: group role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [ARIA: list role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [`line-height` CSS property](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) · [`margin` CSS property](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/dl/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/dl/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.dl`

## Reference text

The **`<dl>`** [HTML](Web-HTML--861c0fcac6.md) element represents a description list. The element encloses a list of groups of terms (specified using the [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md) element) and descriptions (provided by [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) elements). Common uses for this element are to implement a glossary or to display metadata (a list of key-value pairs).

[MDN InteractiveExample — HTML Demo: &lt;dl&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl)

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

This element also accepts the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `compact` *[deprecated]*
  - : This Boolean attribute hints that the list should be rendered in a compact style. The interpretation of this attribute is browser-specific. Use [CSS](../web-css/Web-CSS--2f6ea8623d.md) instead: to give a similar effect as the `compact` attribute, the CSS property [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) can be used with a value of `80%`.

## Accessibility

Each screen reader exposes `<dl>` content differently, including total count, terms/definitions context, and navigation methods. These differences are not necessarily bugs.
As of iOS 14, VoiceOver will announce that `<dl>` content is a list when navigating with the virtual cursor (not via the read-all command). VoiceOver does not support list navigation commands with `<dl>`. Be careful applying ARIA `term` and `definition` roles to `<dl>` constructs as VoiceOver (macOS and iOS) will adjust how they are announced.

- [VoiceOver on iOS 14 Supports Description Lists](https://adrianroselli.com/2020/09/voiceover-on-ios-14-supports-description-lists.html)
- [Brief Note on Description List Support](https://adrianroselli.com/2022/12/brief-note-on-description-list-support.html)

## Examples

### Single term and description

```html
<dl>
  <dt>Firefox</dt>
  <dd>
    A free, open source, cross-platform, graphical web browser developed by the
    Mozilla Corporation and hundreds of volunteers.
  </dd>

  <!-- Other terms and descriptions -->
</dl>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl)

### Multiple terms, single description

```html
<dl>
  <dt>Firefox</dt>
  <dt>Mozilla Firefox</dt>
  <dt>Fx</dt>
  <dd>
    A free, open source, cross-platform, graphical web browser developed by the
    Mozilla Corporation and hundreds of volunteers.
  </dd>

  <!-- Other terms and descriptions -->
</dl>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl)

### Single term, multiple descriptions

```html
<dl>
  <dt>Firefox</dt>
  <dd>
    A free, open source, cross-platform, graphical web browser developed by the
    Mozilla Corporation and hundreds of volunteers.
  </dd>
  <dd>
    The Red Panda also known as the Lesser Panda, Wah, Bear Cat or Firefox, is a
    mostly herbivorous mammal, slightly larger than a domestic cat (60 cm long).
  </dd>

  <!-- Other terms and descriptions -->
</dl>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl)

### Multiple terms and descriptions

It is also possible to define multiple terms with multiple corresponding descriptions, by combining the examples above.

### Metadata

Description lists are useful for displaying metadata as a list of key-value pairs.

```html
<dl>
  <dt>Name</dt>
  <dd>Godzilla</dd>
  <dt>Born</dt>
  <dd>1952</dd>
  <dt>Birthplace</dt>
  <dd>Japan</dd>
  <dt>Color</dt>
  <dd>Green</dd>
</dl>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl)

Tip: It can be handy to define a key-value separator in the CSS, such as:

```css
dt::after {
  content: ": ";
}
```

### Wrapping name-value groups in `div` elements

HTML allows wrapping each name-value group in a `<dl>` element in a [div](Web-HTML-Reference-Elements-div--54711d13fa.md) element. This can be useful when using [microdata](Web-HTML-Guides-Microdata--c94b750191.md), or when [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) apply to a whole group, or for styling purposes.

```html
<dl>
  <div>
    <dt>Name</dt>
    <dd>Godzilla</dd>
  </div>
  <div>
    <dt>Born</dt>
    <dd>1952</dd>
  </div>
  <div>
    <dt>Birthplace</dt>
    <dd>Japan</dd>
  </div>
  <div>
    <dt>Color</dt>
    <dd>Green</dd>
  </div>
</dl>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl)

## Notes

Do not use this element (nor [ul](Web-HTML-Reference-Elements-ul--e22f246f51.md) elements) to merely create indentation on a page. Although it works, this is a bad practice and obscures the meaning of description lists.

To change the indentation of a description term, use the [CSS](../web-css/Web-CSS--2f6ea8623d.md) [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property.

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
        >, and if the <code>&#x3C;dl></code> element's children include one
        name-value group, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <p>
          Either: Zero or more groups each consisting of one or more
          [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md) elements followed by one or more
          [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) elements, optionally intermixed with
          [script](Web-HTML-Reference-Elements-script--95b9671d49.md) and
          [template](Web-HTML-Reference-Elements-template--d459404402.md) elements.<br />Or: (in
          [WHATWG](https://developer.mozilla.org/en-US/docs/Glossary/WHATWG) HTML, [W3C](https://developer.mozilla.org/en-US/docs/Glossary/W3C) HTML 5.2
          and later) One or more [div](Web-HTML-Reference-Elements-div--54711d13fa.md) elements,
          optionally intermixed with [script](Web-HTML-Reference-Elements-script--95b9671d49.md) and
          [template](Web-HTML-Reference-Elements-template--d459404402.md) elements.
        </p>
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
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md"><code>group</code></a>,
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md"
            >list</a
          ></code
        >, <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLDListElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDListElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dl)

## See also

- [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md)
- [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md)
