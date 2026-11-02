---
title: MDN — `<ruby>` HTML ruby annotation element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4f2255f3d4f896656b1dc54c7eebfd5f3759b7c7dc97713253c33283d331357c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 394
---

# MDN — `<ruby>` HTML ruby annotation element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [`ruby-overhang` CSS property](../web-css/Web-CSS-Reference-Properties-ruby-overhang--a81497ac13.md) · [`text-transform` CSS property](../web-css/Web-CSS-Reference-Properties-text-transform--7f83027f0e.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<rp>` HTML ruby fallback parenthesis element](Web-HTML-Reference-Elements-rp--c26e34b05a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/ruby/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/ruby/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.ruby`

## Reference text

The **`<ruby>`** [HTML](Web-HTML--861c0fcac6.md) element represents small annotations that are rendered above, below, or next to base text, usually used for showing the pronunciation of East Asian characters. It can also be used for annotating other kinds of text, but this usage is less common.

The term _ruby_ originated as [a unit of measurement used by typesetters](https://en.wikipedia.org/wiki/Agate_(typography)), representing the smallest size that text can be printed on newsprint while remaining legible.

[MDN InteractiveExample — HTML Demo: &lt;ruby&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby)

```html interactive-example
<ruby> 明日 <rp>(</rp><rt>Ashita</rt><rp>)</rp> </ruby>
```

```css interactive-example
ruby {
  font-size: 2em;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Examples

### Example 1: Character

```html
<ruby>
  漢 <rp>(</rp><rt>Kan</rt><rp>)</rp> 字 <rp>(</rp><rt>ji</rt><rp>)</rp>
</ruby>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby)

### Example 2: Word

```html
<ruby> 明日 <rp>(</rp><rt>Ashita</rt><rp>)</rp> </ruby>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby)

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
        One or more groups, each consisting of two parts:
        <ol>
          <li>The base text, which is either:
            <ul>
              <li><a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Phrasing content</a>, but with no <code>&lt;ruby&gt;</code> elements and with no <code>&lt;ruby&gt;</code> element descendants, or</li>
              <li>A single <code>&lt;ruby&gt;</code> element that itself has no <code>&lt;ruby&gt;</code> element descendants.</li>
            </ul>
          </li>
          <li>The annotations for the base text, which is either:
            <ul>
              <li>One or more [rt](Web-HTML-Reference-Elements-rt--9dba00d271.md) elements, or</li>
              <li>An [rp](Web-HTML-Reference-Elements-rp--c26e34b05a.md) element followed by one or more [rt](Web-HTML-Reference-Elements-rt--9dba00d271.md) elements, each of which is itself followed by an [rp](Web-HTML-Reference-Elements-rp--c26e34b05a.md) element (that is, <code>rp, rt, rp, rt, ..., rp</code>).</li>
            </ul>
          </li>
        </ol>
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
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby)

## See also

- [rt](Web-HTML-Reference-Elements-rt--9dba00d271.md)
- [rp](Web-HTML-Reference-Elements-rp--c26e34b05a.md)
- [ruby-overhang](../web-css/Web-CSS-Reference-Properties-ruby-overhang--a81497ac13.md)
- [text-transform](../web-css/Web-CSS-Reference-Properties-text-transform--7f83027f0e.md): full-size-kana
- [CSS ruby layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Ruby_layout) module
