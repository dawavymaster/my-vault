---
title: MDN — `<bdi>` HTML bidirectional isolate element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 358da87c17485abbe2c966c45e17cd6bba658dabe64b10cdbd87684d5ce91e56
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 816
---

# MDN — `<bdi>` HTML bidirectional isolate element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: generic role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) · [`direction` CSS property](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`unicode-bidi` CSS property](../web-css/Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/bdi/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/bdi/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.bdi`

## Reference text

The **`<bdi>`** [HTML](Web-HTML--861c0fcac6.md) element tells the browser's bidirectional algorithm to treat the text it contains in isolation from its surrounding text. It's particularly useful when a website dynamically inserts some text and doesn't know the directionality of the text being inserted.

[MDN InteractiveExample — HTML Demo: &lt;bdi&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi)

```html interactive-example
<h1>World wrestling championships</h1>

<ul>
  <li><bdi class="name">Evil Steven</bdi>: 1st place</li>
  <li><bdi class="name">François fatale</bdi>: 2nd place</li>
  <li><span class="name">سما</span>: 3rd place</li>
  <li><bdi class="name">الرجل القوي إيان</bdi>: 4th place</li>
  <li><span class="name" dir="auto">سما</span>: 5th place</li>
</ul>
```

```css interactive-example
html {
  font-family: sans-serif;
}

bdi {
  /* Add your styles here */
}

.name {
  color: red;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

If the [`dir`](Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) attribute is unspecified, the element still behaves as if `dir="auto"` is specified.

## Usage notes

Bidirectional text is text that may contain both sequences of characters that are arranged left-to-right (LTR) and sequences of characters that are arranged right-to-left (RTL), such as an Arabic quotation embedded in an English string. Browsers implement the [Unicode Bidirectional Algorithm](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics) to handle this. In this algorithm, characters are given an implicit directionality: for example, Latin characters are treated as LTR while Arabic characters are treated as RTL. Some other characters (such as spaces and some punctuation) are treated as neutral and are assigned directionality based on that of their surrounding characters.

Usually, the bidirectional algorithm will do the right thing without the author having to provide any special markup but, occasionally, the algorithm needs help. That's where `<bdi>` comes in.

The `<bdi>` element is used to wrap a span of text and instructs the bidirectional algorithm to treat this text in isolation from its surroundings. This works in two ways:

- The directionality of text embedded in `<bdi>` _does not influence_ the directionality of the surrounding text.
- The directionality of text embedded in `<bdi>` _is not influenced by_ the directionality of the surrounding text.

For example, consider some text like:

```plain
EMBEDDED-TEXT - 1st place
```

If `EMBEDDED-TEXT` is LTR, this works fine. But if `EMBEDDED-TEXT` is RTL, then `- 1` will be treated as RTL text (because it consists of neutral and weak characters). The result will be garbled:

```plain
1 - EMBEDDED-TEXTst place
```

If you know the directionality of `EMBEDDED-TEXT` in advance, you can fix this problem by wrapping `EMBEDDED-TEXT` in a [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md) with the [`dir`](Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) attribute set to the known directionality. But if you don't know the directionality - for example, because `EMBEDDED-TEXT` is being read from a database or entered by the user - you should use `<bdi>` to prevent the directionality of `EMBEDDED-TEXT` from affecting its surroundings.

Though the same visual effect can be achieved using the CSS rule [unicode-bidi: isolate](../web-css/Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) on a [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md) or another text-formatting element, HTML authors should not use this approach because it is not semantic and browsers are allowed to ignore CSS styling.

If a semantic element such as [cite](Web-HTML-Reference-Elements-cite--0d62321336.md) is appropriate, prefer using `<cite dir="auto">` instead of `<bdi>`. If no semantic element is appropriate and the intended direction is `auto` (infer from content), `<bdi>` is shorter than `<span dir="auto">` and conveys the author intent better. When specifying explicit directionalities such as `ltr`, `<bdi dir="ltr">` and `<span dir="ltr">` are exactly equivalent.

## Examples

### No bdi with only LTR

This example lists the winners of a competition using [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements only. When the names only contain LTR text the results look fine:

```html
<ul>
  <li><span class="name">Henrietta Boffin</span> - 1st place</li>
  <li><span class="name">Jerry Cruncher</span> - 2nd place</li>
</ul>
```

```css hidden
body {
  border: 1px solid #3f87a6;
  max-width: calc(100% - 40px - 6px);
  padding: 20px;
  width: calc(100% - 40px - 6px);
  border-width: 1px 1px 1px 5px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi)

### No bdi with RTL text

This example lists the winners of a competition using [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements only, and one of the winners has a name consisting of RTL text. In this case the `- 1`, which consists of characters with neutral or weak directionality, will adopt the directionality of the RTL text, and the result will be garbled:

```html
<ul>
  <li><span class="name">اَلأَعْشَى</span> - 1st place</li>
  <li><span class="name">Jerry Cruncher</span> - 2nd place</li>
</ul>
```

```css hidden
body {
  border: 1px solid #3f87a6;
  max-width: calc(100% - 40px - 6px);
  padding: 20px;
  width: calc(100% - 40px - 6px);
  border-width: 1px 1px 1px 5px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi)

### Using bdi with LTR and RTL text

This example lists the winners of a competition using `<bdi>` elements. These elements instruct the browser to treat the name in isolation from its embedding context, so the example output is properly ordered:

```html
<ul>
  <li><bdi class="name">اَلأَعْشَى</bdi> - 1st place</li>
  <li><bdi class="name">Jerry Cruncher</bdi> - 2nd place</li>
</ul>
```

```css hidden
body {
  border: 1px solid #3f87a6;
  max-width: calc(100% - 40px - 6px);
  padding: 20px;
  width: calc(100% - 40px - 6px);
  border-width: 1px 1px 1px 5px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi)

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/bdi)

## See also

- [Inline markup and bidirectional text in HTML](https://www.w3.org/International/articles/inline-bidi-markup/)
- [Unicode Bidirectional Algorithm basics](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)
- [Localization](https://developer.mozilla.org/en-US/docs/Glossary/Localization)
- Related HTML element: [bdo](Web-HTML-Reference-Elements-bdo--84262a9664.md)
- Related CSS properties: [direction](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md), [unicode-bidi](../web-css/Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md)
