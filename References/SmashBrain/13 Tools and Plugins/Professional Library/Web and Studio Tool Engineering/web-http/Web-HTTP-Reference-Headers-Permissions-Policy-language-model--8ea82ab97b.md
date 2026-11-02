---
title: 'MDN — Permissions-Policy: language-model directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-model
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 924f917392d41b278bf84b52073f6a641c45f7cc51a169a063ab6227e5de11a5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
upstream_status:
- experimental
---

# MDN — Permissions-Policy: language-model directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) · [LanguageModel: availability() static method](../web-api/Web-API-LanguageModel-availability_static--6d20961a2c.md) · [Prompt API](../web-api/Web-API-Prompt_API--7c595ca0cc.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-model) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/language-model/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/language-model/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.language-model`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-model)

The HTTP [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header `language-model` directive controls access to the [Prompt API](../web-api/Web-API-Prompt_API--7c595ca0cc.md).

Specifically, where a defined policy blocks usage, the [LanguageModel.availability()](../web-api/Web-API-LanguageModel-availability_static--6d20961a2c.md) static method will return `unavailable`, and any attempts to call other `LanguageModel` methods will fail with a `NotAllowedError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).

## Syntax

```http
Permissions-Policy: language-model=<allowlist>;
```

- `<allowlist>`
  - : A list of origins for which permission is granted to use the feature. See [`Permissions-Policy` > Syntax](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

## Default policy

The default allowlist for `language-model` is `self`. The top-level browsing context and same-origin iframes are allowed access to the Prompt API by default.

## Examples

### Basic usage

SecureCorp Inc. wants to disallow `language-model` within all cross-origin iframes except those whose origin is `https://example.com`. It can do so by delivering the following HTTP response header to define a Permissions Policy:

```http
Permissions-Policy: language-model=(self "https://example.com")
```

SecureCorp Inc. must also include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on each `<iframe>` element where `language-model` is to be allowed:

```html
<iframe src="https://example.com/blue" allow="language-model"></iframe>
```

> [!NOTE]
> Specifying the `Permissions-Policy` header in this manner disallows `language-model` for other origins, even if they are allowed by the `<iframe>` `allow` attribute.

### Using the default policy

If an allowlist for `language-model` is not defined by a `Permissions-Policy` response header, user agents will apply the default allowlist `self`. In this mode, `language-model` is automatically allowed in the top-level browsing context and same-origin iframes, but not in cross-origin iframes.

To allow `language-model` in a cross-origin iframe, include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on the `<iframe>` element:

```html
<iframe src="https://other.com/blue" allow="language-model"></iframe>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-model)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-model)

## See also

- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
