---
title: MDN — Define terms with HTML
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/Define_terms_with_HTML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 46a0c32c02578fe7d31fac5c4c964511303e9d716fc2582565067e43d41a60c9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 758
---

# MDN — Define terms with HTML

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [Advanced text features](../learn_web_development/Learn_web_development-Core-Structuring_content-Advanced_text_feat--db58b75a28.md) · [Emphasis and importance](../learn_web_development/Learn_web_development-Core-Structuring_content-Emphasis_and_impor--d7860bd222.md) · [Your first website](../learn_web_development/Learn_web_development-Getting_started-Your_first_website--6f77292e46.md) · [ARIA: aria-describedby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/Define_terms_with_HTML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/how_to/define_terms_with_html/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/how_to/define_terms_with_html/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

HTML provides several ways to convey description semantics, whether inline or as structured glossaries. In this article, we'll cover how to properly mark up keywords when you're defining them.

<table class="standard-table">
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        You need to be familiar with how to
        <a href="../learn_web_development/Learn_web_development-Getting_started-Your_first_website--6f77292e46.md"
          >create a basic HTML document</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>
        Learn how to introduce new keywords and how to build description lists.
      </td>
    </tr>
  </tbody>
</table>

When you need a term defined, you probably go straight to a dictionary or glossary. Dictionaries and glossaries _formally_ associate keywords with one or more descriptions, as in this case:

> - Blue (_Adjective_)
>   - : Of a color like the sky in a sunny day.
>     _"The clear blue sky"_

But we're constantly defining keywords informally, as here:

> **Firefox** is the web browser created by the Mozilla Foundation.

To deal with these use cases, [HTML](../glossary/Glossary-HTML--e5274ed210.md) provides [tags](https://developer.mozilla.org/en-US/docs/Glossary/tag) to mark descriptions and words described, so that your meaning gets across properly to your readers.

## How to mark informal description

In textbooks, the first time a keyword occurs, it's common to put the keyword in bold and define it right away.

We do that in HTML too, except HTML is not a visual medium and so we don't use bold. We use [dfn](Web-HTML-Reference-Elements-dfn--3affc09770.md), which is a special element just for marking the first occurrence of keywords. Note that `<dfn>` tags go around the _word to be defined,_ not the definition (the definition consists of the entire paragraph):

```html
<p><dfn>Firefox</dfn> is the web browser created by the Mozilla Foundation.</p>
```

> [!NOTE]
> Another use for bold is to emphasize content. Bold itself is a concept foreign to HTML, but there are [tags for indicating emphasis.](../learn_web_development/Learn_web_development-Core-Structuring_content-Emphasis_and_impor--d7860bd222.md)

### Special case: Abbreviations

It's best to [mark abbreviations specially](../learn_web_development/Learn_web_development-Core-Structuring_content-Advanced_text_feat--db58b75a28.md) with [abbr](Web-HTML-Reference-Elements-abbr--863df59912.md), so that screen readers read them appropriately and so that you can operate on all abbreviations uniformly. Just as with any new keyword, you should define your abbreviations the first time they occur.

```html
<p>
  <dfn><abbr>HTML</abbr> (hypertext markup language)</dfn>
  is a description language used to structure documents on the web.
</p>
```

> [!NOTE]
> The HTML spec does indeed [set aside the `title` attribute](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-abbr-element) for expanding the abbreviation. However, this is not an acceptable alternative for providing an inline expansion. The contents of `title` are completely hidden from your users, unless they're using a mouse and they happen to hover over the abbreviation. The spec duly [acknowledges this as well.](https://html.spec.whatwg.org/multipage/dom.html#attr-title)

### Improve accessibility

[dfn](Web-HTML-Reference-Elements-dfn--3affc09770.md) marks the keyword defined, and indicates that the current paragraph defines the keyword. In other words, there's an implicit relationship between the `<dfn>` element and its container. If you want a more formal relationship, or your definition consists of only one sentence rather than the whole paragraph, you can use the [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) attribute to associate a term more formally with its definition:

```html
<p>
  <span id="ff">
    <dfn aria-describedby="ff">Firefox</dfn>
    is the web browser created by the Mozilla Foundation.
  </span>
  You can download it at <a href="https://www.mozilla.org">mozilla.org</a>
</p>
```

Assistive technology can often use this attribute to find a text alternative to a given term. You can use `aria-describedby` on any tag enclosing a keyword to be defined (not just the `<dfn>` element). `aria-describedby` references the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of the element containing the description.

## How to build a description list

Description lists are just what they claim to be: a list of terms and their matching descriptions (e.g., definition lists, dictionary entries, FAQs, and key-value pairs).

> [!NOTE]
> Description lists are [not suitable for marking up dialog,](https://html.spec.whatwg.org/multipage/grouping-content.html#the-dl-element) because conversation does not directly describe the speakers. Here are [recommendations for marking up dialog](https://html.spec.whatwg.org/multipage/semantics-other.html#conversations).

The terms described go inside [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md) elements. The matching description follows immediately, contained within one or more [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) elements. Enclose the whole description list with a [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md) element.

### A simple example

Here's an example describing kinds of food and drink:

```html
<dl>
  <dt>jambalaya</dt>
  <dd>
    rice-based entree typically containing chicken, sausage, seafood, and spices
  </dd>

  <dt>sukiyaki</dt>
  <dd>
    Japanese specialty consisting of thinly sliced meat, vegetables, and
    noodles, cooked in sake and soy sauce
  </dd>

  <dt>chianti</dt>
  <dd>dry Italian red wine originating in Tuscany</dd>
</dl>
```

> [!NOTE]
> The basic pattern, as you can see, is to alternate `<dt>` terms with `<dd>` descriptions. If two or more terms occur in a row, the following description applies to all of them. If two or more descriptions occur in a row, they all apply to the last given term.

### Improving the visual output

Here's how a graphical browser displays the foregoing list:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/Define_terms_with_HTML)

If you want the keywords to stand out better, you could try bolding them. Remember, HTML is not a visual medium; we need [CSS](../glossary/Glossary-CSS--1deefa136a.md) for all visual effects. The CSS [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) property is what you need here:

```css
dt {
  font-weight: bold;
}
```

This produces the slightly more readable result below:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/Define_terms_with_HTML)

## Learn more

- [dfn](Web-HTML-Reference-Elements-dfn--3affc09770.md)
- [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md)
- [dt](Web-HTML-Reference-Elements-dt--1eb71083f2.md)
- [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md)
- [How to use the aria-describedby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)
