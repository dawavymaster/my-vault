---
title: MDN — Create a WebDriver BiDi connection
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/How_to/Create_BiDi_connection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: edc5f710dded846ac65bd38520d619f2710c6745e5a24b5e7c0d8d0e104a9ea8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 405
---

# MDN — Create a WebDriver BiDi connection

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebSocket API (WebSockets)](../web-api/Web-API-WebSockets_API--04504fba31.md) · [WebDriver BiDi reference](Web-WebDriver-Reference-BiDi--a4f4f2451e.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`session.new` command](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/How_to/Create_BiDi_connection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/how_to/create_bidi_connection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/how_to/create_bidi_connection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

The client and the browser communicate using the WebDriver BiDi protocol over a WebSocket connection. There are two ways a client can establish this connection.

In one method, when creating a classic WebDriver session, the WebDriver client sets the [`webSocketUrl`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Capabilities/webSocketUrl) capability to `true` to request BiDi to be enabled; the client then starts the browser with the WebSocket port open.

In the other method, the WebDriver client starts the browser from the command line by passing the required flag and the desired port. This method works with Firefox directly; however, Chromium-based browsers require the additional Chromium BiDi wrapper package. The sections in this article walk you through this method using Firefox.

## Launching the browser

To use WebDriver BiDi, you need to enable it in the browser by launching it with the `--remote-debugging-port` flag. The browser then listens for incoming WebSocket connections on the specified port. Port `9222` is a conventional default for browser debugging, but you can use any available port, or specify `0` to let the system assign a free port automatically.

```bash
firefox --remote-debugging-port 9222
```

On macOS, `firefox` may not be in your PATH. In that case, use the full path instead:

```bash
/Applications/Firefox.app/Contents/MacOS/firefox --remote-debugging-port 9222
```

## Getting the WebSocket URL

Firefox exposes the BiDi WebSocket directly at:

```plain
ws://127.0.0.1:PORT/session
```

For example, if you launched Firefox with `--remote-debugging-port 9222`, the URL is `ws://127.0.0.1:9222/session`. If you specified port `0`, check the `stderr` output for a message like `WebDriver BiDi listening on ws://127.0.0.1:46249` to find the assigned port.

> [!NOTE]
> Firefox uses `127.0.0.1` rather than `localhost` for the BiDi WebSocket endpoint.

## Connecting to the WebSocket endpoint

With the WebSocket URL, use any WebSocket client to open a connection. Common options include the `ws` package for Node.js and the `websockets` package for Python.

Once connected, you can send WebDriver BiDi [commands](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) as JSON messages and receive responses and [events](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) from the browser. See [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) to create a BiDi session after connecting.

## See also

- [WebDriver BiDi reference](Web-WebDriver-Reference-BiDi--a4f4f2451e.md)
- [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command
- [WebSockets API](../web-api/Web-API-WebSockets_API--04504fba31.md)
- [Chromium BiDi wrapper](https://github.com/GoogleChromeLabs/chromium-bidi)
- [WebDriver BiDi web client](https://firefox-dev.tools/bidi-web-client/web/)
