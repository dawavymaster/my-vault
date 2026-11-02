---
title: MDN — `itemid` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/itemid
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e3bb5e025f193d4b45866ff627ee41b48993e6fbbeb5d8c14b8538a83821385
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 304
---

# MDN — `itemid` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) · [`itemprop` HTML global attribute](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md) · [`itemref` HTML global attribute](Web-HTML-Reference-Global_attributes-itemref--b78238d109.md) · [`itemscope` HTML global attribute](Web-HTML-Reference-Global_attributes-itemscope--03ae6e986c.md) · [`itemtype` HTML global attribute](Web-HTML-Reference-Global_attributes-itemtype--07e82adc67.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/itemid) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/itemid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/itemid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- spec-urls: `https://html.spec.whatwg.org/multipage/microdata.html#attr-itemid`

## Reference text

The **`itemid`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) provides microdata in the form of a unique, global identifier of an item.

An `itemid` attribute can only be specified for an element that has both [`itemscope`](Web-HTML-Reference-Global_attributes-itemscope--03ae6e986c.md) and [`itemtype`](Web-HTML-Reference-Global_attributes-itemtype--07e82adc67.md) attributes. Also, `itemid` can only be specified on elements that possess an `itemscope` attribute whose corresponding `itemtype` refers to or defines a vocabulary that supports global identifiers.

The exact meaning of an `itemtype`'s global identifier is provided by the definition of that identifier within the specified vocabulary. The vocabulary defines whether several items with the same global identifier can coexist and, if so, how items with the same identifier are handled.

> [!NOTE]
> The [WHATWG](https://developer.mozilla.org/en-US/docs/Glossary/WHATWG) definition specifies that an `itemid` must be a [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL). However, the following example correctly illustrates that a [URN](https://developer.mozilla.org/en-US/docs/Glossary/URN) may also be used. This inconsistency may reflect the incomplete nature of the Microdata specification.

## Examples

### Representing structured data for a book

This example uses microdata attributes to represent the following structured data:

<table class="standard-table">
  <tbody>
    <tr>
      <td rowspan="4">itemscope</td>
      <td>itemtype: itemid</td>
      <td colspan="2">https://schema.org/Book: urn:isbn:0-374-22848-5</td>
    </tr>
    <tr>
      <td>itemprop</td>
      <td>title</td>
      <td>Owls of the Eastern Ice</td>
    </tr>
    <tr>
      <td>itemprop</td>
      <td>author</td>
      <td>Jonathan C Slaght</td>
    </tr>
    <tr>
      <td>itemprop</td>
      <td>datePublished</td>
      <td>2020-08-04</td>
    </tr>
  </tbody>
</table>

#### HTML

```html
<dl
  itemscope
  itemtype="https://schema.org/Book"
  itemid="urn:isbn:0-374-22848-5<">
  <dt>Title</dt>
  <dd itemprop="title">Owls of the Eastern Ice</dd>
  <dt>Author</dt>
  <dd itemprop="author">Jonathan C Slaght</dd>
  <dt>Publication date</dt>
  <dd>
    <time itemprop="datePublished" datetime="2020-08-04">August 4 2020</time>
  </dd>
</dl>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/itemid)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/itemid)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).
- Other microdata related global attributes:
  - [`itemprop`](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md)
  - [`itemref`](Web-HTML-Reference-Global_attributes-itemref--b78238d109.md)
  - [`itemscope`](Web-HTML-Reference-Global_attributes-itemscope--03ae6e986c.md)
  - [`itemtype`](Web-HTML-Reference-Global_attributes-itemtype--07e82adc67.md)
