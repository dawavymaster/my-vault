---
title: 'MDN — ReadableStreamBYOBReader: cancel() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/cancel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4abf3e9be525fffe3fc956a996c1d206fb27279ac0794f95130fbb6e9e1eed8c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — ReadableStreamBYOBReader: cancel() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream: cancel() method](Web-API-ReadableStream-cancel--bd474c5ebc.md) · [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) · [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/cancel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreambyobreader/cancel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreambyobreader/cancel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ReadableStreamBYOBReader.cancel`

## Reference text

*[worker availability: see upstream page]*

The **`cancel()`** method of the [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the stream is canceled.
Calling this method signals a loss of interest in the stream by a consumer.

> [!NOTE]
> If the reader is active, the `cancel()` method behaves the same as that for the associated stream ([ReadableStream.cancel()](Web-API-ReadableStream-cancel--bd474c5ebc.md)).

## Syntax

```js-nolint
cancel()
cancel(reason)
```

### Parameters

- `reason` *[optional]*
  - : A human-readable reason for the cancellation. The underlying source may or may not use it.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), which fulfills with the value given in the `reason` parameter.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The source object is not a `ReadableStreamBYOBReader`, or the stream has no owner.

## Examples

This example code calls the `cancel()` method when a button is pressed, passing the string "user choice" as a reason.
The promise resolves when cancellation completes.

```js
button.addEventListener("click", () => {
  reader.cancel("user choice").then(() => console.log(`cancel complete`));
});
```

Note that this code can be seen running in the [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) example code (press the **Cancel stream** button).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/cancel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/cancel)

## See also

- [ReadableStreamBYOBReader()](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/ReadableStreamBYOBReader) constructor
- [Using readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
