---
title: MDN — URI fragment
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Fragment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f857811c6746b7e0fc64e0b3d1b8fd0b5d3a13ed212426370461d99285ef0d59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 355
---

# MDN — URI fragment

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`id` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) · [URIs](Web-URI--bf798014c0.md) · [Media fragments](Web-URI-Reference-Fragment-Media_fragments--cb21b3e913.md) · [Text fragments](Web-URI-Reference-Fragment-Text_fragments--ca49874335.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Fragment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/fragment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/fragment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `uri-component`
- spec-urls: `https://www.rfc-editor.org/info/rfc3986/#section-3.5`

## Reference text

The **fragment** of a URI is the last part of the URI, starting with the `#` character. It is used to identify a specific part of the resource, such as a section of a document or a position in a video. The fragment is not sent to the server when the URI is requested; it is processed by the client (e.g., the browser) after the resource is retrieved.

## Syntax

```url
#fragment
```

- `fragment`
  - : A sequence of any characters.
    The exact format of the fragment is defined by the resource itself.

## Description

Consider the following URL:

```url
http://www.example.com:80/path/to/myfile.html?key1=value1&key2=value2#SomewhereInTheDocument
```

`#SomewhereInTheDocument` is the _fragment_ of the URL, which is an anchor to another part of the resource itself. An anchor represents a sort of "bookmark" inside the resource, giving the browser the directions to show the content located at that spot. In an HTML document, for example, the browser will scroll to the point where the anchor is defined. It can be the [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute of an element, and the browser will scroll to that element.
In a video or audio document, it can be a [media fragment](Web-URI-Reference-Fragment-Media_fragments--cb21b3e913.md) in the form of `#t=...`, which makes the video or audio start playing from that time.

There's a special [text fragment](Web-URI-Reference-Fragment-Text_fragments--ca49874335.md) feature that allows you to link to a specific part of a web page identified by its text content.

## Examples

- `#syntax`
  - : The browser will scroll to the element with the `id="syntax"` in the document (which, for this page, is the [Syntax](#syntax) heading).
- `#:~:text=fragment`
  - : The browser will highlight the text [`fragment`](#:~:text=fragment) in the document; see [Text fragments](Web-URI-Reference-Fragment-Text_fragments--ca49874335.md) for more details.
- `#t=10,20`
  - : The video or audio will start playing from the 10th second; see [Media fragments](Web-URI-Reference-Fragment-Media_fragments--cb21b3e913.md) for more details.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Fragment)

## See also

- [URIs](Web-URI--bf798014c0.md)
- [Text fragments](Web-URI-Reference-Fragment-Text_fragments--ca49874335.md)
- [Media fragments](Web-URI-Reference-Fragment-Media_fragments--cb21b3e913.md)
