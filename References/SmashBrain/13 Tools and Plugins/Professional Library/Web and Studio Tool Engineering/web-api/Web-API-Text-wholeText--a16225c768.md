---
title: 'MDN — Text: wholeText property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Text/wholeText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92e17640ccec92f0600c95b327124226f1ca3548d3b36e756dc937bdc302a3aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — Text: wholeText property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Text](Web-API-Text--2792566aeb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Text/wholeText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/text/wholetext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/text/wholetext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Text.wholeText`

## Reference text

The read-only **`wholeText`** property of the [Text](Web-API-Text--2792566aeb.md) interface
returns the full text of all [Text](Web-API-Text--2792566aeb.md) nodes logically adjacent to the node.
The text is concatenated in document order.
This allows specifying any text node and obtaining all adjacent text as a single string.

> [!NOTE]
> This is similar to calling [Node.normalize()](https://developer.mozilla.org/en-US/docs/Web/API/Node/normalize) followed by reading the text value,
> but without modifying the tree.

## Value

A string with the concatenated text.

## Example

Suppose you have the following simple paragraph within your webpage:

```html
<p>
  Through-hiking is great!
  <strong>No insipid election coverage!</strong> However,
  <a href="https://en.wikipedia.org/wiki/Absentee_ballot">casting a ballot</a>
  is tricky.
</p>
```

You decide you don't like the middle sentence, so you remove it:

```js
const paragraph = document.querySelector("p"); // Reads the paragraph
paragraph.removeChild(paragraph.childNodes[1]); // Delete the strong element
```

Now you end up with _"Through-hiking is great! However, casting a ballot is tricky."_, with two nodes before the hyperlink:

1. A [Text](Web-API-Text--2792566aeb.md) containing the string `"Through-hiking is great!"`
2. A second `Text` node containing the string `" However, "`

To get those two nodes at once, you would call `paragraph.childNodes[0].wholeText`:

```js
console.log(`'${paragraph.childNodes[0].wholeText}'`); // 'Through-hiking is great!   However, '
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Text/wholeText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Text/wholeText)

## See also

- The [Text](Web-API-Text--2792566aeb.md) interface it belongs to.
