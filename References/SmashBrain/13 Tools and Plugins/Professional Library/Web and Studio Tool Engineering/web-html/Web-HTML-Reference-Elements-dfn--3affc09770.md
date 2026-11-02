---
title: MDN — `<dfn>` HTML definition element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dfn
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 127df899999f74dc60436f688312c85c7f8e9ec5ade6473a8ef1352211e48496
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 789
---

# MDN — `<dfn>` HTML definition element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: term role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<a>` HTML anchor element](Web-HTML-Reference-Elements-a--07936cb586.md) · [`<abbr>` HTML abbreviation element](Web-HTML-Reference-Elements-abbr--863df59912.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dfn) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/dfn/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/dfn/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.dfn`

## Reference text

The **`<dfn>`** [HTML](Web-HTML--861c0fcac6.md) element indicates a term to be defined. The `<dfn>` element should be used in a complete definition statement, where the full definition of the term can be one of the following:

- The ancestor paragraph (a block of text, sometimes marked by a [p](Web-HTML-Reference-Elements-p--efd25df974.md) element)
- The [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md)/[dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) pairing
- The nearest [section](Web-HTML-Guides-Content_categories--d5aed06c6f.md) ancestor of the `<dfn>` element,

[MDN InteractiveExample — HTML Demo: &lt;dfn&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dfn)

```html interactive-example
<p>
  A <dfn id="def-validator">validator</dfn> is a program that checks for syntax
  errors in code or documents.
</p>
```

```css interactive-example
dfn {
  /* Add your styles here */
}
```

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

The [`title`](Web-HTML-Reference-Global_attributes-title--47469b3d06.md) attribute has special meaning, as noted below.

## Usage notes

There are some not-entirely-obvious aspects to using the `<dfn>` element. We examine those here.

### Specifying the term being defined

The term being defined is identified following these rules:

1. If the `<dfn>` element has a [`title`](Web-HTML-Reference-Global_attributes-title--47469b3d06.md) attribute, the value of the `title` attribute is considered to be the term being defined. The element must still have text within it, but that text may be an abbreviation (perhaps using [abbr](Web-HTML-Reference-Elements-abbr--863df59912.md)) or another form of the term.
2. If the `<dfn>` contains a single child element and does not have any text content of its own, and the child element is an [abbr](Web-HTML-Reference-Elements-abbr--863df59912.md) element with a `title` attribute itself, then the exact value of the `<abbr>` element's `title` is the term being defined.
3. Otherwise, the text content of the `<dfn>` element is the term being defined. This is shown [in the first example below](#basic_identification_of_a_term).

> [!NOTE]
> If the `<dfn>` element has a `title` attribute, it _must_ contain the term being defined and no other text.

### Links to `<dfn>` elements

If you include an [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute on the `<dfn>` element, you can then link to it using [a](Web-HTML-Reference-Elements-a--07936cb586.md) elements. Such links should be uses of the term, with the intent being that the reader can quickly navigate to the term's definition if they're not already aware of it, by clicking on the term's link.

This is shown in the example under [Links to definitions](#links_to_definitions) below.

## Examples

Let's take a look at some examples of various usage scenarios.

### Basic identification of a term

This example uses a plain `<dfn>` element to identify the location of a term within the definition.

#### HTML

```html
<p>
  The <strong>HTML Definition element (<dfn>&lt;dfn&gt;</dfn>)</strong> is used
  to indicate the term being defined within the context of a definition phrase
  or sentence.
</p>
```

Since the `<dfn>` element has no `title`, the text contents of the `<dfn>` element itself are used as the term being defined.

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dfn)

### Links to definitions

To add links to the definitions, you create the link the same way you always do, with the [a](Web-HTML-Reference-Elements-a--07936cb586.md) element.

#### HTML

```html-nolint
<p>
  The
  <strong>HTML Definition element (<dfn id="definition-dfn">&lt;dfn&gt;</dfn>)</strong>
  is used to indicate the term being defined within the context of a definition
  phrase or sentence.
</p>

<p>
  Lorem ipsum dolor sit amet, consectetur adipiscing elit. Graece donan, Latine
  voluptatem vocant. Confecta res esset. Duo Reges: constructio interrete.
  Scrupulum, inquam, abeunti;
</p>

<p>
  Because of all of that, we decided to use the
  <code><a href="#definition-dfn">&lt;dfn&gt;</a></code> element for this
  project.
</p>
```

Here we see the definition — now with an [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute, `"definition-dfn"`, which can be used as the target of a link. Later on, a link is created using `<a>` with the [`href`](Web-HTML-Reference-Elements-a--07936cb586.md) attribute set to `"#definition-dfn"` to set up the link back to the definition.

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dfn)

### Using abbreviations and definitions together

In some cases, you may wish to use an abbreviation for a term when defining it. This can be done by using the `<dfn>` and [abbr](Web-HTML-Reference-Elements-abbr--863df59912.md) elements in tandem, like this:

#### HTML

```html
<p>
  The <dfn><abbr title="Hubble Space Telescope">HST</abbr></dfn> is among the
  most productive scientific instruments ever constructed. It has been in orbit
  for over 20 years, scanning the sky and returning data and photographs of
  unprecedented quality and detail.
</p>

<p>
  Indeed, the <abbr title="Hubble Space Telescope">HST</abbr> has arguably done
  more to advance science than any device ever built.
</p>
```

Note the `<abbr>` element nested inside the `<dfn>`. The former establishes that the term is an abbreviation ("HST") and specifies the full term ("Hubble Space Telescope") in its `title` attribute. The latter indicates that the abbreviated term represents a term being defined.

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dfn)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">palpable content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Phrasing content</a>,
        but no <code>&lt;dfn&gt;</code> element must be a descendant.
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
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md"><code>term</code></a></td>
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dfn)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dfn)

## See also

- Elements related to definition lists: [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md), [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md), [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md)
- [abbr](Web-HTML-Reference-Elements-abbr--863df59912.md)
