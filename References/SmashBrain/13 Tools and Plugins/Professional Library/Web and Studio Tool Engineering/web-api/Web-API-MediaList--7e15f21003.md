---
title: MDN — MediaList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c4109754aef42da74f02635bbc9236cb888be957f341b56e52cc3c490fff9dae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — MediaList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/medialist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/medialist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaList`

## Reference text

The **`MediaList`** interface represents the media queries of a stylesheet, e.g., those set using a [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element's `media` attribute.

> [!NOTE]
> `MediaList` is a live list; updating the list using properties or methods listed below will immediately update the behavior of the document.

## Instance properties

- [MediaList.mediaText](https://developer.mozilla.org/en-US/docs/Web/API/MediaList/mediaText)
  - : A [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) that returns a string representing the `MediaList` as text, and also allows you to set a new `MediaList`.
- [MediaList.length](https://developer.mozilla.org/en-US/docs/Web/API/MediaList/length) *[read-only]*
  - : Returns the number of media queries in the `MediaList`.

## Instance methods

- [MediaList.appendMedium()](https://developer.mozilla.org/en-US/docs/Web/API/MediaList/appendMedium)
  - : Adds a media query to the `MediaList`.
- [MediaList.deleteMedium()](https://developer.mozilla.org/en-US/docs/Web/API/MediaList/deleteMedium)
  - : Removes a media query from the `MediaList`.
- [MediaList.item()](https://developer.mozilla.org/en-US/docs/Web/API/MediaList/item)
  - : A getter that returns a string representing a media query as text, given the media query's index value inside the `MediaList`. This method can also be called using the bracket (`[]`) syntax.
- [MediaList.toString()](https://developer.mozilla.org/en-US/docs/Web/API/MediaList/toString)
  - : Returns a string representation of this media list in the same format as the object's [MediaList.mediaText](https://developer.mozilla.org/en-US/docs/Web/API/MediaList/mediaText) property.

## Examples

The following would log to the console a textual representation of the `MediaList` of the first stylesheet applied to the current document.

```js
const stylesheets = document.styleSheets;
let stylesheet = stylesheets[0];
console.log(stylesheet.media.mediaText);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaList)
