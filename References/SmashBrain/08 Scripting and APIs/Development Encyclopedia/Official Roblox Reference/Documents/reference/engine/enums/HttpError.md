---
title: HttpError — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/HttpError.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HttpError.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HttpError

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HttpError.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enum representing errors that can occur when making HTTP requests, unrelated
to HTTP status codes returned by the server.


Transport-level errors that can occur when making HTTP requests via
[HttpService](../classes/HttpService.md). These values are distinct from HTTP status codes (such as
404 or 500) that a remote server might return in a successful response;
[HttpError](HttpError.md) values indicate that the request did not complete normally at
the network or client level.

When a request callback receives an error code other than [HttpError.OK](HttpError.md),
the associated `HttpResponse` should not be considered valid.


## Items

### OK

No error occurred; the request completed successfully. This value is
unrelated to the HTTP 200 OK status code.


**Value:** 0

### InvalidUrl

The request URL is malformed or otherwise invalid; depending on the
platform, a bad URL might instead surface as [HttpError.DnsResolve](HttpError.md)
or [HttpError.ConnectFail](HttpError.md).


**Value:** 1

### DnsResolve

The hostname in the request URL could not be resolved via DNS.


**Value:** 2

### ConnectFail

The client failed to establish a TCP connection to the remote host.


**Value:** 3

### OutOfMemory

The client ran out of memory while processing the HTTP request or
response.


**Value:** 4

### TimedOut

The request did not receive a response within the allowed time limit.


**Value:** 5

### TooManyRedirects

The server returned more redirects than the client is configured to
follow.


**Value:** 6

### InvalidRedirect

The server returned a redirect response with an invalid or malformed
Location header.


**Value:** 7

### NetFail

A general network-level failure occurred that does not fall into a more
specific error category.


**Value:** 8

### Aborted

The HTTP request was aborted before it could complete.


**Value:** 9

### SslConnectFail

The TLS/SSL handshake with the remote server failed during connection
establishment.


**Value:** 10

### SslVerificationFail

The server's TLS certificate could not be verified.


**Value:** 11

### Unknown

An error occurred that does not map to any other [HttpError](HttpError.md) value.


**Value:** 12

### ConnectionClosed

The connection was closed by the remote end before the full response was
received, typically indicating a server or network problem.


**Value:** 13

### ServerProtocolError

An HTTP/2 protocol-level error was returned by the server.


**Value:** 14

### CreatorEnvironmentsNotSupportedByService

The request was sent from a non-live environment (such as Studio) and the
target service does not support creator environments.


**Value:** 15

### InactivityTimeout

A streaming request timed out because no data was transferred during the
inactivity window.


**Value:** 16

### TooManyOutstandingRequests

The request was rejected because the client has exceeded its limit for
concurrent or pending requests.


**Value:** 17

### InvalidRangeResponse

The server returned an invalid response to a ranged HTTP request, such as
responding with a full 200 status instead of the expected 206 Partial
Content.


**Value:** 18

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
