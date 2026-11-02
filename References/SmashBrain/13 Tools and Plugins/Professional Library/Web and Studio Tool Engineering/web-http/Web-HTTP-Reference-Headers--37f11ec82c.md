---
title: MDN — HTTP headers
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7ec2eda9f4281e245a7e8243e1834e4ae824b526d7edcdd318e3eb18b3a31d0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 4644
---

# MDN — HTTP headers

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Preflight request](../glossary/Glossary-Preflight_request--5afe41706c.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [Federated Credential Management (FedCM) API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md) · [NavigationPreloadManager: setHeaderValue() method](../web-api/Web-API-NavigationPreloadManager-setHeaderValue--429fbcb57e.md) · [Network Information API](../web-api/Web-API-Network_Information_API--ac59281c5a.md) · [Resource timing](../web-api/Web-API-Performance_API-Resource_timing--1b80352855.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

**HTTP headers** let the client and the server pass additional information with a message in a request or response.
In HTTP/1.X, a header is a case-insensitive name followed by a colon, then optional whitespace which will be ignored, and finally by its value (for example: `Allow: POST`).
In HTTP/2 and above, headers are displayed in lowercase when viewed in developer tools (`accept: */*`), and prefixed with a colon for a special group of [pseudo-headers](Web-HTTP-Guides-Messages--c4b55980c7.md) (`:status: 200`).
You can find more information on the syntax in each protocol version in the [HTTP messages](Web-HTTP-Guides-Messages--c4b55980c7.md) page.

Custom proprietary headers have historically been used with an `X-` prefix, but this convention was deprecated in 2012 because of the inconveniences it caused when nonstandard fields became standard in [RFC 6648](https://datatracker.ietf.org/doc/html/rfc6648); others are listed in the [IANA HTTP Field Name Registry](https://www.iana.org/assignments/http-fields), whose original content was defined in [RFC 4229](https://datatracker.ietf.org/doc/html/rfc4229).
The IANA registry lists headers, including [information about their status](https://github.com/protocol-registries/http-fields?tab=readme-ov-file#choosing-the-right-status).

Headers can be grouped according to their contexts:

- [Request headers](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)
  - : Contain more information about the resource to be fetched, or about the client requesting the resource.
- [Response headers](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)
  - : Hold additional information about the response, like its location or about the server providing it.
- [Representation headers](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header)
  - : Contain information about the body of the resource, like its [MIME type](Web-HTTP-Guides-MIME_types--58888ec1a1.md), or encoding/compression applied.
- [Payload headers](https://developer.mozilla.org/en-US/docs/Glossary/Payload%20header)
  - : Contain representation-independent information about payload data, including content length and the encoding used for transport.

Headers can also be grouped according to how [proxies](https://developer.mozilla.org/en-US/docs/Glossary/Proxy_server) handle them:

- End-to-end headers
  - : These headers _must_ be transmitted to the final recipient of the message: the server for a request, or the client for a response. Intermediate proxies must retransmit these headers unmodified and caches must store them.
- Hop-by-hop headers
  - : These headers are meaningful only for a single transport-level connection, and _must not_ be retransmitted by proxies or cached. Note that only hop-by-hop headers may be set using the [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md) header.

## Authentication

- [WWW-Authenticate](Web-HTTP-Reference-Headers-WWW-Authenticate--9c427f4089.md)
  - : Defines the authentication method that should be used to access a resource.
- [Authorization](Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md)
  - : Contains the credentials to authenticate a user-agent with a server.
- [Proxy-Authenticate](Web-HTTP-Reference-Headers-Proxy-Authenticate--663907fccf.md)
  - : Defines the authentication method that should be used to access a resource behind a proxy server.
- [Proxy-Authorization](Web-HTTP-Reference-Headers-Proxy-Authorization--ff92383975.md)
  - : Contains the credentials to authenticate a user agent with a proxy server.

## Caching

- [Age](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Age)
  - : The time, in seconds, that the object has been in a proxy cache.
- [Cache-Control](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md)
  - : Directives for caching mechanisms in both requests and responses.
- [Clear-Site-Data](Web-HTTP-Reference-Headers-Clear-Site-Data--70550a8893.md)
  - : Clears browsing data (e.g., cookies, storage, cache) associated with the requesting website.
- [Expires](Web-HTTP-Reference-Headers-Expires--effa2fe171.md)
  - : The date/time after which the response is considered stale.
- [No-Vary-Search](Web-HTTP-Reference-Headers-No-Vary-Search--62b1d80842.md) *[experimental]*
  - : Specifies a set of rules that define how a URL's query parameters will affect cache matching. These rules dictate whether the same URL with different URL parameters should be saved as separate browser cache entries.

## Conditionals

- [Last-Modified](Web-HTTP-Reference-Headers-Last-Modified--3ce5372a86.md)
  - : The last modification date of the resource, used to compare several versions of the same resource. It is less accurate than [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md), but easier to calculate in some environments. Conditional requests using [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md) and [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md) use this value to change the behavior of the request.
- [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md)
  - : A unique string identifying the version of the resource. Conditional requests using [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) and [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) use this value to change the behavior of the request.
- [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md)
  - : Makes the request conditional, and applies the method only if the stored resource matches one of the given ETags.
- [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md)
  - : Makes the request conditional, and applies the method only if the stored resource _doesn't_ match any of the given ETags. This is used to update caches (for safe requests), or to prevent uploading a new resource when one already exists.
- [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md)
  - : Makes the request conditional, and expects the resource to be transmitted only if it has been modified after the given date. This is used to transmit data only when the cache is out of date.
- [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md)
  - : Makes the request conditional, and expects the resource to be transmitted only if it has not been modified after the given date. This ensures the coherence of a new fragment of a specific range with previous ones, or to implement an optimistic concurrency control system when modifying existing documents.
- [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md)
  - : Determines how to match request headers to decide whether a cached response can be used rather than requesting a fresh one from the origin server.

## Connection management

- [Connection](Web-HTTP-Reference-Headers-Connection--695b84850e.md)
  - : Controls whether the network connection stays open after the current transaction finishes.
- [Keep-Alive](Web-HTTP-Reference-Headers-Keep-Alive--f361189d3a.md)
  - : Controls how long a persistent connection should stay open.

## Content negotiation

For more details, refer to the [Content negotiation article](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md).

- [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md)
  - : Informs the server about the [types](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type) of data that can be sent back.
- [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md)
  - : The encoding algorithm, usually a [compression algorithm](Web-HTTP-Guides-Compression--7d1f8d29d4.md), that can be used on the resource sent back.
- [Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md)
  - : Informs the server about the human language the server is expected to send back. This is a hint and is not necessarily under the full control of the user: the server should always pay attention not to override an explicit user choice (like selecting a language from a dropdown).
- [Accept-Patch](Web-HTTP-Reference-Headers-Accept-Patch--ac9a185faf.md)
  - : A _request content negotiation_ response header that advertises which [media type](Web-HTTP-Guides-MIME_types--58888ec1a1.md) the server is able to understand in a [PATCH](Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md) request.
- [Accept-Post](Web-HTTP-Reference-Headers-Accept-Post--366436b826.md)
  - : A _request content negotiation_ response header that advertises which [media type](Web-HTTP-Guides-MIME_types--58888ec1a1.md) the server is able to understand in a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request.
- [Accept-Query](Web-HTTP-Reference-Headers-Accept-Query--c8e31fb7fa.md)
  - : A _request content negotiation_ response header that advertises which [media type](Web-HTTP-Guides-MIME_types--58888ec1a1.md) the server is able to understand in a [QUERY](Web-HTTP-Reference-Methods-QUERY--c877aa62cf.md) request.

## Controls

- [Expect](Web-HTTP-Reference-Headers-Expect--41ed4763ba.md)
  - : Indicates expectations that need to be fulfilled by the server to properly handle the request.
- [Max-Forwards](Web-HTTP-Reference-Headers-Max-Forwards--b02fdd2758.md)
  - : When using [`TRACE`](Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md), indicates the maximum number of hops the request can do before being reflected to the sender.

## Cookies

- [Cookie](Web-HTTP-Reference-Headers-Cookie--9a086dc7d9.md)
  - : Contains stored [HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) previously sent by the server with the [Set-Cookie](Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) header.
- [Set-Cookie](Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md)
  - : Send cookies from the server to the user-agent.

## CORS

For more information, refer to the [CORS documentation](Web-HTTP-Guides-CORS--171fb169f5.md).

- [Access-Control-Allow-Credentials](Web-HTTP-Reference-Headers-Access-Control-Allow-Credentials--d058f663e6.md)
  - : Indicates whether the response to the request can be exposed when the credentials flag is true.
- [Access-Control-Allow-Headers](Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md)
  - : Used in response to a [preflight request](../glossary/Glossary-Preflight_request--5afe41706c.md) to indicate which HTTP headers can be used when making the actual request.
- [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Methods)
  - : Specifies the methods allowed when accessing the resource in response to a preflight request.
- [Access-Control-Allow-Origin](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)
  - : Indicates whether the response can be shared.
- [Access-Control-Expose-Headers](Web-HTTP-Reference-Headers-Access-Control-Expose-Headers--a0a75a1127.md)
  - : Indicates which headers can be exposed as part of the response by listing their names.
- [Access-Control-Max-Age](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Max-Age)
  - : Indicates how long the results of a preflight request can be cached.
- [Access-Control-Request-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers)
  - : Used when issuing a preflight request to let the server know which HTTP headers will be used when the actual request is made.
- [Access-Control-Request-Method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Method)
  - : Used when issuing a preflight request to let the server know which [HTTP method](Web-HTTP-Reference-Methods--8deb07e25e.md) will be used when the actual request is made.
- [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md)
  - : Indicates where a fetch originates from.
- [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin)
  - : Specifies origins that are allowed to see values of attributes retrieved via features of the [Resource Timing API](../web-api/Web-API-Performance_API-Resource_timing--1b80352855.md), which would otherwise be reported as zero due to cross-origin restrictions.

## Downloads

- [Content-Disposition](Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md)
  - : Indicates if the resource transmitted should be displayed inline (default behavior without the header), or if it should be handled like a download and the browser should present a "Save As" dialog.

## Integrity digests

- [Content-Digest](Web-HTTP-Reference-Headers-Content-Digest--2475aad0ac.md) *[experimental]*
  - : Provides a [digest](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) of the stream of octets framed in an HTTP message (the message content) dependent on [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) and [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md).
- [Repr-Digest](Web-HTTP-Reference-Headers-Repr-Digest--c71c5bb57a.md) *[experimental]*
  - : Provides a [digest](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) of the selected representation of the target resource before transmission.
    Unlike the [Content-Digest](Web-HTTP-Reference-Headers-Content-Digest--2475aad0ac.md), the digest does not consider [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) or [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md).
- [Want-Content-Digest](Web-HTTP-Reference-Headers-Want-Content-Digest--faa9b8da7d.md) *[experimental]*
  - : States the wish for a [Content-Digest](Web-HTTP-Reference-Headers-Content-Digest--2475aad0ac.md) header.
    It is the `Content-` analogue of [Want-Repr-Digest](Web-HTTP-Reference-Headers-Want-Repr-Digest--3e0a387c02.md).
- [Want-Repr-Digest](Web-HTTP-Reference-Headers-Want-Repr-Digest--3e0a387c02.md) *[experimental]*
  - : States the wish for a [Repr-Digest](Web-HTTP-Reference-Headers-Repr-Digest--c71c5bb57a.md) header.
    It is the `Repr-` analogue of [Want-Content-Digest](Web-HTTP-Reference-Headers-Want-Content-Digest--faa9b8da7d.md).

## Integrity policy

- [Integrity-Policy](Web-HTTP-Reference-Headers-Integrity-Policy--fc026e905b.md)
  - : Ensures that all resources the user agent loads (of a certain type) have [Subresource Integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) guarantees.
- [Integrity-Policy-Report-Only](Web-HTTP-Reference-Headers-Integrity-Policy-Report-Only--2154acc5c1.md)
  - : Reports on resources that the user agent loads that would violate [Subresource Integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) guarantees if the integrity policy were enforced (using the `Integrity-Policy` header).

## Message body information

- [Content-Length](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Length)
  - : The size of the resource, in decimal number of bytes.
- [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
  - : Indicates the media type of the resource.
- [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
  - : Used to specify the compression algorithm.
- [Content-Language](Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md)
  - : Describes the human language(s) intended for the audience, so that it allows a user to differentiate according to the users' own preferred language.
- [Content-Location](Web-HTTP-Reference-Headers-Content-Location--1ee68d7f6e.md)
  - : Indicates an alternate location for the returned data.

## Message signatures

- [Accept-Signature](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Signature)
  - : The [`Accept-Signature`](https://www.rfc-editor.org/info/rfc9421/#section-5.1) header requests a signed response or subsequent request, specifying the components to sign and signature parameters.
- [Signature](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Signature)
  - : The [`Signature`](https://www.rfc-editor.org/info/rfc9421/#section-4.2) header contains one or more labeled signature values. Each label corresponds to an entry in `Signature-Input`.
- [Signature-Input](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Signature-Input)
  - : The [`Signature-Input`](https://www.rfc-editor.org/info/rfc9421/#section-4.1) header identifies the ordered list of message components covered by each signature and its metadata, such as the creation time and key identifier.

> [!NOTE]
> These definitions follow RFC 9421. The [Signed HTTP Exchanges (SXG) draft](https://wicg.github.io/webpackage/draft-yasskin-http-origin-signed-responses.html) also defines `Accept-Signature` and `Signature` with incompatible semantics, plus a distinct `Signed-Headers` header. However, the only browser SXG implementation, Chromium, does not support these as HTTP headers.

## Preferences

Preferences can be sent by clients in requests to indicate optional behaviors for requests and responses.
The server response may indicate if a preference is applied, in cases where it would otherwise be ambiguous for the client.
Browsers have no native handling for sending preferences via these headers; they are used in custom, implementation-specific clients.

- [Prefer](Web-HTTP-Reference-Headers-Prefer--3540beb047.md)
  - : Indicates preferences for specific server behaviors during request processing. For example, it can request minimal response content (`return=minimal`) or asynchronous processing (`respond-async`). The server processes the request normally if the header is unsupported.
- [Preference-Applied](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Preference-Applied)
  - : Informs the client which preferences specified in the `Prefer` header were applied by the server. It is a response-only header providing transparency about preference handling.

## Proxies

- [Forwarded](Web-HTTP-Reference-Headers-Forwarded--add09dc4c2.md)
  - : Contains information from the client-facing side of proxy servers that is altered or lost when a proxy is involved in the path of the request.
- [Via](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Via)
  - : Added by proxies, both forward and reverse proxies, and can appear in the request headers and the response headers.

## Range requests

HTTP [range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) allow the client to request a portion of a resource from the server.
Range requests are useful for applications like media players that support random access, data tools that know they need only part of a large file, and download managers that let the user pause and resume a download.

- [Accept-Ranges](Web-HTTP-Reference-Headers-Accept-Ranges--d9a5c4de4f.md)
  - : Indicates if the server supports range requests, and if so in which unit the range can be expressed.
- [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md)
  - : Indicates the part of a document that the server should return.
- [If-Range](Web-HTTP-Reference-Headers-If-Range--c1f13491b9.md)
  - : Creates a conditional range request that is only fulfilled if the given etag or date matches the remote resource. Used to prevent downloading two ranges from incompatible version of the resource.
- [Content-Range](Web-HTTP-Reference-Headers-Content-Range--76e47a31af.md)
  - : Indicates where in a full body message a partial message belongs.

## Redirects

- [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md)
  - : Indicates the URL to redirect a page to.
- [Refresh](Web-HTTP-Reference-Headers-Refresh--855dbf7483.md)
  - : Directs the browser to reload the page or redirect to another. Takes the same value as the `meta` element with [`http-equiv="refresh"`](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md).

## Request context

- [From](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/From)
  - : Contains an Internet email address for a human user who controls the requesting user agent.
- [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host)
  - : Specifies the domain name of the server (for virtual hosting), and (optionally) the TCP port number on which the server is listening.
- [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md)
  - : The address of the previous web page from which a link to the currently requested page was followed.
- [Referrer-Policy](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md)
  - : Governs which referrer information sent in the [Referer](Web-HTTP-Reference-Headers-Referer--03accde115.md) header should be included with requests made.
- [User-Agent](Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md)
  - : Contains a characteristic string that allows the network protocol peers to identify the application type, operating system, software vendor or software version of the requesting software user agent.

## Response context

- [Allow](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Allow)
  - : Lists the set of HTTP request methods supported by a resource.
- [Server](Web-HTTP-Reference-Headers-Server--65baa5e414.md)
  - : Contains information about the software used by the origin server to handle the request.

## Security

- [Cross-Origin-Embedder-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) (COEP)
  - : Allows a server to declare an embedder policy for a given document.
- [Cross-Origin-Opener-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) (COOP)
  - : Prevents other domains from opening/controlling a window.
- [Cross-Origin-Resource-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) (CORP)
  - : Prevents other domains from reading the response of the resources to which this header is applied. See also [CORP explainer article](../web-security/Web-Security-Practical_implementation_guides-CORP--9c3d4b0c80.md).
- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) ([CSP](https://developer.mozilla.org/en-US/docs/Glossary/CSP))
  - : Controls resources the user agent is allowed to load for a given page.
- [Content-Security-Policy-Report-Only](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md)
  - : Allows web developers to experiment with policies by monitoring, but not enforcing, their effects. These violation reports consist of [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) documents sent via an HTTP `POST` request to the specified URI.
- [Expect-CT](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Expect-CT) *[deprecated]*
  - : Lets sites opt in to reporting and enforcement of [Certificate Transparency](../web-security/Web-Security-Defenses-Certificate_Transparency--65a3e155ce.md) to detect use of misissued certificates for that site.
- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)
  - : Provides a mechanism to allow and deny the use of browser features in a website's own frame, and in [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s that it embeds.
- [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) *[experimental]*
  - : Response header that allows website owners to specify one or more endpoints used to receive errors such as CSP violation reports, [Cross-Origin-Opener-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) reports, or other generic violations.
- [Strict-Transport-Security](Web-HTTP-Reference-Headers-Strict-Transport-Security--38513622aa.md) ([HSTS](https://developer.mozilla.org/en-US/docs/Glossary/HSTS))
  - : Force communication using HTTPS instead of HTTP.
- [Upgrade-Insecure-Requests](Web-HTTP-Reference-Headers-Upgrade-Insecure-Requests--44287906a8.md)
  - : Sends a signal to the server expressing the client's preference for an encrypted and authenticated response, and that it can successfully handle the [MDN CSP — upgrade-insecure-requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers) directive.
- [X-Content-Type-Options](Web-HTTP-Reference-Headers-X-Content-Type-Options--dc4c6eb0e8.md)
  - : Disables MIME sniffing and forces browser to use the type given in [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md).
- [X-Frame-Options](Web-HTTP-Reference-Headers-X-Frame-Options--031ed0f39a.md) (XFO)
  - : Indicates whether a browser should be allowed to render a page in a [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) or [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md).
- [X-Permitted-Cross-Domain-Policies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Permitted-Cross-Domain-Policies)
  - : A cross-domain policy file may grant clients, such as Adobe Acrobat or Apache Flex (among others), permission to handle data across domains that would otherwise be restricted due to the [Same-Origin Policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md).
    The `X-Permitted-Cross-Domain-Policies` header overrides such policy files so that clients still block unwanted requests.
- [X-Powered-By](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Powered-By)
  - : May be set by hosting environments or other frameworks and contains information about them while not providing any usefulness to the application or its visitors. Unset this header to avoid exposing potential vulnerabilities.
- [X-XSS-Protection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection)
  - : Enables cross-site scripting filtering.

### Fetch metadata request headers

[Fetch metadata request headers](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20metadata%20request%20header) provide information about the context from which the request originated. A server can use them to make decisions about whether a request should be allowed, based on where the request came from and how the resource will be used.

- [Sec-Fetch-Site](Web-HTTP-Reference-Headers-Sec-Fetch-Site--d9cd0935b5.md)
  - : Indicates the relationship between a request initiator's origin and its target's origin. It is a Structured Header whose value is a token with possible values `cross-site`, `same-origin`, `same-site`, and `none`.
- [Sec-Fetch-Mode](Web-HTTP-Reference-Headers-Sec-Fetch-Mode--c92bdce6c1.md)
  - : Indicates the request's mode to a server. It is a Structured Header whose value is a token with possible values `cors`, `navigate`, `no-cors`, `same-origin`, and `websocket`.
- [Sec-Fetch-User](Web-HTTP-Reference-Headers-Sec-Fetch-User--a61455f342.md)
  - : Indicates whether or not a navigation request was triggered by user activation. It is a Structured Header whose value is a boolean so possible values are `?0` for false and `?1` for true.
- [Sec-Fetch-Dest](Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md)
  - : Indicates the request's destination. It is a Structured Header whose value is a token with possible values `audio`, `audioworklet`, `document`, `embed`, `empty`, `font`, `image`, `manifest`, `object`, `paintworklet`, `report`, `script`, `serviceworker`, `sharedworker`, `style`, `track`, `video`, `worker`, and `xslt`.

The following request headers are not _strictly_ "fetch metadata request headers", but similarly provide information about the context of how a resource will be used. A server might use them to modify its caching behavior, or the information that is returned:

- [Sec-Purpose](Web-HTTP-Reference-Headers-Sec-Purpose--733961bb12.md)
  - : Indicates the purpose of the request, when the purpose is something other than immediate use by the user-agent. The header currently has one possible value, `prefetch`, which indicates that the resource is being fetched preemptively for a possible future navigation.
- [Service-Worker-Navigation-Preload](Web-HTTP-Reference-Headers-Service-Worker-Navigation-Preload--4b834f96ba.md)
  - : A request header sent in preemptive request to [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) a resource during service worker boot. The value, which is set with [NavigationPreloadManager.setHeaderValue()](../web-api/Web-API-NavigationPreloadManager-setHeaderValue--429fbcb57e.md), can be used to inform a server that a different resource should be returned than in a normal `fetch()` operation.

## Fetch storage access headers

These headers enable an enhanced workflow for the [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md).

- [Sec-Fetch-Storage-Access](Web-HTTP-Reference-Headers-Sec-Fetch-Storage-Access--b9b69b645c.md)
  - : Indicates the "storage access status" for the current fetch context, which will be one of `none`, `inactive`, or `active`.
    The server may respond with `Activate-Storage-Access` to request that the browser activate an `inactive` permission and retry the request, or to load a resource with access to its third-party cookies if the status is `active`.
- [Activate-Storage-Access](Web-HTTP-Reference-Headers-Activate-Storage-Access--e4217b5c44.md)
  - : Used in response to `Sec-Fetch-Storage-Access` to indicate that the browser can activate an existing permission for secure access and retry the request with cookies, or load a resource with cookie access if it already has an activated permission.

## Server-sent events

- [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
  - : Response header used to specify server endpoints where the browser should send warning and error reports when using the [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).
- [Report-To](Web-HTTP-Reference-Headers-Content-Security-Policy-report-to--5bc75a2aa4.md) *[deprecated]* [Upstream template: non-standard_inline]
  - : Response header used to specify server endpoints where the browser should send warning and error reports when using the [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).

## Transfer coding

- [Transfer-Encoding](Web-HTTP-Reference-Headers-Transfer-Encoding--d9e8c7b447.md)
  - : Specifies the form of encoding used to safely transfer the resource to the user.
- [TE](Web-HTTP-Reference-Headers-TE--84610e6a74.md)
  - : Specifies the transfer encodings the user agent is willing to accept.
- [Trailer](Web-HTTP-Reference-Headers-Trailer--d763087653.md)
  - : Allows the sender to include additional fields at the end of chunked message.

## WebSockets

Headers used by the [WebSockets API](../web-api/Web-API-WebSockets_API--04504fba31.md) in the [WebSocket handshake](../web-api/Web-API-WebSockets_API-Writing_WebSocket_servers--dfa540ecc3.md):

- [Sec-WebSocket-Accept](Web-HTTP-Reference-Headers-Sec-WebSocket-Accept--e04d56e6d2.md)
  - : Response header that indicates that the server is willing to upgrade to a WebSocket connection.
- [Sec-WebSocket-Extensions](Web-HTTP-Reference-Headers-Sec-WebSocket-Extensions--7c1501419b.md)
  - : In requests, this header indicates the WebSocket extensions supported by the client in preferred order.
    In responses, it indicates the extension selected by the server from the client's preferences.
- [Sec-WebSocket-Key](Web-HTTP-Reference-Headers-Sec-WebSocket-Key--14bbe70717.md)
  - : Request header containing a key that verifies that the client explicitly intends to open a `WebSocket`.
- [Sec-WebSocket-Protocol](Web-HTTP-Reference-Headers-Sec-WebSocket-Protocol--f127cef117.md)
  - : In requests, this header indicates the sub-protocols supported by the client in preferred order.
    In responses, it indicates the sub-protocol selected by the server from the client's preferences.
- [Sec-WebSocket-Version](Web-HTTP-Reference-Headers-Sec-WebSocket-Version--9e97202cc7.md)
  - : In requests, this header indicates the version of the WebSocket protocol used by the client.
    In responses, it is sent only if the requested protocol version is not supported by the server, and lists the versions that the server supports.

## Other

- [Alt-Svc](Web-HTTP-Reference-Headers-Alt-Svc--dc67e81f05.md)
  - : Used to list alternate ways to reach this service.
- [Alt-Used](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Alt-Used)
  - : Used to identify the alternative service in use.
- [Date](Web-HTTP-Reference-Headers-Date--0ffc24cc9e.md)
  - : Contains the date and time at which the message was originated.
- [Link](Web-HTTP-Reference-Headers-Link--1933920007.md)
  - : This entity-header field provides a means for serializing one or more links in HTTP headers. It is semantically equivalent to the HTML [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element.
- [Retry-After](Web-HTTP-Reference-Headers-Retry-After--7f9245879b.md)
  - : Indicates how long the user agent should wait before making a follow-up request.
- [Server-Timing](Web-HTTP-Reference-Headers-Server-Timing--accc6006bc.md)
  - : Communicates one or more metrics and descriptions for the given request-response cycle.
- [Service-Worker](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker)
  - : Included in fetches for a service worker's script resource.
    This header helps administrators log service worker script requests for monitoring purposes.
- [Service-Worker-Allowed](Web-HTTP-Reference-Headers-Service-Worker-Allowed--13dcb68666.md)
  - : Used to remove the [path restriction](../web-api/Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md) by including this header [in the response of the Service Worker script](https://w3c.github.io/ServiceWorker/#service-worker-script-response).
- [SourceMap](Web-HTTP-Reference-Headers-SourceMap--221d51cddf.md)
  - : Links to a [source map](https://developer.mozilla.org/en-US/docs/Glossary/source%20map) so that debuggers can step through original source code instead of generated or transformed code.
- [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md)
  - : This HTTP/1.1 (only) header can be used to upgrade an already established client/server connection to a different protocol (over the same transport protocol). For example, it can be used by a client to upgrade a connection from HTTP 1.1 to HTTP 2.0, or an HTTP or HTTPS connection into a WebSocket.
- [Priority](Web-HTTP-Reference-Headers-Priority--54c9647e87.md)
  - : Provides a hint from about the priority of a particular resource request on a particular connection.
    The value can be sent in a request to indicate the client priority, or in a response if the server chooses to reprioritize the request.

## Experimental headers

### Attribution reporting headers

The [Attribution Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API) enables developers to measure conversions — for example when a user clicks an ad embedded on one site and then proceeds to purchase the item over on the vendor's site — and then access reports on those conversions. It does this without relying on third-party tracking cookies, instead relying on various headers to register **sources** and **triggers** that are matched to indicate a conversion.

- [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible)
  - : Used to indicate that the response corresponding to the current request is eligible to take part in attribution reporting, by registering either an attribution source or trigger.
- [Attribution-Reporting-Register-Source](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Source)
  - : Included as part of a response to a request that included an `Attribution-Reporting-Eligible` header, this is used to register an attribution source.
- [Attribution-Reporting-Register-Trigger](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Trigger)
  - : Included as part of a response to a request that included an `Attribution-Reporting-Eligible` header, this is used to register an attribution trigger.

### Client hints

HTTP [Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) are a set of request headers that provide useful information about the client such as device type and network conditions, and allow servers to optimize what is served for those conditions.

Servers proactively requests the client hint headers they are interested in from the client using [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH). The client may then choose to include the requested headers in subsequent requests.

- [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)
  - : Servers can advertise support for Client Hints using the `Accept-CH` header field or an equivalent HTML `<meta>` element with [`http-equiv`](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) attribute.
- [Critical-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Critical-CH) *[experimental]*
  - : Servers use `Critical-CH` along with [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) to specify that accepted client hints are also [critical client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md).

The different categories of client hints are listed below.

#### User agent client hints

The [UA client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) are request headers that provide information about the user agent, the platform/architecture it is running on, and user preferences set on the user agent or platform:

- [Sec-CH-UA](Web-HTTP-Reference-Headers-Sec-CH-UA--324e53bde5.md) *[experimental]*
  - : User agent's branding and version.
- [Sec-CH-UA-Arch](Web-HTTP-Reference-Headers-Sec-CH-UA-Arch--7b70d6ffda.md) *[experimental]*
  - : User agent's underlying platform architecture.
- [Sec-CH-UA-Bitness](Web-HTTP-Reference-Headers-Sec-CH-UA-Bitness--00e1417fe4.md) *[experimental]*
  - : User agent's underlying CPU architecture bitness (for example "64" bit).
- [Sec-CH-UA-Form-Factors](Web-HTTP-Reference-Headers-Sec-CH-UA-Form-Factors--a08b6f7d8f.md) *[experimental]*
  - : User agent's form-factors, describing how the user interacts with the user-agent.
- [Sec-CH-UA-Full-Version](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA-Full-Version) *[deprecated]*
  - : User agent's full version string.
- [Sec-CH-UA-Full-Version-List](Web-HTTP-Reference-Headers-Sec-CH-UA-Full-Version-List--59a454b53e.md) *[experimental]*
  - : Full version for each brand in the user agent's brand list.
- [Sec-CH-UA-Mobile](Web-HTTP-Reference-Headers-Sec-CH-UA-Mobile--860036d200.md) *[experimental]*
  - : User agent is running on a mobile device or, more generally, prefers a "mobile" user experience.
- [Sec-CH-UA-Model](Web-HTTP-Reference-Headers-Sec-CH-UA-Model--656b967ad6.md) *[experimental]*
  - : User agent's device model.
- [Sec-CH-UA-Platform](Web-HTTP-Reference-Headers-Sec-CH-UA-Platform--81788002b4.md) *[experimental]*
  - : User agent's underlying operation system/platform.
- [Sec-CH-UA-Platform-Version](Web-HTTP-Reference-Headers-Sec-CH-UA-Platform-Version--3caec1f88e.md) *[experimental]*
  - : User agent's underlying operation system version.
- [Sec-CH-UA-WoW64](Web-HTTP-Reference-Headers-Sec-CH-UA-WoW64--f3c81ba1fb.md) *[experimental]*
  - : Whether or not the user agent binary is running in 32-bit mode on 64-bit Windows.
- [Sec-CH-Prefers-Color-Scheme](Web-HTTP-Reference-Headers-Sec-CH-Prefers-Color-Scheme--8bee1ce82d.md) *[experimental]*
  - : User's preference of dark or light color scheme.
- [Sec-CH-Prefers-Reduced-Motion](Web-HTTP-Reference-Headers-Sec-CH-Prefers-Reduced-Motion--ac8960283b.md) *[experimental]*
  - : User's preference to see fewer animations and content layout shifts.
- [Sec-CH-Prefers-Reduced-Transparency](Web-HTTP-Reference-Headers-Sec-CH-Prefers-Reduced-Transparency--3a0e03af6f.md) *[experimental]*
  - : Request header indicates the user agent's preference for reduced transparency.

> [!NOTE]
> User-agent client hints are not available inside [fenced frames](https://developer.mozilla.org/en-US/docs/Web/API/Fenced_frame_API) because they rely on [permissions policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) delegation, which could be used to leak data.

#### Device and responsive image client hints

- [Sec-CH-Device-Memory](Web-HTTP-Reference-Headers-Sec-CH-Device-Memory--f96286e020.md) *[experimental]*
  - : Approximate amount of available client RAM memory. This is part of the [Device Memory API](https://developer.mozilla.org/en-US/docs/Web/API/Device_Memory_API).
- [Sec-CH-DPR](Web-HTTP-Reference-Headers-Sec-CH-DPR--f6b31a380f.md) *[experimental]*
  - : Request header that provides the client device pixel ratio (the number of physical [device pixels](https://developer.mozilla.org/en-US/docs/Glossary/device%20pixel) for each [CSS pixel](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel)).
- [Sec-CH-Viewport-Height](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Height--f6816cec57.md) *[experimental]*
  - : Request header provides the client's layout viewport height in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).
- [Sec-CH-Viewport-Width](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Width--850918502f.md) *[experimental]*
  - : Request header provides the client's layout viewport width in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).
- [Sec-CH-Width](Web-HTTP-Reference-Headers-Sec-CH-Width--7182550bde.md) *[experimental]*
  - : Request header provides the image's width in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).

##### Deprecated device and responsive image client hints

- [Device-Memory](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Device-Memory) *[deprecated]* [Upstream template: non-standard_inline]
  - : Standardized as [Sec-CH-Device-Memory](Web-HTTP-Reference-Headers-Sec-CH-Device-Memory--f96286e020.md)
- [DPR](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/DPR) *[deprecated]* [Upstream template: non-standard_inline]
  - : Standardized as [Sec-CH-DPR](Web-HTTP-Reference-Headers-Sec-CH-DPR--f6b31a380f.md)
- [Viewport-Width](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Viewport-Width) *[deprecated]* [Upstream template: non-standard_inline]
  - : Standardized as [Sec-CH-Viewport-Width](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Width--850918502f.md)
- [Width](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Width) *[deprecated]* [Upstream template: non-standard_inline]
  - : Standardized as [Sec-CH-Width](Web-HTTP-Reference-Headers-Sec-CH-Width--7182550bde.md)

#### Network client hints

Network client hints allow a server to choose what information is sent based on the user choice and network bandwidth and latency.

- [Downlink](Web-HTTP-Reference-Headers-Downlink--ad02d3134f.md) *[experimental]*
  - : Approximate bandwidth of the client's connection to the server, in Mbps. This is part of the [Network Information API](../web-api/Web-API-Network_Information_API--ac59281c5a.md).
- [ECT](Web-HTTP-Reference-Headers-ECT--51aa6916a0.md) *[experimental]*
  - : The [effective connection type](https://developer.mozilla.org/en-US/docs/Glossary/effective%20connection%20type) ("network profile") that best matches the connection's latency and bandwidth. This is part of the [Network Information API](../web-api/Web-API-Network_Information_API--ac59281c5a.md).
- [RTT](Web-HTTP-Reference-Headers-RTT--fd24d12853.md) *[experimental]*
  - : Application layer round trip time (RTT) in milliseconds, which includes the server processing time. This is part of the [Network Information API](../web-api/Web-API-Network_Information_API--ac59281c5a.md).
- [Save-Data](Web-HTTP-Reference-Headers-Save-Data--785e2bcc06.md) *[experimental]*
  - : A string `on` that indicates the user agent's preference for reduced data usage.

### Compression Dictionary Transport

[Compression Dictionary Transport](Web-HTTP-Guides-Compression_dictionary_transport--58551ba380.md) is a way of using a shared compression dictionary to reduce the transport size of HTTP responses rather than using the standard static dictionary in [Brotli compression](https://developer.mozilla.org/en-US/docs/Glossary/Brotli%20compression) or [Zstandard compression](https://developer.mozilla.org/en-US/docs/Glossary/Zstandard%20compression).

- [Available-Dictionary](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Available-Dictionary) *[experimental]*
  - : A browser can use this request header to indicate the best dictionary it has available for the server to use for compression.
- [Dictionary-ID](Web-HTTP-Reference-Headers-Dictionary-ID--d3bc116ea4.md) *[experimental]*
  - : Used when a browser already has a dictionary available for a resource and the server provided an `id` for the dictionary in the `Use-As-Dictionary` header.
    Requests for resources that can use the dictionary have an `Available-Dictionary` header and the server-provided dictionary `id` in the `Dictionary-ID` header.
- [Use-As-Dictionary](Web-HTTP-Reference-Headers-Use-As-Dictionary--5eb7c42b8f.md) *[experimental]*
  - : Lists the matching criteria that the dictionary can be used for in future requests.

### Privacy

- [DNT](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/DNT) *[deprecated]* [Upstream template: non-standard_inline]
  - : Request header that indicates the user's tracking preference (Do Not Track).
    Deprecated in favor of Global Privacy Control (GPC), which is communicated to servers using the [Sec-GPC](Web-HTTP-Reference-Headers-Sec-GPC--93e061dedb.md) header, and accessible to clients via [navigator.globalPrivacyControl](https://developer.mozilla.org/en-US/docs/Web/API/navigator/globalPrivacyControl).
- [Tk](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Tk) *[deprecated]* [Upstream template: non-standard_inline]
  - : Response header that indicates the tracking status that applied to the corresponding request. Used in conjunction with DNT.
- [Sec-GPC](Web-HTTP-Reference-Headers-Sec-GPC--93e061dedb.md) [Upstream template: non-standard_inline] *[experimental]*
  - : Indicates whether the user consents to a website or service selling or sharing their personal information with third parties.

### Security

- [Origin-Agent-Cluster](Web-HTTP-Reference-Headers-Origin-Agent-Cluster--e8a491f9a2.md) *[experimental]*
  - : Response header used to indicate that the associated [Document](../web-api/Web-API-Document--50ea3a2869.md) should be placed in an _origin-keyed [agent cluster](https://tc39.es/ecma262/#sec-agent-clusters)_.
    This isolation allows user agents to allocate implementation-specific resources for agent clusters, such as processes or threads, more efficiently.

### Server-sent events

- [NEL](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/NEL) *[experimental]*
  - : Defines a mechanism that enables developers to declare a network error reporting policy.

### Topics API

The Topics API provides a mechanism for developers to implement use cases such as interest-based advertising (IBA).
See the [Topics API](https://developer.mozilla.org/en-US/docs/Web/API/Topics_API) documentation for more information.

- [Observe-Browsing-Topics](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Observe-Browsing-Topics) *[experimental]* [Upstream template: non-standard_inline]
  - : Response header used to mark topics of interest inferred from a calling site's URL as observed in the response to a request generated by a feature that enables the Topics API.
- [Sec-Browsing-Topics](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Browsing-Topics) *[experimental]* [Upstream template: non-standard_inline]
  - : Request header that sends the selected topics for the current user along with the associated request, which are used by an ad tech platform to choose a personalized ad to display.

### Other

- [Early-Data](Web-HTTP-Reference-Headers-Early-Data--6ba930cbba.md) *[experimental]*
  - : Indicates that the request has been conveyed in TLS early data.
- [Idempotency-Key](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key) *[experimental]*
  - : Provides a unique key for `POST` and `PATCH` requests, allowing them to be made idempotent.
- [Set-Login](Web-HTTP-Reference-Headers-Set-Login--0358465266.md) *[experimental]*
  - : Response header sent by a federated identity provider (IdP) to set its login status, meaning whether any users are logged into the IdP on the current browser or not.
    This is stored by the browser and used by the [FedCM API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md).
- [Speculation-Rules](Web-HTTP-Reference-Headers-Speculation-Rules--94e845bce4.md) *[experimental]*
  - : Provides a list of URLs pointing to text resources containing [speculation rule](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) JSON definitions. When the response is an HTML document, these rules will be added to the document's speculation rule set.
- [Sec-Speculation-Tags](Web-HTTP-Reference-Headers-Sec-Speculation-Tags--f828ddb683.md) *[experimental]*
  - : Contains one or more tag values from the speculation rules that resulted in the speculation so a server can identify which rule(s) caused a speculation and potentially block them.
- [Supports-Loading-Mode](Web-HTTP-Reference-Headers-Supports-Loading-Mode--16981b6bd3.md) *[experimental]*
  - : Set by a navigation target to opt-in to using various higher-risk loading modes. For example, cross-origin, same-site [prerendering](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) requires a `Supports-Loading-Mode` value of `credentialed-prerender`.

## Non-standard headers

- [X-Forwarded-For](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For) [Upstream template: non-standard_inline]
  - : Identifies the originating IP addresses of a client connecting to a web server through an HTTP proxy or a load balancer.
- [X-Forwarded-Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Host) [Upstream template: non-standard_inline]
  - : Identifies the original host requested that a client used to connect to your proxy or load balancer.
- [X-Forwarded-Proto](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Proto) [Upstream template: non-standard_inline]
  - : Identifies the protocol (HTTP or HTTPS) that a client used to connect to your proxy or load balancer.
- [X-DNS-Prefetch-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-DNS-Prefetch-Control) [Upstream template: non-standard_inline]
  - : Controls DNS prefetching, a feature by which browsers proactively perform domain name resolution on both links that the user may choose to follow and URLs for items referenced by the document, including images, CSS, JavaScript, and so forth.
- [X-Robots-Tag](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Robots-Tag) [Upstream template: non-standard_inline]
  - : The [`X-Robots-Tag`](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) HTTP header is used to indicate how a web page is to be indexed within public search engine results. The header is equivalent to [`<meta name="robots">`](../web-html/Web-HTML-Reference-Elements-meta-name-robots--23d7c939f5.md) elements.

## Deprecated headers

- [Pragma](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Pragma) *[deprecated]*
  - : Implementation-specific header that may have various effects anywhere along the request-response chain. Used for backwards compatibility with HTTP/1.0 caches where the `Cache-Control` header is not yet present.
- [Warning](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Warning) *[deprecated]*
  - : General warning information about possible problems.

## See also

- [Wikipedia page on List of HTTP headers](https://en.wikipedia.org/wiki/List_of_HTTP_header_fields)
- [IANA registry](https://www.iana.org/assignments/http-fields)
- [HTTP Working Group](https://httpwg.org/specs/)
