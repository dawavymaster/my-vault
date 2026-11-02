---
title: MDN — Using WebSocketStream to write a client
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API/Using_WebSocketStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1448efeb386a25f7a9db1c59d8fb5c148185cd6e35901d86e3b6f19223ad5be0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 933
---

# MDN — Using WebSocketStream to write a client

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [CloseEvent: code property](Web-API-CloseEvent-code--e70ad92f37.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: getReader() method](Web-API-ReadableStream-getReader--e576c6161e.md) · [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) · [ReadableStreamDefaultReader: read() method](Web-API-ReadableStreamDefaultReader-read--3d3dd8da97.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API/Using_WebSocketStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websockets_api/using_websocketstream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websockets_api/using_websocketstream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API/Using_WebSocketStream)

The [WebSocketStream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream) API is a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based alternative to [WebSocket](Web-API-WebSocket--6fd54fcb38.md) for creating and using client-side WebSocket connections. `WebSocketStream` uses the [Streams API](Web-API-Streams_API--78e05f2d60.md) to handle receiving and sending messages, meaning that socket connections can take advantage of stream [backpressure](Web-API-Streams_API-Concepts--1cad36b13f.md) automatically (no additional action required by the developer), regulating the speed of reading or writing to avoid bottlenecks in the application.

This article explains how to use the [WebSocketStream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream) API to create a WebSocket client.

## Feature detection

To check whether the `WebSocketStream` API is supported, you can use the following:

```js
if ("WebSocketStream" in self) {
  // WebSocketStream is supported
}
```

## Creating a WebSocketStream object

To create a WebSocket client, you first need to create a new `WebSocketStream` instance using the [WebSocketStream()](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream/WebSocketStream) constructor. In its simplest form, it takes the URL of the WebSocket server as an argument:

```js
const wss = new WebSocketStream("wss://example.com/wss");
```

It can also take an `options` object containing custom protocols and/or an [AbortSignal](Web-API-AbortSignal--c81bb27051.md). The `AbortSignal` can be used to abort the connection attempt before the [handshake](Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md) has completed (that is, before the [opened](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream/opened) promise resolves). It is typically used to implement a connection timeout. For example, the following code will time out if the handshake takes more than 5 seconds to complete:

```js
const controller = new AbortController();
const queueWSS = new WebSocketStream("wss://example.com/queue", {
  protocols: ["amqp", "mqtt"],
  signal: AbortSignal.timeout(5000),
});
```

## Sending and receiving data

The `WebSocketStream` instance has an [opened](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream/opened) property — this returns a promise that fulfills with an object containing a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) and a [WritableStream](Web-API-WritableStream--fdacad6a88.md) instance once the WebSocket connection is opened successfully:

```js
const { readable, writable } = await wss.opened;
```

Calling [getReader()](Web-API-ReadableStream-getReader--e576c6161e.md) and [getWriter()](Web-API-WritableStream-getWriter--b7955b8742.md) on these objects provides us with a [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) and a [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md) respectively, which can be used to read from and write to the socket connection:

```js
const reader = readable.getReader();
const writer = writable.getWriter();
```

To write data to the socket, you can use [WritableStreamDefaultWriter.write()](Web-API-WritableStreamDefaultWriter-write--18da2cf30c.md):

```js
writer.write("My message");
```

To read data from the socket, you can continuously call [ReadableStreamDefaultReader.read()](Web-API-ReadableStreamDefaultReader-read--3d3dd8da97.md) until the stream has finished, which is indicated by `done` being `true`:

```js
while (true) {
  const { value, done } = await reader.read();
  if (done) {
    break;
  }

  // Process value in some way
}
```

The browser automatically controls the rate at which the client receives and sends data by applying backpressure when needed. If data is arriving faster than the client can `read()` it, the underlying Streams API exerts backpressure on the server. In addition, `write()` operations will only proceed if it is safe to do so.

## Closing the connection

To close a connection, call the [WebSocketStream.close()](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream/close) method, optionally passing a [closing code](Web-API-CloseEvent-code--e70ad92f37.md) and reason:

```js
wss.close({
  closeCode: 4000,
  reason: "Night draws to a close",
});
```

> [!NOTE]
> Depending on the server setup and status code you use, the server may choose to ignore a custom code in favor of a valid code that is correct for the closing reason.

Closing the underlying [WritableStream](Web-API-WritableStream--fdacad6a88.md) or [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md) also closes the connection.

To handle connection closure, wait for the [closed](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream/closed) promise to resolve:

```js
const { closeCode, reason } = await wss.closed;
```

## A complete sample client

To demonstrate basic usage of `WebSocketStream`, we've created a sample client. You can see the [full listing](#full_listing) at the bottom of the article, and follow along with the explanation below.

> [!NOTE]
> To get the example working, you'll also need a server component. We wrote our client to work along with the Deno server explained in [Writing a WebSocket server in JavaScript (Deno)](Web-API-WebSockets_API-Writing_a_WebSocket_server_in_JavaScript_D--a9a2be9814.md), but any compatible server will do.

The HTML for the demo is as follows. It includes informational [`<h2>`](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) and [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements, a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) to close the WebSocket connection that is initially disabled, and a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) for us to write output messages into.

```html
<h2>WebSocketStream Test</h2>
<p>Sends a ping every five seconds</p>
<button id="close" disabled>Close socket connection</button>
<div id="output"></div>
```

Now on to the JavaScript. First we grab references to the output `<div>` and the close `<button>`, and define a utility function that writes messages to the `<div>`:

```js
const output = document.querySelector("#output");
const closeBtn = document.querySelector("#close");

function writeToScreen(message) {
  const pElem = document.createElement("p");
  pElem.textContent = message;
  output.appendChild(pElem);
}
```

Next, we create an `if...else` structure to feature detect `WebSocketStream` and output an informative message on non-supporting browsers:

```js
if (!("WebSocketStream" in self)) {
  writeToScreen("Your browser does not support WebSocketStream");
} else {
  // supporting code path
}
```

In the supporting code path, we begin by defining a variable containing the WebSocket server URL, and constructing a new `WebSocketServer` instance:

```js
const wsURL = "ws://127.0.0.1/";
const wss = new WebSocketStream(wsURL);
```

> [!NOTE]
> Best practice is to use secure WebSockets (`wss://`) in production apps. However, in this demo we are connecting to localhost, therefore we need to use the non-secure WebSocket protocol (`ws://`) for the example to work.

The main bulk of our code is contained within the `start()` function, which we define and then immediately invoke. We await the [opened](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream/opened) promise, then after it fulfills write a message to let the reader know the connection is successful and create [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) and [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md) instances from the returned `readable` and `writable` properties.

Next, we create a `start()` function that sends "ping" messages to the server and receives "pong" messages back, and invoke it. In the function body we await the `wss.opened` promise and create a reader and writer from its fulfillment values. Once the socket is open, we communicate that to the user and enable the close button. Next, we `write()` a `"ping"` value to the socket and communicate that to the user. At this point, the server will respond with a `"pong"` message. We await the `read()` of the response, communicate it to the user, then write another `"ping"` to the server after a timeout of 5 seconds. This continues the `"ping"`/`"pong"` loop indefinitely.

```js
async function start() {
  const { readable, writable } = await wss.opened;
  writeToScreen("CONNECTED");
  closeBtn.disabled = false;
  const reader = readable.getReader();
  const writer = writable.getWriter();

  writer.write("ping");
  writeToScreen("SENT: ping");

  while (true) {
    const { value, done } = await reader.read();
    writeToScreen(`RECEIVED: ${value}`);
    if (done) {
      break;
    }

    setTimeout(async () => {
      try {
        await writer.write("ping");
        writeToScreen("SENT: ping");
      } catch (e) {
        writeToScreen(`Error writing to socket: ${e.message}`);
      }
    }, 5000);
  }
}

start();
```

> [!NOTE]
> The [setTimeout()](Web-API-Window-setTimeout--cb825d9220.md) function wraps the `write()` call in a [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) block to handle any errors that can arise if the application tries to write to the stream after it has been closed.

We now include a promise-style code section to inform the user of the code and reason if the WebSocket connection is closed, as signaled by the [closed](https://developer.mozilla.org/en-US/docs/Web/API/WebSocketStream/closed) promise fulfilling:

```js
wss.closed.then((result) => {
  writeToScreen(
    `DISCONNECTED: code ${result.closeCode}, message "${result.reason}"`,
  );
  console.log("Socket closed", result.closeCode, result.reason);
});
```

Finally, we add an event listener to the close button that closes the connection using the `close()` method, with a code and custom reason. The function also disables the close button — we don't want users to press it once the connection is already closed.

```js
closeBtn.addEventListener("click", () => {
  wss.close({
    closeCode: 1000,
    reason: "That's all folks",
  });

  closeBtn.disabled = true;
});
```

### Full listing

```js
const output = document.querySelector("#output");
const closeBtn = document.querySelector("#close");

function writeToScreen(message) {
  const pElem = document.createElement("p");
  pElem.textContent = message;
  output.appendChild(pElem);
}

if (!("WebSocketStream" in self)) {
  writeToScreen("Your browser does not support WebSocketStream");
} else {
  const wsURL = "ws://127.0.0.1/";
  const wss = new WebSocketStream(wsURL);

  console.log(wss.url);

  async function start() {
    const { readable, writable, extensions, protocol } = await wss.opened;
    writeToScreen("CONNECTED");
    closeBtn.disabled = false;
    const reader = readable.getReader();
    const writer = writable.getWriter();

    writer.write("ping");
    writeToScreen("SENT: ping");

    while (true) {
      const { value, done } = await reader.read();
      writeToScreen(`RECEIVED: ${value}`);
      if (done) {
        break;
      }

      setTimeout(() => {
        writer.write("ping");
        writeToScreen("SENT: ping");
      }, 5000);
    }
  }

  start();

  wss.closed.then((result) => {
    writeToScreen(
      `DISCONNECTED: code ${result.closeCode}, message "${result.reason}"`,
    );
    console.log("Socket closed", result.closeCode, result.reason);
  });

  closeBtn.addEventListener("click", () => {
    wss.close({
      closeCode: 1000,
      reason: "That's all folks",
    });

    closeBtn.disabled = true;
  });
}
```
