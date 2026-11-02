---
title: MDN — `itemref` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/itemref
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de16ba79754dc9f4d1852d1ea11f7b2ee14dd07a93f9899eee24402d43e72d5c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — `itemref` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) · [`itemid` HTML global attribute](Web-HTML-Reference-Global_attributes-itemid--4afab28e78.md) · [`itemprop` HTML global attribute](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md) · [`itemscope` HTML global attribute](Web-HTML-Reference-Global_attributes-itemscope--03ae6e986c.md) · [`itemtype` HTML global attribute](Web-HTML-Reference-Global_attributes-itemtype--07e82adc67.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/itemref) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/itemref/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/itemref/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- spec-urls: `https://html.spec.whatwg.org/multipage/microdata.html#attr-itemref`

## Reference text

Properties that are not descendants of an element with the [`itemscope`](Web-HTML-Reference-Global_attributes-itemscope--03ae6e986c.md) attribute can be associated with an item using the [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) **`itemref`**.

`itemref` provides a list of element IDs (not `itemid`s) elsewhere in the document, with additional properties

The `itemref` attribute can only be specified on elements that have an `itemscope` attribute specified.

> [!NOTE]
> The `itemref` attribute is not part of the microdata data model. It is merely a syntactic construct to aid authors in adding annotations to pages where the data to be annotated does not follow a convenient tree structure. For example, it allows authors to mark up data in a table so that each column defines a separate item while keeping the properties in the cells.

## Examples

### Representing structured data for a band

This example uses microdata attributes to represent the following structured data (in [JSON-LD](https://json-ld.org/) format):

```json
{
  "@id": "amanda",
  "name": "Amanda",
  "band": {
    "@id": "b",
    "name": "Jazz Band",
    "size": 12
  }
}
```

#### HTML

```html
<div itemscope id="amanda" itemref="a b"></div>
<p id="a">Name: <span itemprop="name">Amanda</span></p>
<div id="b" itemprop="band" itemscope itemref="c"></div>
<div id="c">
  <p>Band: <span itemprop="name">Jazz Band</span></p>
  <p>Size: <span itemprop="size">12</span> players</p>
</div>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/itemref)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/itemref)

## See also

- [Other different global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md)
- Other microdata related global attributes:
  - [`itemid`](Web-HTML-Reference-Global_attributes-itemid--4afab28e78.md)
  - [`itemprop`](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md)
  - [`itemscope`](Web-HTML-Reference-Global_attributes-itemscope--03ae6e986c.md)
  - [`itemtype`](Web-HTML-Reference-Global_attributes-itemtype--07e82adc67.md)
