---
title: 'MDN — Permissions-Policy: deferred-fetch directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/deferred-fetch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cc05234dc87385995cb0fd575bd84945294833814fa73896188bbf18f835222f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 428
upstream_status:
- experimental
---

# MDN — Permissions-Policy: deferred-fetch directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [Using Deferred Fetch](../web-api/Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) · [Window: fetchLater() method](../web-api/Web-API-Window-fetchLater--a7ee7fe3c7.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) · [Permissions-Policy: deferred-fetch-minimal directive](Web-HTTP-Reference-Headers-Permissions-Policy-deferred-fetch-mini--269d3498c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/deferred-fetch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/deferred-fetch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/deferred-fetch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.deferred-fetch`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/deferred-fetch)

The **`deferred-fetch`** [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directive is part of the [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md).

This directive, along with [deferred-fetch-minimal](Web-HTTP-Reference-Headers-Permissions-Policy-deferred-fetch-mini--269d3498c5.md), determines how the overall 640KiB quota limit is distributed between the top-level origin and its cross-origin subframes. By default, the top-level origin is granted 512KiB, and each cross-origin subframe is granted 8KiB out of the rest of the 128KiB. The `deferred-fetch` Permissions Policy can allow sub-frame origins to be granted a larger 64KiB quota out of the top-level 512KiB quota in place of the 8KiB minimal quota they would otherwise receive by default.

See [`fetchLater()` quotas](../web-api/Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) for more details and examples.

## Syntax

```http
Permissions-policy: deferred-fetch=(self)
Permissions-policy: deferred-fetch=(self <url-list>)
Permissions-policy: deferred-fetch=(<url-list>)
```

- `<url-list>`
  - : A space-separated list of origins (each of which is given in quotation marks) which are granted a higher quota of 64KiB taken from the parent's main quota. The 64KiB quota is taken at the time the subframe is created.

A cross-origin subframe can grant `deferred-fetch` to one of its cross-origin subframe descendants, delegating its entire quota. This only works if none of the quota is currently being used.

Permissions Policy checks are not discernible from quota checks. Calling `fetchLater()` will throw a `QuotaExceededError` both if the quota is actually exceeded and if the quota was restricted for that origin via a Permissions Policy.

## Default policy

The default allowlist for `deferred-fetch` is `self`.

## Examples

See [`fetchLater()` quotas](../web-api/Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) for more examples.

### Using up the minimal quota

```http
Permissions-Policy: deferred-fetch=(self "https://b.com")
```

1. A subframe of `b.com` receives 64KiB upon creation, from the top-level's 512KiB limit.
2. A subframe of `c.com` is not listed and so receives 8KiB upon creation from the 128KiB shared limit.
3. 15 more subframes of different origins would receive 8KiB upon creation (similar to `c.com`).
4. The next subframe would not be granted any quota.
5. If one of the subframes is removed, its deferred fetches will be sent.
6. The next subframe would receive an 8KiB quota, as there is quota available again.

## Revoking the minimal quota altogether

```http
Permissions-Policy: deferred-fetch=(self "https://b.com")
Permissions-Policy: deferred-fetch-minimal=()
```

1. A subframe of `b.com` receives 64KiB upon creation.
2. A subframe of `c.com` receives no quota upon creation.
3. The top-level document and its same-origin descendants can use up to the full 640KiB, but that is reduced to 574KiB if a `b.com` subframe is created.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/deferred-fetch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/deferred-fetch)

## See also

- [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md)
- [window.fetchLater()](../web-api/Web-API-Window-fetchLater--a7ee7fe3c7.md)
- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
