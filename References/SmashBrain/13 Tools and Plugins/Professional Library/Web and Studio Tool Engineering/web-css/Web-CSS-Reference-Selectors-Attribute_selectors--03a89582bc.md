---
title: MDN — Attribute selectors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Attribute_selectors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5a4da518f563db5edb0fed02ca448c9c0b3cbffd2fe063b5578187f5f0c38225
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 554
---

# MDN — Attribute selectors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Document: querySelector() method](../web-api/Web-API-Document-querySelector--9e4e04059a.md) · [Document: querySelectorAll() method](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) · [DocumentFragment: querySelector() method](../web-api/Web-API-DocumentFragment-querySelector--00dad8d065.md) · [Element: querySelector() method](../web-api/Web-API-Element-querySelector--c6f3d1849d.md) · [Element: querySelectorAll() method](../web-api/Web-API-Element-querySelectorAll--5eda510524.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Attribute_selectors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/attribute_selectors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/attribute_selectors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-selector`
- browser-compat: `css.selectors.attribute`

## Reference text

The CSS **attribute selector** matches elements based on the element having a given attribute explicitly set, with options for defining an attribute value or substring value match.

## Syntax

```css
/* <a> elements with a title attribute */
a[title] {
  color: purple;
}

/* <a> elements with an href matching "https://example.org" */
a[href="https://example.org"] {
  color: green;
}

/* <a> elements with an href containing "example" */
a[href*="example"] {
  font-size: 2em;
}

/* <a> elements with an href ending ".org", case-insensitive */
a[href$=".org" i] {
  font-style: italic;
}

/* <a> elements whose class attribute contains the word "logo" */
a[class~="logo"] {
  padding: 2px;
}
```

- `[attr]`
  - : Represents elements with an attribute name of _attr_.
- `[attr=value]`
  - : Represents elements with an attribute name of _attr_ whose value is exactly _value_.
- `[attr~=value]`
  - : Represents elements with an attribute name of _attr_ whose value is a whitespace-separated list of words, one of which is exactly _value_.
- `[attr|=value]`
  - : Represents elements with an attribute name of _attr_ whose value can be exactly _value_ or can begin with _value_ immediately followed by a hyphen, `-` (U+002D). It is often used for language subcode matches.
- `[attr^=value]`
  - : Represents elements with an attribute name of _attr_ whose value is prefixed (preceded) by _value_.
- `[attr$=value]`
  - : Represents elements with an attribute name of _attr_ whose value is suffixed (followed) by _value_.
- `[attr*=value]`
  - : Represents elements with an attribute name of _attr_ whose value contains at least one occurrence of _value_ within the string.
- `[attr operator value i]`
  - : Adding an `i` (or `I`) before the closing bracket causes the value to be compared case-insensitively (for characters within the [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) range).
- `[attr operator value s]`
  - : Adding an `s` (or `S`) before the closing bracket causes the value to be compared case-sensitively (for characters within the [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) range).

### Values

- `<attr>`
  - : An [ident](Web-CSS-Reference-Values-ident--c6a2a30b4d.md), that is, the unquoted name of the attribute. This can be any valid language-specific attribute (SVG, HTML, XML, etc.), a [`data-*` attribute](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md), or an author-created attribute.
- `<value>`
  - : An [ident](Web-CSS-Reference-Values-ident--c6a2a30b4d.md) or [string](Web-CSS-Reference-Values-string--e0166458c2.md), representing the attribute value. The value must be quoted if it contains spaces or special characters.
- `s` or `i`
  - : Case sensitivity or insensitivity flag. If included before the closing bracket (`]`), makes the value case sensitive or insensitive, irrespective of the markup language.

## Description

The case sensitivity of attribute names and values depends on the document language. In HTML, attribute names are case-insensitive, as are spec-defined [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values. The [case-insensitive HTML attribute values](https://html.spec.whatwg.org/multipage/semantics-other.html#case-sensitivity-of-selectors) are listed in the HTML spec. For these attributes, the attribute value in the selector is case-insensitive, regardless of whether the value is invalid or the attribute for the element on which it is set is invalid.

If the attribute value is case-sensitive, like [`class`](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md), [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md), and [`data-*`](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md) attributes, the attribute selector value match is case-sensitive. Attributes defined outside of the HTML specification, like [`role`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) and [`aria-*`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md) attributes, are also case-sensitive. Case-sensitive attribute selectors can be made case-insensitive with the inclusion of the case-insensitive modifier (`i`).

## Examples

### Links

#### CSS

```css
a {
  color: blue;
}

/* Internal links, beginning with "#" */
a[href^="#"] {
  background-color: gold;
}

/* Links with "example" anywhere in the URL */
a[href*="example"] {
  background-color: silver;
}

/* Links with "insensitive" anywhere in the URL,
   regardless of capitalization */
a[href*="insensitive" i] {
  color: cyan;
}

/* Links with "cAsE" anywhere in the URL,
with matching capitalization */
a[href*="cAsE" s] {
  color: pink;
}

/* Links that end in ".org" */
a[href$=".org"] {
  color: red;
}

/* Links that start with "https://" and end in ".org" */
a[href^="https://"][href$=".org"] {
  color: green;
}
```

#### HTML

```html
<ul>
  <li><a href="#internal">Internal link</a></li>
  <li><a href="http://example.com">Example link</a></li>
  <li><a href="#InSensitive">Insensitive internal link</a></li>
  <li><a href="http://example.org">Example org link</a></li>
  <li><a href="https://example.org">Example https org link</a></li>
</ul>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Attribute_selectors)

### Languages

#### CSS

```css
/* All divs with a `lang` attribute are bold. */
div[lang] {
  font-weight: bold;
}

/* All divs without a `lang` attribute are italicized. */
div:not([lang]) {
  font-style: italic;
}

/* All divs in US English are blue. */
div[lang~="en-us"] {
  color: blue;
}

/* All divs in Portuguese are green. */
div[lang="pt"] {
  color: green;
}

/* All divs in Chinese are red, whether
   simplified (zh-Hans-CN) or traditional (zh-Hant-TW). */
div[lang|="zh"] {
  color: red;
}

/* All divs with a Traditional Chinese
   `data-lang` are purple. */
/* Note: You could also use hyphenated attributes
   without double quotes */
div[data-lang="zh-Hant-TW"] {
  color: purple;
}
```

#### HTML

```html
<div lang="en-us en-gb en-au en-nz">Hello World!</div>
<div lang="pt">Olá Mundo!</div>
<div lang="zh-Hans-CN">世界您好！</div>
<div lang="zh-Hant-TW">世界您好！</div>
<div data-lang="zh-Hant-TW">世界您好！</div>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Attribute_selectors)

### HTML ordered lists

The HTML specification requires the [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to be matched case-insensitively because it is primarily used in the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.
Note that if a modifier is not supported by the user agent, then the selector will not match.

#### CSS

```css
/* Case-sensitivity depends on document language */
ol[type="a"]:first-child {
  list-style-type: lower-alpha;
  background: red;
}

ol[type="i" s] {
  list-style-type: lower-alpha;
  background: lime;
}

ol[type="I" s] {
  list-style-type: upper-alpha;
  background: grey;
}

ol[type="a" i] {
  list-style-type: upper-alpha;
  background: green;
}
```

#### HTML

```html
<ol type="A">
  <li>
    Red background for case-insensitive matching (default for the type selector)
  </li>
</ol>
<ol type="i">
  <li>Lime background if `s` modifier is supported (case-sensitive match)</li>
</ol>
<ol type="I">
  <li>Grey background if `s` modifier is supported (case-sensitive match)</li>
</ol>
<ol type="A">
  <li>
    Green background if `i` modifier is supported (case-insensitive match)
  </li>
</ol>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Attribute_selectors)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Attribute_selectors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Attribute_selectors)

## See also

- [attr](Web-CSS-Reference-Values-attr--68550c2d17.md)
- Selecting a single element: [Document.querySelector()](../web-api/Web-API-Document-querySelector--9e4e04059a.md), [DocumentFragment.querySelector()](../web-api/Web-API-DocumentFragment-querySelector--00dad8d065.md), or [Element.querySelector()](../web-api/Web-API-Element-querySelector--c6f3d1849d.md)
- Selecting all matching elements: [Document.querySelectorAll()](../web-api/Web-API-Document-querySelectorAll--02146c012d.md), [DocumentFragment.querySelectorAll()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/querySelectorAll), or [Element.querySelectorAll()](../web-api/Web-API-Element-querySelectorAll--5eda510524.md)
- [Case-insensitive attribute selector values](https://html.spec.whatwg.org/multipage/semantics-other.html#case-sensitivity-of-selectors) on WHATWG
