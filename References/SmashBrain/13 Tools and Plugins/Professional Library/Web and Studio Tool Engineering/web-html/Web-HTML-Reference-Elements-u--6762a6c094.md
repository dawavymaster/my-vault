---
title: MDN — `<u>` HTML unarticulated annotation (underline) element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/u
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa205fbf55c1c2b21b9c26a311aeffb0b559a9c5a1df5f04e6412776c61444ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 768
---

# MDN — `<u>` HTML unarticulated annotation (underline) element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: generic role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) · [`text-decoration` CSS property](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<b>` HTML bring attention to element](Web-HTML-Reference-Elements-b--2011e44237.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/u) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/u/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/u/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.u`

## Reference text

The **`<u>`** [HTML](Web-HTML--861c0fcac6.md) element represents a span of inline text which should be rendered in a way that indicates that it has a non-textual annotation. This is rendered by default as a single solid underline, but may be altered using CSS.

> [!WARNING]
> This element used to be called the "Underline" element in older versions of HTML, and is still sometimes misused in this way. To underline text, you should instead apply a style that includes the CSS [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property set to `underline`.

[MDN InteractiveExample — HTML Demo: &lt;u&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/u)

<!-- cSpell:ignore speling corect -->

```html interactive-example
<p>
  You could use this element to highlight <u>speling</u> mistakes, so the writer
  can <u>corect</u> them.
</p>
```

```css interactive-example
p {
  margin: 0;
}

u {
  text-decoration: red wavy underline;
}
```

See the [Usage notes](#usage_notes) section for further details on when it's appropriate to use `<u>` and when it isn't.

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

Along with other pure styling elements, the original HTML Underline (`<u>`) element was deprecated in HTML 4; however, `<u>` was restored in HTML 5 with a new, semantic, meaning: to mark text as having some form of non-textual annotation applied.

> [!NOTE]
> Avoid using the `<u>` element with its default styling (of underlined text) in such a way as to be confused with a hyperlink, which is also underlined by default.

### Use cases

Valid use cases for the `<u>` element include annotating spelling errors, applying a [proper name mark](https://en.wikipedia.org/wiki/Proper_name_mark) to denote proper names in Chinese text, and other forms of annotation.

You should _not_ use `<u>` to underline text for presentation purposes, or to denote titles of books.

### Other elements to consider using

In most cases, you should use an element other than `<u>`, such as:

- [em](Web-HTML-Reference-Elements-em--dea393b1c3.md) to denote stress emphasis
- [b](Web-HTML-Reference-Elements-b--2011e44237.md) to draw attention to text
- [mark](Web-HTML-Reference-Elements-mark--a3c626a1f4.md) to mark key words or phrases
- [strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md) to indicate that text has strong importance
- [cite](Web-HTML-Reference-Elements-cite--0d62321336.md) to mark the titles of books or other publications
- [i](Web-HTML-Reference-Elements-i--9ee99add9f.md) to denote technical terms, transliterations, thoughts, or names of vessels in Western texts

To provide textual annotations (as opposed to the non-textual annotations created with `<u>`), use the [ruby](Web-HTML-Reference-Elements-ruby--fbbd3f524c.md) element.

To apply an underlined appearance without any semantic meaning, use the [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property's value `underline`.

## Examples

### Indicating a spelling error

This example uses the `<u>` element and some CSS to display a paragraph which includes a misspelled error, with the error indicated in the red wavy underline style which is fairly commonly used for this purpose.

#### HTML

<!-- cSpell:ignore wrnogly -->

```html
<p>This paragraph includes a <u class="spelling">wrnogly</u> spelled word.</p>
```

In the HTML, we see the use of `<u>` with a class, `spelling`, which is used to indicate the misspelling of the word "wrongly".

#### CSS

```css
u.spelling {
  text-decoration: red wavy underline;
}
```

This CSS indicates that when the `<u>` element is styled with the class `spelling`, it should have a red wavy underline underneath its text. This is a common styling for spelling errors. Another common style can be presented using `red dashed underline`.

#### Result

The result should be familiar to anyone who has used any of the more popular word processors available today.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/u)

### Avoiding \<u>

Most of the time, you actually don't want to use `<u>`. Here are some examples that show what you should do instead in several cases.

#### Non-semantic underlines

To underline text without implying any semantic meaning, use a [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element with the [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property set to `"underline"`, as shown below.

##### HTML

```html
<span class="underline">Today's Special</span>
<br />
Chicken Noodle Soup With Carrots
```

##### CSS

```css
.underline {
  text-decoration: underline;
}
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/u)

#### Presenting a book title

Book titles should be presented using the [cite](Web-HTML-Reference-Elements-cite--0d62321336.md) element instead of `<u>` or even `<i>`.

##### Using the cite element

```html
<p>The class read <cite>Moby-Dick</cite> in the first term.</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/u)

##### Styling the cite element

The default styling for the `<cite>` element renders the text in italics. You can override that using CSS:

```html
<p>The class read <cite>Moby-Dick</cite> in the first term.</p>
```

```css
cite {
  font-style: normal;
  text-decoration: underline;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/u)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/u)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/u)

## See also

- The [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md), [i](Web-HTML-Reference-Elements-i--9ee99add9f.md), [em](Web-HTML-Reference-Elements-em--dea393b1c3.md), [b](Web-HTML-Reference-Elements-b--2011e44237.md), and [cite](Web-HTML-Reference-Elements-cite--0d62321336.md) elements should usually be used instead.
- The CSS [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property should be used for non-semantic underlining.
