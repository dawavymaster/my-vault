---
title: MDN — `<b>` HTML bring attention to element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/b
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bce0c88a8b31d19e50100880d0779d7bfa936d5ef93db6142b6abd1117d4a957
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 541
---

# MDN — `<b>` HTML bring attention to element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: generic role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<h1>–<h6>` HTML section heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<a>` HTML anchor element](Web-HTML-Reference-Elements-a--07936cb586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/b) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/b/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/b/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.b`

## Reference text

The **`<b>`** [HTML](Web-HTML--861c0fcac6.md) element is used to draw the reader's attention to the element's contents, which are not otherwise granted special importance. This was formerly known as the Boldface element, and most browsers still draw the text in boldface. However, you should not use `<b>` for styling text or granting importance. If you wish to create boldface text, you should use the CSS [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) property. If you wish to indicate an element is of special importance, you should use the [strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md) element.

[MDN InteractiveExample — HTML Demo: &lt;b&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/b)

```html interactive-example
<p>
  The two most popular science courses offered by the school are
  <b class="term">chemistry</b> (the study of chemicals and the composition of
  substances) and <b class="term">physics</b> (the study of the nature and
  properties of matter and energy).
</p>
```

```css interactive-example
b {
  /* Add your styles here */
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

- Use the `<b>` for cases like keywords in a summary, product names in a review, or other spans of text whose typical presentation would be boldfaced (but not including any special importance).
- Do not confuse the `<b>` element with the [strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md), [em](Web-HTML-Reference-Elements-em--dea393b1c3.md), or [mark](Web-HTML-Reference-Elements-mark--a3c626a1f4.md) elements. The [strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md) element represents text of certain _importance_, [em](Web-HTML-Reference-Elements-em--dea393b1c3.md) puts some emphasis on the text and the [mark](Web-HTML-Reference-Elements-mark--a3c626a1f4.md) element represents text of certain _relevance_. The `<b>` element doesn't convey such special semantic information; use it only when no others fit.
- Similarly, do not mark titles and headings using the `<b>` element. For this purpose, use the [h1](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) to [h6](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) tags. Further, stylesheets can change the default style of these elements, with the result that they are not _necessarily_ displayed in bold.
- It is a good practice to use the [`class`](Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) attribute on the `<b>` element in order to convey additional semantic information as needed (for example `<b class="lead">` for the first sentence in a paragraph). This makes it easier to manage multiple use cases of `<b>` if your stylistic needs change, without the need to change all of its uses in the HTML.
- Historically, the `<b>` element was meant to make text boldface. Styling information has been deprecated since HTML4, so the meaning of the `<b>` element has been changed.
- If there is no semantic purpose to using the `<b>` element, you should use the CSS [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) property with the value `"bold"` instead in order to make text bold.

## Examples

```html
<p>
  This article describes several <b class="keywords">text-level</b> elements. It
  explains their usage in an <b class="keywords">HTML</b> document.
</p>
Keywords are displayed with the default style of the
<b>element, likely in bold.</b>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/b)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/b)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/b)

## See also

- Other elements conveying text-level semantics: [a](Web-HTML-Reference-Elements-a--07936cb586.md), [em](Web-HTML-Reference-Elements-em--dea393b1c3.md), [strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md), [small](Web-HTML-Reference-Elements-small--afd7a1e5d5.md), [cite](Web-HTML-Reference-Elements-cite--0d62321336.md), [q](Web-HTML-Reference-Elements-q--7e021ee412.md), [dfn](Web-HTML-Reference-Elements-dfn--3affc09770.md), [abbr](Web-HTML-Reference-Elements-abbr--863df59912.md), [time](Web-HTML-Reference-Elements-time--7f69c771f9.md), [code](Web-HTML-Reference-Elements-code--e62b37f4b3.md), [var](Web-HTML-Reference-Elements-var--3d613c94d5.md), [samp](Web-HTML-Reference-Elements-samp--b95e04856a.md), [kbd](Web-HTML-Reference-Elements-kbd--5da5043e48.md), [sub](Web-HTML-Reference-Elements-sub--107e6b3ef8.md), [sup](Web-HTML-Reference-Elements-sup--00a10e9fd8.md), [i](Web-HTML-Reference-Elements-i--9ee99add9f.md), [mark](Web-HTML-Reference-Elements-mark--a3c626a1f4.md), [ruby](Web-HTML-Reference-Elements-ruby--fbbd3f524c.md), [rp](Web-HTML-Reference-Elements-rp--c26e34b05a.md), [rt](Web-HTML-Reference-Elements-rt--9dba00d271.md), [bdo](Web-HTML-Reference-Elements-bdo--84262a9664.md), [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md), [br](Web-HTML-Reference-Elements-br--35cca3ccf8.md), [wbr](Web-HTML-Reference-Elements-wbr--1562e44e71.md).
- [Using \<b> and \<i> elements (W3C)](https://www.w3.org/International/questions/qa-b-and-i-tags)
