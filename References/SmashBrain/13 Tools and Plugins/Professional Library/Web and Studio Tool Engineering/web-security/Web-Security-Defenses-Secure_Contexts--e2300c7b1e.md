---
title: MDN — Secure contexts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34d362549bf0228732eea6025f614c05da3615fd9cfcffdf78e163bf48ab2996
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 582
---

# MDN — Secure contexts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Manipulator in the Middle (MITM)](Web-Security-Attacks-MITM--27dd614a85.md) · [Features restricted to secure contexts](Web-Security-Defenses-Secure_Contexts-features_restricted_to_secu--6e5a415986.md) · [Transport Layer Security (TLS)](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/secure_contexts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/secure_contexts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

A **secure context** is an environment such as a `Window` or `Worker` which meets a defined standard of authentication and confidentiality. Many Web APIs and features are accessible only in a secure context.

The canonical definition of a secure context, along with the rationale for restricting some web platform features to secure contexts, is given in the [Secure Contexts](https://w3c.github.io/webappsec-secure-contexts/) specification.

## Why should some features be restricted?

Some APIs on the web are very powerful, giving an attacker the ability to do the following and more:

- Invade a user's privacy.
- Get low-level access to a user's computer.
- Get access to data such as user credentials.

If these APIs were available to content that was not delivered over a secure connection, then a [manipulator in the middle (MITM)](Web-Security-Attacks-MITM--27dd614a85.md) attacker would be able to access them.

## When is a context considered secure?

To a first approximation:

- Documents are secure contexts when their resources are delivered over an [HTTPS](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md) connection, or are delivered from a loopback (local) address. Framed documents must also be embedded in a document which is itself a secure context.

- Workers are secure contexts when they are created by a secure context.

### Top-level documents

Top-level documents provide a secure context when their URL is a [potentially trustworthy URL](#potentially_trustworthy_urls).

For example:

| URL                             | Secure                      |
| ------------------------------- | --------------------------- |
| `https://example.com`           | ✅ Secure (`https` URL)     |
| `http://localhost`              | ✅ Secure (`localhost` URL) |
| `file:///path/to/resource.html` | ✅ Secure (`file` URL)      |
| `http://example.com`            | ❌ Not secure (`http` URL)  |

### Framed documents

Documents in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) provide a secure context when they are delivered from a [potentially trustworthy URL](#potentially_trustworthy_urls), and are themselves embedded in a secure context.

The means that if a top-level document from `http://example.com` embeds an `<iframe>` whose document is `https://example.com`, then the embedded document is _not_ a secure context.

| iframe URL            | Parent document URL   | Secure context |
| --------------------- | --------------------- | -------------- |
| `https://example.com` | `https://example.com` | ✅ Secure      |
| `http://example.com`  | `https://example.com` | ❌ Not secure  |
| `https://example.com` | `http://example.com`  | ❌ Not secure  |

### Workers

#### Dedicated workers

Dedicated workers provide a secure context when their owner is a secure context.

#### Shared workers

Shared workers follow the same rules as dedicated workers.

In addition:

- If a shared worker is a secure context, then only other secure contexts may attach to it.
- If a shared worker is a non-secure context, then only other non-secure contexts may attach to it.

#### Service workers and worklets

Only secure contexts are allowed to register service workers, so service workers are always secure contexts.

## Potentially trustworthy URLs

A URL is potentially trustworthy if any of the following apply:

- Its value is `about:blank` or `about:srcdoc`
- Its scheme is `data`
- Its [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) is a [potentially trustworthy origin](#potentially_trustworthy_origins).

## Potentially trustworthy origins

An origin is potentially trustworthy if has:

- A scheme of `https`, `wss`, or `file`.
- A host value of `127.0.0.0/8` or `::1/128`
- A host value of `localhost` or `localhost.`
- A host value ending with `.localhost` or `.localhost.`
- A scheme that the browser considers to be authenticated

This is essentially intended to capture: origins that use a secure transport across the network, local origins, and origins that the browser considers authenticated for some other reason (for example, those used by browser extensions).

## Feature detection

Pages can check whether they are in a secure context or not by using the [Window.isSecureContext](https://developer.mozilla.org/en-US/docs/Web/API/Window/isSecureContext) or [WorkerGlobalScope.isSecureContext](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/isSecureContext) property.

```js
if (window.isSecureContext) {
  // Page is a secure context so service workers are now available
  navigator.serviceWorker.register("/offline-worker.js").then(() => {
    // …
  });
}
```

## See also

- [Platform features restricted to secure contexts](Web-Security-Defenses-Secure_Contexts-features_restricted_to_secu--6e5a415986.md) — a list of the features available only in secure contexts
- [Window.isSecureContext](https://developer.mozilla.org/en-US/docs/Web/API/Window/isSecureContext) and [WorkerGlobalScope.isSecureContext](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/isSecureContext)
- <https://permission.site> — A site that allows you to check what API permission checks your browser employs, over HTTP and HTTPS
