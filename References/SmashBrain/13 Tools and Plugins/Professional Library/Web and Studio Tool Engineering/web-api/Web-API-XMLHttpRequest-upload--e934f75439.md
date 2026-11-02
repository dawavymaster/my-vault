---
title: 'MDN — XMLHttpRequest: upload property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/upload
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b848ef6058fff1419ba747990b5e02f3f64709695b800c5d0f676046d509f812
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
---

# MDN — XMLHttpRequest: upload property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: open() method](Web-API-XMLHttpRequest-open--b9a270df80.md) · [XMLHttpRequest: send() method](Web-API-XMLHttpRequest-send--52f4080449.md) · [XMLHttpRequestEventTarget](Web-API-XMLHttpRequestEventTarget--47f5af75d7.md) · [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md) · [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/upload) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/upload/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/upload/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XMLHttpRequest.upload`

## Reference text

*[worker availability: see upstream page]*

The **`upload`** read-only property of the [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) interface returns an [XMLHttpRequestUpload](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestUpload) object that can be observed to monitor an upload's progress.

It is an opaque object, but because it's also an [XMLHttpRequestEventTarget](Web-API-XMLHttpRequestEventTarget--47f5af75d7.md), event listeners can be attached to track its process.

> [!NOTE]
> Attaching event listeners to this object prevents the request from being a "simple request" and will cause a preflight request to be issued if cross-origin; see [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md). Because of this, event listeners need to be registered before calling [send()](Web-API-XMLHttpRequest-send--52f4080449.md) or upload events won't be dispatched.

> [!NOTE]
> The spec also seems to indicate that event listeners should be attached after [open()](Web-API-XMLHttpRequest-open--b9a270df80.md). However, browsers are buggy on this matter, and often need the listeners to be registered _before_ [open()](Web-API-XMLHttpRequest-open--b9a270df80.md) to work.

The following events can be triggered on an upload object and used to monitor the upload:

<table class="no-markdown">
  <thead>
    <tr>
      <th>Event</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[loadstart](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/loadstart_event)</td>
      <td>The upload has begun.</td>
    </tr>
    <tr>
      <td>[progress](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/progress_event)</td>
      <td>
        Periodically delivered to indicate the amount of progress made so far.
      </td>
    </tr>
    <tr>
      <td>[abort](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/abort_event)</td>
      <td>The upload operation was aborted.</td>
    </tr>
    <tr>
      <td>[error](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/error_event)</td>
      <td>The upload failed due to an error.</td>
    </tr>
    <tr>
      <td>[load](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/load_event)</td>
      <td>The upload completed successfully.</td>
    </tr>
    <tr>
      <td>[timeout](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/timeout_event)</td>
      <td>
        The upload timed out because a reply did not arrive within the time
        interval specified by the
        [XMLHttpRequest.timeout](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/timeout).
      </td>
    </tr>
    <tr>
      <td>[loadend](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/loadend_event)</td>
      <td>
        The upload finished. This event does not differentiate between success
        or failure, and is sent at the end of the upload regardless of the
        outcome. Prior to this event, one of <code>load</code>,
        <code>error</code>, <code>abort</code>, or <code>timeout</code> will
        already have been delivered to indicate why the upload ended.
      </td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/upload)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/upload)

## See also

- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
- [XMLHttpRequestUpload](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestUpload)
