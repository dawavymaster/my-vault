---
title: 'MDN — HTTP: Hypertext Transfer Protocol'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5e9df2c41e61d368b55882f54221e896aee6c18e8c3a083c85a0a73ed40a7a30
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1916
---

# MDN — HTTP: Hypertext Transfer Protocol

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md) · [Browser detection using the user agent string (UA sniffing)](Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [Content Security Policy (CSP)](Web-HTTP-Guides-CSP--5295cefa75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

**HTTP** is an [application-layer](https://en.wikipedia.org/wiki/Application_Layer) protocol for transmitting hypermedia documents, such as HTML.
It was designed for communication between web browsers and web servers, but it can also be used for other purposes, such as machine-to-machine communication, programmatic access to APIs, and more.

HTTP follows a classical [client-server model](https://en.wikipedia.org/wiki/Client%E2%80%93server_model), with a client opening a connection to make a request, then waiting until it receives a response from the server.
HTTP is a [stateless protocol](https://en.wikipedia.org/wiki/Stateless_protocol), meaning that the server does not keep any session data between two requests, although the later addition of [cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) adds state to some client-server interactions.

## Guides

HTTP is an extensible protocol that relies on concepts like resources and Uniform Resource Identifiers (URIs), a basic message structure, and client-server communication model.
On top of these concepts, numerous extensions have been developed over the years that add functionality and updated semantics, including additional HTTP methods and headers.

The [HTTP guides](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides) are listed in order from general overviews to specialized, use-case-driven topics.
Beginners are encouraged to start with the foundational guides before exploring more focused articles.

- [Overview of HTTP](Web-HTTP-Guides-Overview--8a9d1372e8.md)
  - : The basic features of HTTP, what it can do, its intended use in web architecture, and its position in the protocol stack.
- [Evolution of HTTP](Web-HTTP-Guides-Evolution_of_HTTP--172d46ef93.md)
  - : HTTP was created in the early 1990s and has been extended several times.
    This article goes through its history and describes HTTP/0.9, HTTP/1.0, HTTP/1.1, through HTTP/2 and HTTP/3, as well as novelties introduced over the years.
- [A typical HTTP session](Web-HTTP-Guides-Session--2155648a35.md)
  - : Describes the flow of an HTTP session, from establishing a connection, sending a request, to receiving a response.
- [HTTP messages](Web-HTTP-Guides-Messages--c4b55980c7.md)
  - : HTTP messages transmitted as requests and responses have a defined structure.
    This article describes this general structure, its purpose, and the different types of messages.
- [MIME types](Web-HTTP-Guides-MIME_types--58888ec1a1.md)
  - : Since HTTP/1.0, different types of content can be transmitted.
    This article explains how this is accomplished using the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header and the MIME standard.
    A shortlist of common types used by web developers can be found in [Common MIME types](Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md).
- [Compression in HTTP](Web-HTTP-Guides-Compression--7d1f8d29d4.md)
  - : Browsers and servers compress their messages before sending them over the network to reduce the amount of data that needs to be transmitted, improving transfer speed and bandwidth utilization.
- [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md)
  - : Caching is a highly important mechanism for delivering fast experiences on the Web and for efficient use of resources.
    This article describes different methods of caching and how to use HTTP headers to control them.
- [HTTP authentication](Web-HTTP-Guides-Authentication--bdf8c0d663.md)
  - : Authentication is a way to verify the identity of a client when making requests to a server.
    It ensures that only authorized users or systems can access certain resources.
- [Using HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md)
  - : Although HTTP is a stateless protocol, a server can send a [Set-Cookie](Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) header with the response.
    The client then returns the cookie's value with every subsequent request to the server in the form of a [Cookie](Web-HTTP-Reference-Headers-Cookie--9a086dc7d9.md) request header.
    This adds the ability to store and exchange a small amount of data which effectively adds state to some client-server interactions.
- [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md)
  - : URL redirection, also known as URL forwarding, is a technique to give more than one URL address to a page, a form, a whole website, or a web application.
    HTTP has a special kind of response, called an HTTP redirect, for this operation.
- [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md)
  - : In conditional requests, the outcome of a request depends on the value of a validator in the request.
    This method is used heavily in [caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) and use cases such as resuming a download, preventing lost updates when modifying a document on the server, and more.
- [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md)
  - : A range request asks the server to send a specific part (or parts) of a resource back to a client instead of the full resource.
    Range requests are useful for cases when a client knows they need only part of a large file, or for cases where an application allows the user to pause and resume a download.
- [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)
  - : HTTP defines a set of message headers, starting with [`Accept`](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) as a way for a browser to announce the format, language, or encoding it prefers.
    This article explains how this advertisement happens, how the server is expected to react, and how it chooses the most adequate response to a request.
- [Connection management in HTTP/1.x](Web-HTTP-Guides-Connection_management_in_HTTP_1-x--0a257e172a.md)
  - : HTTP/1.1 was the first version of HTTP to support persistent connections and pipelining.
    This article explains both concepts, including the pros and cons of each.
- [Protocol upgrade mechanism](Web-HTTP-Guides-Protocol_upgrade_mechanism--88c63f8672.md)
  - : HTTP/1.1 provides a mechanism to upgrade an already-established connection to a different protocol using the [Upgrade](Web-HTTP-Reference-Headers-Upgrade--d06c91b239.md) header.
    A client can upgrade a connection from HTTP/1.1 to HTTP/2, or an HTTP(S) connection to a [WebSocket](../web-api/Web-API-WebSocket--6fd54fcb38.md) (`ws` / `wss`).
- [Proxy servers and tunneling](Web-HTTP-Guides-Proxy_servers_and_tunneling--977f9021ff.md)
  - : A proxy can be on the user's local computer, or anywhere between the user's computer and a destination server on the Internet.
    This page outlines some basics about proxies and introduces a few configuration options.
- [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)
  - : Client Hints are a set of response headers that a server can use to proactively request information from a client about the device, network, user, and user-agent-specific preferences.
    The server can then determine which resources to send, based on the information that the client chooses to provide.
- [Network Error Logging](Web-HTTP-Guides-Network_Error_Logging--0296d7d5c5.md) *[experimental]*
  - : Network Error Logging is a mechanism that can be configured via the `NEL` HTTP response header.
    This experimental header allows websites and applications to opt-in to receive reports about failed (or even successful) network fetches from supporting browsers.
- [Browser detection using the user agent](Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md)
  - : It's very rarely a good idea to use user agent sniffing to detect a browser, but there are edge cases that require it.
    This document will guide you in doing this as correctly as possible when this is necessary, with an emphasis on considerations to make before embarking on this route.

### Security and privacy

- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
  - : Permissions Policy provides mechanisms for web developers to explicitly declare what functionality can and cannot be used on a website.
    You define a set of "policies" that restrict what APIs the site's code can access or modify the browser's default behavior for certain features.
- [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md)
  - : Cross-site HTTP requests are requests for resources from a different domain than that of the resource making the request.
    Web pages today very commonly load cross-site resources, for example, a page 'Domain A' (`http://domaina.example/`) requests an image on 'Domain B' (`http://domainb.foo/image.jpg`) via the `img` element.
    CORS allows web developers to control how their site reacts to cross-site requests.
- [Content Security Policy (CSP)](Web-HTTP-Guides-CSP--5295cefa75.md)
  - : CSP allows website administrators to use the [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) response header to control which resources the client is allowed to load for a given page.
    The CSP guide describes the overall Content Security Policy mechanism which helps detect and mitigate certain types of attacks, including Cross-Site Scripting (XSS) and data injection attacks.
- [Cross-Origin Resource Policy (CORP)](../web-security/Web-Security-Practical_implementation_guides-CORP--9c3d4b0c80.md)
  - : CORP lets websites and applications opt in to protection against specific requests from other origins (such as those issued with elements like `<script>` and `<img>`), to mitigate speculative side-channel attacks.
- [Mozilla web security guidelines](https://infosec.mozilla.org/guidelines/web_security)
  - : A collection of tips to help operational teams with creating secure web applications.

### Related resources

- [URIs](../web-uri/Web-URI--bf798014c0.md)
  - : Uniform Resource Identifiers (URIs) are used to describe and locate resources on the web and are an essential component in HTTP requests.
- [Configuring servers for Ogg media](../web-media/Web-Media-Guides-Formats-Configuring_servers_for_Ogg_media--f5bc6373c4.md)
  - : This guide covers a few server configuration changes that may be necessary for your web server to correctly serve Ogg media files.
    This information may also be useful if you encounter other media types your server isn't already configured to recognize.

## Tools & resources

Helpful tools and resources for understanding and debugging HTTP.

- [Firefox Developer Tools](https://firefox-source-docs.mozilla.org/devtools-user/index.html)
  - : [Network monitor](https://firefox-source-docs.mozilla.org/devtools-user/network_monitor/index.html)
- [HTTP Observatory](https://developer.mozilla.org/en-US/observatory)
  - : A project designed to help developers, system administrators, and security professionals configure their sites safely and securely.
- [RedBot](https://redbot.org/)
  - : Tools to check your cache-related headers.
- [nghttp2](https://github.com/nghttp2/nghttp2)
  - : An HTTP/2 client, server and proxy implementation written in C with load test and benchmarking tools and an HPACK encoder and decoder.
- [curl](https://github.com/curl/curl)
  - : A command-line tool for transferring data specified with URL syntax.
    Supports HTTP, HTTPS, WS, WSS, among many other protocols.
- [How Browsers Work (2011)](https://web.dev/articles/howbrowserswork)
  - : A very comprehensive article on browser internals and request flow through HTTP protocol.

## Reference

The [HTTP reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference) documentation contains detailed information about headers, request methods, status responses, and lists relevant specifications and standards documents.

- [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
  - : Message headers are used to send metadata about a resource or an HTTP message, and to describe the behavior of the client or the server.
- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
  - : Request methods indicate the purpose of the request and what is expected if the request is successful.
    The most common methods are [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) and [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) for retrieving and sending data to servers, respectively, but there are other methods which serve different purposes.
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
  - : Response status codes indicate the outcome of a specific HTTP request.
    Responses are grouped in five classes: informational, successful, redirections, client errors, and server errors.
- [HTTP resources and specifications](Web-HTTP-Reference-Resources_and_specifications--9168436764.md)
  - : This page lists relevant resources about HTTP since it was first specified in the early 1990s.

The following subsections are also notable:

- [CSP directives](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
  - : The [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP) response header allows website administrators to specify which resources the user agent is allowed to load for a given page.
    This section lists directives that can be used in a CSP header, with individual documentation pages that describe how the directives work and how to use them.
- [Permissions-Policy directives](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)
  - : The [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) response header provides a mechanism to allow or deny the use of browser features in a document or within any [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element in the document.
    This section lists directives that can be used in a Permissions-Policy header, with individual documentation pages that describe how the directives work and how to use them.
