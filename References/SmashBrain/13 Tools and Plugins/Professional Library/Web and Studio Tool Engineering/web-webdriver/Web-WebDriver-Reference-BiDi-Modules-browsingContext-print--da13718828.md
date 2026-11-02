---
title: MDN — `browsingContext.print` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/print
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f7ffd15c36b9aaf0a15dee9bbc1ca5a31efbe38937254424d1aae1f49a99a37b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 947
---

# MDN — `browsingContext.print` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.captureScreenshot` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-captureScree--256491e0a3.md) · [`browsingContext.getTree` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/print) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/print/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/print/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browsingContext.print`

## Reference text

The `browsingContext.print` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module creates a paginated representation of a document in a [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) as a PDF and returns it as a [Base64](../glossary/Glossary-Base64--04edb03913.md)-encoded string.

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "browsingContext.print",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f"
  }
}

/* With required and optional parameters */
{
  "method": "browsingContext.print",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "background": true,
    "margin": {
      "top": 2.0,
      "bottom": 2.0,
      "left": 2.0,
      "right": 2.0
    },
    "orientation": "landscape",
    "page": {
      "width": 21.0,
      "height": 29.7
    },
    "pageRanges": ["1-3"],
    "scale": 1.5,
    "shrinkToFit": false
  }
}
```

### Parameters

The `params` field contains:

- `background` *[optional]*
  - : A boolean that indicates whether background colors and images are included in the resulting PDF.
    - `false`: Background colors and images are omitted from the resulting PDF. This is the default.
    - `true`: Background colors and images are included in the resulting PDF.
- `context`
  - : A string that contains the ID of the context that has the document to print.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
- `margin` *[optional]*
  - : An object that specifies the page margins in centimeters. It can contain the following fields:
    - `bottom` *[optional]*
      - : A non-negative number that specifies the bottom margin. The default is `1.0`.
    - `left` *[optional]*
      - : A non-negative number that specifies the left margin. The default is `1.0`.
    - `right` *[optional]*
      - : A non-negative number that specifies the right margin. The default is `1.0`.
    - `top` *[optional]*
      - : A non-negative number that specifies the top margin. The default is `1.0`.
- `orientation` *[optional]*
  - : A string that specifies the page orientation.
    It can take one of the following values:
    - `"landscape"`: The page is printed in landscape orientation.
    - `"portrait"`: The page is printed in portrait orientation. This is the default.
- `page` *[optional]*
  - : An object that specifies the page size in centimeters.
    It can contain the following fields:
    - `height` *[optional]*
      - : A number that specifies the page height.
        The value must be greater than or equal to `0.0352` (1 point).
        The default is `27.94`.
    - `width` *[optional]*
      - : A number that specifies the page width.
        The value must be greater than or equal to `0.0352` (1 point).
        The default is `21.59`.
- `pageRanges` *[optional]*
  - : An array of numbers and strings, each specifying pages to include in the resulting PDF.
    Each array item is one of the following:
    - A number that selects a single page, counting the first page as page 1.
    - A string that selects a range, such as `"2-4"`.
      Either bound in the range can be omitted.
      Omitting the lower bound, as in `"-3"`, means pages 1 through 3.
      Omitting the upper bound, as in `"5-"`, means page 5 through the last page.

    If `pageRanges` is not specified, all pages are included in the resulting PDF.
- `scale` *[optional]*
  - : A number that specifies the zoom factor to apply to the page content.
    The value must be between `0.1` and `2.0`.
    The default is `1.0`.
- `shrinkToFit` *[optional]*
  - : A boolean that indicates whether the page content is resized to fit the page width.
    - `true`: The content is resized to match the page width, overriding any page width specified by the document's CSS. This is the default.
    - `false`: The content is not resized; any page width specified by the document's own CSS is used instead.

### Return value

The `result` object in the response contains the following fields:

- `data`
  - : A string that contains the Base64-encoded PDF data.

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : Thrown in any of the following cases:
    - A required parameter is missing or has an invalid type.
    - An array item in `pageRanges` is not a valid page number or range.
    - A range in `pageRanges` has a lower bound greater than its upper bound.
- `no such frame`
  - : No context with the given `context` ID is found.
- `unsupported operation`
  - : The browser cannot generate a paginated representation of the context.

## Description

The `page`, `margin`, `scale`, and `shrinkToFit` parameters control how the document's content is laid out on each printed page.

The `orientation` parameter is applied on top of these.
Setting `orientation` to `"landscape"` swaps dimensions of the `page` rather than rotating the page as a whole.
In landscape, the width of the printed page uses the `height` value of the page, and its height uses the `width` value.

For reference, the default `page` size is `21.59` by `27.94` centimeters (US Letter size, 8.5 by 11 inches).
In portrait, this prints as 21.59 cm wide and 27.94 cm tall.
In landscape, it prints as 27.94 cm wide and 21.59 cm tall.

## Examples

### Printing with default settings

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message to print a context's document using every parameter's default: a 21.59 by 27.94 centimeter (US Letter) page in portrait orientation, no background graphics, 1 cm margins on all sides, a scale of 1.0, and content resized to fit the page width:

```json
{
  "id": 1,
  "method": "browsingContext.print",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f"
  }
}
```

The browser responds with the Base64-encoded PDF data:

```json-nolint
{
  "id": 1,
  "type": "success",
  "result": {
    "data": "JVBERi0xLjQKJcOkw7zDtsOfCjIgMCBvYmoKPDwvTGVuZ3RoIDMgMCBSL0ZpbHRlci..."
  }
}
```

### Printing specific pages and ranges in landscape

Using the same connection and session as in the first example, send the following message to print page 1, pages 3 through 5, and page 8, in landscape orientation, with background graphics included:

```json
{
  "id": 2,
  "method": "browsingContext.print",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "orientation": "landscape",
    "background": true,
    "pageRanges": ["1", "3-5", "8"]
  }
}
```

The browser responds with the Base64-encoded PDF data:

```json-nolint
{
  "id": 2,
  "type": "success",
  "result": {
    "data": "JVBERi0xLjQKJcOkw7zDtsOfCjIgMCBvYmoKPDwvTGVuZ3RoIDQgMCBSL0ZpbHRlci..."
  }
}
```

### Printing on A4 paper with custom margins

Using the same connection and session as in the first example, send the following message to print on A4 paper (21.0 cm x 29.7 cm) with 2 cm margins on all sides:

```json
{
  "id": 3,
  "method": "browsingContext.print",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "page": {
      "width": 21.0,
      "height": 29.7
    },
    "margin": {
      "top": 2.0,
      "bottom": 2.0,
      "left": 2.0,
      "right": 2.0
    }
  }
}
```

The browser responds with the Base64-encoded PDF data:

```json-nolint
{
  "id": 3,
  "type": "success",
  "result": {
    "data": "JVBERi0xLjQKJcOkw7zDtsOfCjIgMCBvYmoKPDwvTGVuZ3RoIDUgMCBSL0ZpbHRlci..."
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/print)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/print)

## See also

- [`browsingContext.captureScreenshot`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-captureScree--256491e0a3.md) command
- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) command
