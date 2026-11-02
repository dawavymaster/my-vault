---
title: MDN — HTTP response status codes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3f31bcb9c20494022651a71a0984eca6d45ff9974648b0af9703a40f521e9c65
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2136
---

# MDN — HTTP response status codes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`rel="preconnect"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) · [`rel="preload"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) · [HTTP: Hypertext Transfer Protocol](Web-HTTP--b32a60486b.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- browser-compat: `http.status`

## Reference text

HTTP response status codes indicate whether a specific [HTTP](Web-HTTP--b32a60486b.md) request has been successfully completed.
Responses are grouped in five classes:

1. [Informational responses](#informational_responses) (`100` – `199`)
2. [Successful responses](#successful_responses) (`200` – `299`)
3. [Redirection messages](#redirection_messages) (`300` – `399`)
4. [Client error responses](#client_error_responses) (`400` – `499`)
5. [Server error responses](#server_error_responses) (`500` – `599`)

The status codes listed below are defined by [RFC 9110](https://httpwg.org/specs/rfc9110.html#overview.of.status.codes).

> [!NOTE]
> If you receive a response that is not listed here, it is a non-standard response, possibly custom to the server's software.

## Informational responses

- [100 Continue](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/100%20Continue)
  - : This interim response indicates that the client should continue the request or ignore the response if the request is already finished.
- [101 Switching Protocols](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/101%20Switching%20Protocols)
  - : This code is sent in response to an [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) request header from the client and indicates the protocol the server is switching to.
- `102 Processing` *[deprecated]*
  - : This code was used in [Web Distributed Authoring (WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV) contexts to indicate that a request had been received by the server, but no status was available at the time of the response.
    The status code was first introduced in [RFC 2518](https://www.rfc-editor.org/rfc/rfc2518.html), but it was removed from WebDAV in [RFC 4918](https://www.rfc-editor.org/rfc/rfc4918.html).
    The response code has been deprecated and it is no longer used.
- [103 Early Hints](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/103%20Early%20Hints)
  - : This status code is primarily intended to be used with the [Link](Web-HTTP-Reference-Headers-Link--1933920007.md) header, letting the user agent start [preloading](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) resources while the server prepares a response or [preconnect](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) to an origin from which the page will need resources.

## Successful responses

- [200 OK](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200%20OK)
  - : The request succeeded. The result and meaning of "success" depends on the HTTP method:
    - [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md): The resource has been fetched and transmitted in the message body.
    - [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md): Representation headers are included in the response without any message body.
    - [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) or [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md): The resource describing the result of the action is transmitted in the message body.
    - [TRACE](Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md): The message body contains the request as received by the server.
- [201 Created](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/201%20Created)
  - : The request succeeded, and a new resource was created as a result. This is typically the response sent after [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests, or some [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) requests.
- [202 Accepted](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202%20Accepted)
  - : The request has been received but not yet acted upon.
    It is noncommittal, since there is no way in HTTP to later send an asynchronous response indicating the outcome of the request.
    It is intended for cases where another process or server handles the request, or for batch processing.
- [203 Non-Authoritative Information](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/203%20Non-Authoritative%20Information)
  - : This response code means the returned metadata is not exactly the same as is available from the origin server, but is collected from a local or a third-party copy.
    This is mostly used for mirrors or backups of another resource.
    Except for that specific case, the [200 OK](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200%20OK) response is preferred to this status.
- [204 No Content](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/204%20No%20Content)
  - : There is no content to send for this request, but the headers are useful.
    The user agent may update its cached headers for this resource with the new ones.
- [205 Reset Content](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/205%20Reset%20Content)
  - : Tells the user agent to reset the document which sent this request.
- [206 Partial Content](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/206%20Partial%20Content)
  - : This response code is used in response to a [range request](Web-HTTP-Guides-Range_requests--e850143ec2.md) when the client has requested a part or parts of a resource.
- [207 Multi-Status](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/207%20Multi-Status) ([WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV))
  - : Conveys information about multiple resources, for situations where multiple status codes might be appropriate.
- [208 Already Reported](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/208%20Already%20Reported) ([WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV))
  - : Used inside a `<dav:propstat>` response element to avoid repeatedly enumerating the internal members of multiple bindings to the same collection.
- [226 IM Used](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/226%20IM%20Used) ([HTTP Delta encoding](https://datatracker.ietf.org/doc/html/rfc3229))
  - : The server has fulfilled a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request for the resource, and the response is a representation of the result of one or more instance-manipulations applied to the current instance.

## Redirection messages

- [300 Multiple Choices](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/300%20Multiple%20Choices)
  - : In [agent-driven content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md), the request has more than one possible response and the user agent or user should choose one of them.
    There is no standardized way for clients to automatically choose one of the responses, so this is rarely used.
- [301 Moved Permanently](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/301%20Moved%20Permanently)
  - : The URL of the requested resource has been changed permanently. The new URL is given in the response.
- [302 Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/302%20Found)
  - : This response code means that the URI of requested resource has been changed _temporarily_.
    Further changes in the URI might be made in the future, so the same URI should be used by the client in future requests.
- [303 See Other](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/303%20See%20Other)
  - : The server sent this response to direct the client to get the requested resource at another URI with a [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request.
- [304 Not Modified](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/304%20Not%20Modified)
  - : This is used for caching purposes.
    It tells the client that the response has not been modified, so the client can continue to use the same [cached](Web-HTTP-Guides-Caching--c7a858d8c2.md) version of the response.
- `305 Use Proxy` *[deprecated]*
  - : Defined in a previous version of the HTTP specification to indicate that a requested response must be accessed by a proxy.
    It has been deprecated due to security concerns regarding in-band configuration of a proxy.
- `306 unused`
  - : This response code is no longer used; but is reserved. It was used in a previous version of the HTTP/1.1 specification.
- [307 Temporary Redirect](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/307%20Temporary%20Redirect)
  - : The server sends this response to direct the client to get the requested resource at another URI with the same method that was used in the prior request.
    This has the same semantics as the `302 Found` response code, with the exception that the user agent _must not_ change the HTTP method used: if a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) was used in the first request, a `POST` must be used in the redirected request.
- [308 Permanent Redirect](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/308%20Permanent%20Redirect)
  - : This means that the resource is now permanently located at another URI, specified by the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) response header.
    This has the same semantics as the `301 Moved Permanently` HTTP response code, with the exception that the user agent _must not_ change the HTTP method used: if a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) was used in the first request, a `POST` must be used in the second request.

## Client error responses

- [400 Bad Request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/400%20Bad%20Request)
  - : The server cannot or will not process the request due to something that is perceived to be a client error (e.g., malformed request syntax, invalid request message framing, or deceptive request routing).
- [401 Unauthorized](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/401%20Unauthorized)
  - : Although the HTTP standard specifies "unauthorized", semantically this response means "unauthenticated".
    That is, the client must authenticate itself to get the requested response.
- [402 Payment Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/402%20Payment%20Required)
  - : The initial purpose of this code was for digital payment systems, however this status code is rarely used and no standard convention exists.
- [403 Forbidden](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403%20Forbidden)
  - : The client does not have access rights to the content; that is, it is unauthorized, so the server is refusing to give the requested resource.
    Unlike `401 Unauthorized`, the client's identity is known to the server.
- [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404%20Not%20Found)
  - : The server cannot find the requested resource.
    In the browser, this means the URL is not recognized.
    In an API, this can also mean that the endpoint is valid but the resource itself does not exist.
    Servers may also send this response instead of `403 Forbidden` to hide the existence of a resource from an unauthorized client.
    This response code is probably the most well known due to its frequent occurrence on the web.
- [405 Method Not Allowed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/405%20Method%20Not%20Allowed)
  - : The [request method](Web-HTTP-Reference-Methods--8deb07e25e.md) is known by the server but is not supported by the target resource.
    For example, an API may not allow `DELETE` on a resource, or the `TRACE` method entirely.
- [406 Not Acceptable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/406%20Not%20Acceptable)
  - : This response is sent when the web server, after performing [server-driven content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md), doesn't find any content that conforms to the criteria given by the user agent.
- [407 Proxy Authentication Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/407%20Proxy%20Authentication%20Required)
  - : This is similar to `401 Unauthorized` but authentication is needed to be done by a proxy.
- [408 Request Timeout](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/408%20Request%20Timeout)
  - : This response is sent on an idle connection by some servers, even without any previous request by the client.
    It means that the server would like to shut down this unused connection.
    This response is used much more since some browsers use HTTP pre-connection mechanisms to speed up browsing.
    Some servers may shut down a connection without sending this message.
- [409 Conflict](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/409%20Conflict)
  - : This response is sent when a request conflicts with the current state of the server.
    In [WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV) remote web authoring, `409` responses are errors sent to the client so that a user might be able to resolve a conflict and resubmit the request.
- [410 Gone](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/410%20Gone)
  - : This response is sent when the requested content has been permanently deleted from server, with no forwarding address.
    Clients are expected to remove their caches and links to the resource.
    The HTTP specification intends this status code to be used for "limited-time, promotional services".
    APIs should not feel compelled to indicate resources that have been deleted with this status code.
- [411 Length Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/411%20Length%20Required)
  - : Server rejected the request because the [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length) header field is not defined and the server requires it.
- [412 Precondition Failed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/412%20Precondition%20Failed)
  - : In [conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md), the client has indicated preconditions in its headers which the server does not meet.
- [413 Content Too Large](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/413%20Content%20Too%20Large)
  - : The request body is larger than limits defined by server.
    The server might close the connection or return a [Retry-After](Web-HTTP-Reference-Headers-Retry-After--7f9245879b.md) header field.
- [414 URI Too Long](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/414%20URI%20Too%20Long)
  - : The URI requested by the client is longer than the server is willing to interpret.
- [415 Unsupported Media Type](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/415%20Unsupported%20Media%20Type)
  - : The media format of the requested data is not supported by the server, so the server is rejecting the request.
- [416 Range Not Satisfiable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/416%20Range%20Not%20Satisfiable)
  - : The [ranges](Web-HTTP-Guides-Range_requests--e850143ec2.md) specified by the `Range` header field in the request cannot be fulfilled.
    It's possible that the range is outside the size of the target resource's data.
- [417 Expectation Failed](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/417%20Expectation%20Failed)
  - : This response code means the expectation indicated by the [Expect](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md) request header field cannot be met by the server.
- [418 I'm a teapot](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/418%20I'm%20a%20teapot)
  - : The server refuses the attempt to brew coffee with a teapot.
- [421 Misdirected Request](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/421%20Misdirected%20Request)
  - : The request was directed at a server that is not able to produce a response.
    This can be sent by a server that is not configured to produce responses for the combination of scheme and authority that are included in the request URI.
- [422 Unprocessable Content](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/422%20Unprocessable%20Content) ([WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV))
  - : The request was well-formed but was unable to be followed due to semantic errors.
- [423 Locked](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/423%20Locked) ([WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV))
  - : The resource that is being accessed is locked.
- [424 Failed Dependency](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/424%20Failed%20Dependency) ([WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV))
  - : The request failed due to failure of a previous request.
- [425 Too Early](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/425%20Too%20Early) *[experimental]*
  - : Indicates that the server is unwilling to risk processing a request that might be replayed.
- [426 Upgrade Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/426%20Upgrade%20Required)
  - : The server refuses to perform the request using the current protocol but might be willing to do so after the client upgrades to a different protocol.
    The server sends an [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) header in a 426 response to indicate the required protocol(s).
- [428 Precondition Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/428%20Precondition%20Required)
  - : The origin server requires the request to be [conditional](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md).
    This response is intended to prevent the 'lost update' problem, where a client [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md)s a resource's state, modifies it and [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md)s it back to the server, when meanwhile a third party has modified the state on the server, leading to a conflict.
- [429 Too Many Requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429%20Too%20Many%20Requests)
  - : The user has sent too many requests in a given amount of time ([rate limiting](https://developer.mozilla.org/en-US/docs/Glossary/Rate_limit)).
- [431 Request Header Fields Too Large](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/431%20Request%20Header%20Fields%20Too%20Large)
  - : The server is unwilling to process the request because its header fields are too large.
    The request may be resubmitted after reducing the size of the request header fields.
- [451 Unavailable For Legal Reasons](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/451%20Unavailable%20For%20Legal%20Reasons)
  - : The user agent requested a resource that cannot legally be provided, such as a web page censored by a government.

## Server error responses

- [500 Internal Server Error](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500%20Internal%20Server%20Error)
  - : The server has encountered a situation it does not know how to handle.
    This error is generic, indicating that the server cannot find a more appropriate `5XX` status code to respond with.
- [501 Not Implemented](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/501%20Not%20Implemented)
  - : The request method is not supported by the server and cannot be handled. The only methods that servers are required to support (and therefore must not return this code) are [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) and [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md).
- [502 Bad Gateway](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/502%20Bad%20Gateway)
  - : This error response means that the server, while working as a gateway to get a response needed to handle the request, got an invalid response.
- [503 Service Unavailable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/503%20Service%20Unavailable)
  - : The server is not ready to handle the request.
    Common causes are a server that is down for maintenance or that is overloaded.
    Note that together with this response, a user-friendly page explaining the problem should be sent.
    This response should be used for temporary conditions and the [Retry-After](Web-HTTP-Reference-Headers-Retry-After--7f9245879b.md) HTTP header should, if possible, contain the estimated time before the recovery of the service.
    The webmaster must also take care about the caching-related headers that are sent along with this response, as these temporary condition responses should usually not be cached.
- [504 Gateway Timeout](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/504%20Gateway%20Timeout)
  - : This error response is given when the server is acting as a gateway and cannot get a response in time.
- [505 HTTP Version Not Supported](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/505%20HTTP%20Version%20Not%20Supported)
  - : The HTTP version used in the request is not supported by the server.
- [506 Variant Also Negotiates](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/506%20Variant%20Also%20Negotiates)
  - : The server has an internal configuration error: during content negotiation, the chosen variant is configured to engage in content negotiation itself, which results in circular references when creating responses.
- [507 Insufficient Storage](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/507%20Insufficient%20Storage) ([WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV))
  - : The method could not be performed on the resource because the server is unable to store the representation needed to successfully complete the request.
- [508 Loop Detected](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/508%20Loop%20Detected) ([WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV))
  - : The server detected an infinite loop while processing the request.
- [510 Not Extended](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/510%20Not%20Extended)
  - : The client request declares an HTTP Extension ([RFC 2774](https://www.rfc-editor.org/rfc/rfc2774.html)) that should be used to process the request, but the extension is not supported.
- [511 Network Authentication Required](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/511%20Network%20Authentication%20Required)
  - : Indicates that the client needs to authenticate to gain network access.

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)

## See also

- [List of HTTP status codes on Wikipedia](https://en.wikipedia.org/wiki/List_of_HTTP_status_codes)
- [IANA official registry of HTTP status codes](https://www.iana.org/assignments/http-status-codes)
- [rfc4918 '102 Processing' removal notes](https://www.rfc-editor.org/info/rfc4918/#section-21.4)
