---
title: 'MDN — Response: body property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/body
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5125c4965ce88c5a5c07e1fdcfdd692297ef8718fff8b6801dca20cc43761d4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 253
---

# MDN — Response: body property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: getReader() method](Web-API-ReadableStream-getReader--e576c6161e.md) · [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) · [Response](Web-API-Response--3be930f95e.md) · [Response: Response() constructor](Web-API-Response-Response--9d25c8b52d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/body) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/body/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/body/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Response.body`

## Reference text

*[worker availability: see upstream page]*

The **`body`** read-only property of the [Response](Web-API-Response--3be930f95e.md) interface is a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of the body contents.

## Value

A [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md), or else [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) for any `Response` object [constructed](Web-API-Response-Response--9d25c8b52d.md) with a null [`body`](Web-API-Response-Response--9d25c8b52d.md) property, or for any actual [HTTP response](../web-http/Web-HTTP-Guides-Messages--c4b55980c7.md) that has no [body](../web-http/Web-HTTP-Guides-Messages--c4b55980c7.md).

The stream is a [readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md), which supports zero-copy reading using a [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md).

> [!NOTE]
> Current browsers don't actually conform to the spec requirement to set the `body` property to `null` for responses with no body (for example, responses to [`HEAD`](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) requests, or [`204 No Content`](../web-http/Web-HTTP-Reference-Status-204--6772c75135.md) responses).

## Examples

### Copying an image

In our [simple stream pump](https://mdn.github.io/dom-examples/streams/simple-pump/) example we fetch an image,
expose the response's stream using `response.body`, create a reader using [ReadableStream.getReader()](Web-API-ReadableStream-getReader--e576c6161e.md),
then enqueue that stream's chunks into a second, custom readable stream — effectively creating an identical copy of the image.

```js
const image = document.getElementById("target");

// Fetch the original image
fetch("./tortoise.png")
  // Retrieve its body as ReadableStream
  .then((response) => response.body)
  .then((body) => {
    const reader = body.getReader();

    return new ReadableStream({
      start(controller) {
        return pump();

        function pump() {
          return reader.read().then(({ done, value }) => {
            // When no more data needs to be consumed, close the stream
            if (done) {
              controller.close();
              return;
            }

            // Enqueue the next data chunk into our target stream
            controller.enqueue(value);
            return pump();
          });
        }
      },
    });
  })
  .then((stream) => new Response(stream))
  .then((response) => response.blob())
  .then((blob) => URL.createObjectURL(blob))
  .then((url) => console.log((image.src = url)))
  .catch((err) => console.error(err));
```

### Creating a BYOB reader

In this example we construct a [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) from the body using [ReadableStream.getReader({mode: 'byob'})](Web-API-ReadableStream-getReader--e576c6161e.md). We can then use this reader to implement zero copy transfer of the response data.

```js
async function getProducts(url) {
  const response = await fetch(url);
  const reader = response.body.getReader({ mode: "byob" });
  // read the response
}

getProducts(
  "https://mdn.github.io/learning-area/javascript/apis/fetching-data/can-store/products.json",
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/body)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/body)

## See also

- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
- [Streams API](Web-API-Streams_API--78e05f2d60.md)
- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
