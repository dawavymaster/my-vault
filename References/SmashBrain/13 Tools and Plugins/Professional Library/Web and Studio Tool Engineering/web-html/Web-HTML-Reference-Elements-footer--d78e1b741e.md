---
title: MDN — `<footer>` HTML footer element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/footer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e914c505ad20193adcd351ab06ffc8b8721d93eba323c812d63e4f557eb05b4c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 641
---

# MDN — `<footer>` HTML footer element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA basics](../learn_web_development/Learn_web_development-Core-Accessibility-WAI-ARIA_basics--b06bdb44ec.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: article role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md) · [ARIA: complementary role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md) · [ARIA: contentinfo role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md) · [ARIA: generic role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/footer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/footer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/footer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.footer`

## Reference text

The **`<footer>`** [HTML](Web-HTML--861c0fcac6.md) element represents a footer for its nearest ancestor [sectioning content](Web-HTML-Guides-Content_categories--d5aed06c6f.md) or [sectioning root](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element. A `<footer>` typically contains information about the author of the section, copyright data or links to related documents.

[MDN InteractiveExample — HTML Demo: &lt;footer&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/footer)

```html interactive-example
<article>
  <h1>How to be a wizard</h1>
  <ol>
    <li>Grow a long, majestic beard.</li>
    <li>Wear a tall, pointed hat.</li>
    <li>Have I mentioned the beard?</li>
  </ol>
  <footer>
    <p>© 2018 Gandalf</p>
  </footer>
</article>
```

```css interactive-example
article {
  min-height: 100%;
  display: grid;
  grid-template-rows: auto 1fr auto;
}

footer {
  display: flex;
  justify-content: center;
  padding: 5px;
  background-color: #45a1ff;
  color: white;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

- Enclose information about the author in an [address](Web-HTML-Reference-Elements-address--cc58e83935.md) element that can be included into the `<footer>` element.
- When the nearest ancestor sectioning content or sectioning root element is the body element the footer applies to the whole page.
- The `<footer>` element is not sectioning content and therefore doesn't introduce a new section in the [outline](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md).

## Accessibility

Prior to the release of Safari 13, the `contentinfo` [landmark role](../learn_web_development/Learn_web_development-Core-Accessibility-WAI-ARIA_basics--b06bdb44ec.md) was not properly exposed by [VoiceOver](https://help.apple.com/voiceover/info/guide/). If needing to support legacy Safari browsers, add `role="contentinfo"` to the `footer` element to ensure the landmark will be properly exposed.

- Related: [WebKit Bugzilla: 146930 – AX: HTML native elements (header, footer, main, aside, nav) should work the same as ARIA landmarks, sometimes they don't](https://webkit.org/b/146930)

## Examples

```html
<body>
  <h3>FIFA World Cup top goalscorers</h3>
  <ol>
    <li>Miroslav Klose, 16</li>
    <li>Ronaldo Nazário, 15</li>
    <li>Gerd Müller, 14</li>
  </ol>

  <footer>
    <small>
      Copyright © 2023 Football History Archives. All Rights Reserved.
    </small>
  </footer>
</body>
```

```css
footer {
  text-align: center;
  padding: 5px;
  background-color: #abbaba;
  color: black;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/footer)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>, but with no <code>&#x3C;footer></code> or
        [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md) descendants.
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
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">flow content</a>. Note that a <code>&#x3C;footer></code> element must not be a
        descendant of an [address](Web-HTML-Reference-Elements-address--cc58e83935.md),
        [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md) or another
        <code>&#x3C;footer></code> element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md">contentinfo</a>, or
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md">generic</a>
        if a descendant of an
        <a href="Web-HTML-Reference-Elements-article--4ec738c942.md">article</a>,
        <a href="Web-HTML-Reference-Elements-aside--187f1b8086.md">aside</a>,
        <a href="Web-HTML-Reference-Elements-main--406ead69db.md">main</a>,
        <a href="Web-HTML-Reference-Elements-nav--d0fb363bf0.md">nav</a> or
        <a href="Web-HTML-Reference-Elements-section--172d75b2e5.md">section</a> element, or
        an element with
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md">article</a></code>,
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md">complementary</a></code>,
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md">main</a></code>,
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-navigation_role--ed99706f45.md">navigation</a></code>
        or
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md">region</a></code> role
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md"><code>group</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a> or
        <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/footer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/footer)

## See also

- Other section-related elements: [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [article](Web-HTML-Reference-Elements-article--4ec738c942.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md), [h1](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h2](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h3](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h4](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h5](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h6](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [hgroup](Web-HTML-Reference-Elements-hgroup--b7fcd9310d.md), [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [section](Web-HTML-Reference-Elements-section--172d75b2e5.md), [address](Web-HTML-Reference-Elements-address--cc58e83935.md);
- [Using HTML sections and outlines](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)
- [ARIA: Contentinfo role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md)
