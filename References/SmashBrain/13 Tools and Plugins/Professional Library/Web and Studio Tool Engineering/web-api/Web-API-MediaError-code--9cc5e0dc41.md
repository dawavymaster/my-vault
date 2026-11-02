---
title: 'MDN — MediaError: code property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaError/code
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 47880617cb02aa2c1b9fe5ad08ddffd1a2ab48fb58cf66cab5e0ab2e2260bb6c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — MediaError: code property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaError](Web-API-MediaError--97da2be093.md) · [MediaError: message property](Web-API-MediaError-message--ebd86674e1.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaError/code) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaerror/code/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaerror/code/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaError.code`

## Reference text

The read-only property **`MediaError.code`** returns a numeric
value which represents the kind of error that occurred on a media element. To get a text
string with specific diagnostic information, see [MediaError.message](Web-API-MediaError-message--ebd86674e1.md).

## Value

A numeric value indicating the general type of error which occurred. The possible
values are described below, in [Media error code constants](#media_error_code_constants).

### Media error code constants

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Name</th>
      <th scope="col">Value</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>MEDIA_ERR_ABORTED</code></td>
      <td><code>1</code></td>
      <td>
        The fetching of the associated resource was aborted by the user's
        request.
      </td>
    </tr>
    <tr>
      <td><code>MEDIA_ERR_NETWORK</code></td>
      <td><code>2</code></td>
      <td>
        Some kind of network error occurred which prevented the media from being
        successfully fetched, despite having previously been available.
      </td>
    </tr>
    <tr>
      <td><code>MEDIA_ERR_DECODE</code></td>
      <td><code>3</code></td>
      <td>
        Despite having previously been determined to be usable, an error
        occurred while trying to decode the media resource, resulting in an
        error.
      </td>
    </tr>
    <tr>
      <td><code>MEDIA_ERR_SRC_NOT_SUPPORTED</code></td>
      <td><code>4</code></td>
      <td>
        The associated resource or media provider object (such as a
        [MediaStream](Web-API-MediaStream--61019d13ad.md)) has been found to be unsuitable.
      </td>
    </tr>
  </tbody>
</table>

## Examples

This example creates a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, establishes an error handler
for it, and then sets the element's [`src`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) attribute to the
video resource to present in the element. The error handler outputs a message

```js
const obj = document.createElement("video");
obj.onerror = () => {
  console.error(`Error with media: ${obj.error.code}`);
};
obj.src = "https://example.com/blahblah.mp4";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaError/code)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaError/code)

## See also

- [MediaError](Web-API-MediaError--97da2be093.md): Interface used to define the `MediaError.code` property
