---
title: MDN — Server Side Request Forgery (SSRF)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/SSRF
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b02dda87b5490af9c291b3f4cd4453ca1b133c68bfe22e03eb13648e89fbd0c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 437
---

# MDN — Server Side Request Forgery (SSRF)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/SSRF) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/ssrf/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/ssrf/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**Server‑Side Request Forgery (SSRF)** is a vulnerability that allows an attacker to make network requests to arbitrary destinations. SSRF makes these requests originate from within a server itself, which typically has broader access than an external client.

This can enable an attacker to access sensitive resources or to perform other unauthorized actions.

## Example scenario

Suppose your application has an endpoint that fetches images from a provided URL:

```http
GET /fetch-image?url=https://example.com/image.png
```

The server has access to the company's intranet.

If the server does not validate the URL parameter is given, then the client can extract sensitive data by passing intranet URLs to the API:

```js
fetch("https://example.org/fetch-image?url=http://localhost:443/admin/org.png");
```

Although the client could not access `http://localhost:443/` directly, the server can, and the server relays the response to the client.

The client doesn't have to make HTTP requests: it might be able to use the `file://` protocol:

```js
fetch("https://example.org/fetch-image?url=file:///etc/passwd");
```

In these cases the attacker could get access to sensitive data. Sometimes the attacker does not get the response body, but in this case it can still cause problems:

- By forcing the server to make many requests an attacker can execute a [Denial of Service (DoS)](https://developer.mozilla.org/en-US/docs/Glossary/Denial%20of%20Service) attack.
- By examining the status code returned by the server or the time taken to execute requests, the attacker may infer sensitive information about the target.

Attackers may use redirects or redirect chains to evade validation. For example, they could own a domain `https://evilexample.org/redirect` and all that host does is to redirect to `http://localhost:443/` or other (internal) URLs potentially bypassing input validation.

```js
fetch("https://example.org/fetch-image?url=https://evilexample.org/redirect");
```

## Defenses against SSRF

Mitigating SSRF vulnerabilities requires multiple defense strategies combining input validation, careful response handling, and a secure network architecture. Some key approaches include:

### Input validation and allow-listing

Restrict the URLs that the server API will use. For example, the `fetch-image` service discussed above could specify an allow list containing the expected domains:

```js
const ALLOWED_DOMAINS = ["https://api.example.com", "https://cdn.example.com"];
```

### Blocking protocols and URL schemes

Ensure only specific URL schemes are allowed. Most likely only allowing `https://` is enough for regular web applications.

### Redirect validation

Do not follow redirects automatically and also enforce input validation and/or allow-listing to redirected URLs. Limit redirect chains.

### Least privilege and isolation

Ensure the service making outbound requests does not run with any more privileges than it needs, and avoid co-locating request-capable services with sensitive internal services.

## Defense summary checklist

- Review all features that fetch resources and validate or allow-list user inputs.
- Block all protocols except for HTTPS.
- Beware of URL redirections and limit redirect chains.
- Apply the principle of least privilege for server network permissions: ideally servers should not have unrestricted access to internal networks unless required.
- Log and monitor requests.

## See also

- [Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
