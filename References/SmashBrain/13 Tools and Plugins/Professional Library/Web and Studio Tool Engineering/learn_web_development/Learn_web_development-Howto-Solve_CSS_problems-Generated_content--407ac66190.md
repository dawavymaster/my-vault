---
title: MDN — Use CSS generated content
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Generated_content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 287d73a4facee381a5249b9721522274c341d34b59c15b17b5e60a7cc65d564c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 357
---

# MDN — Use CSS generated content

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`@charset` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--charset--0f36d83046.md) · [`content` CSS property](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) · [`::after` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md) · [`::before` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md) · [`::marker` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--marker--63e857b3fa.md) · [`<li>` HTML list item element](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Generated_content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/generated_content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/generated_content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

This article describes some ways in which you can use CSS to add content when a document is displayed. You modify your stylesheet to add text content or images.

One of the important advantages of CSS is that it helps you to separate a document's style from its content. However, there are situations where it makes sense to specify certain content as part of the stylesheet, not as part of the document. You can specify text or image content within a stylesheet when that content is closely linked to the document's structure.

> [!NOTE]
> Content specified in a stylesheet does not become part of the DOM.

Specifying content in a stylesheet can cause complications. For example, you might have different language versions of your document that share a stylesheet. If you specify content in your stylesheet that requires translation, you have to put those parts of your stylesheet in different files and arrange for them to be linked with the appropriate language versions of your document.

This issue does not arise if the content you specify consists of symbols or images that apply in all languages and cultures.

## Examples

### Text content

CSS can insert text content before or after an element, or change the content of a list item marker (such as a bullet symbol or number) before a [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) or other element with [display: list-item;](https://developer.mozilla.org/en-US/docs/Web/CSS/display). To specify this, make a rule and add [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md), [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md), or [::marker](../web-css/Web-CSS-Reference-Selectors--marker--63e857b3fa.md) to the selector. In the declaration, specify the [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) property with the text content as its value.

#### HTML

```html
A text where I need to <span class="ref">something</span>
```

#### CSS

```css
.ref::before {
  font-weight: bold;
  color: navy;
  content: "Reference ";
}
```

#### Output

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Generated_content)

The character set of a stylesheet is UTF-8 by default, but it can also be specified in the link, in the stylesheet itself, or in other ways. For details, see the [@charset](../web-css/Web-CSS-Reference-At-rules--charset--0f36d83046.md) reference.

Individual characters can also be specified by an escape mechanism that uses backslash as the escape character. For example, "\265B" is the chess symbol for a black queen ♛.

### Image content

To add an image before or after an element, you can specify the URL of an image file in the value of the [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) property.

This rule adds a space and an icon after every link that has the class `glossary`:

#### HTML

```html
<a href="developer.mozilla.org" class="glossary">developer.mozilla.org</a>
```

#### CSS

```css
a.glossary::after {
  content: " " url("glossary-icon.gif");
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Generated_content)
