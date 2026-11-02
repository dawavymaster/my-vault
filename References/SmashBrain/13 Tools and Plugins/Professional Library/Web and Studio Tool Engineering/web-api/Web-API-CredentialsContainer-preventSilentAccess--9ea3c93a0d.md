---
title: 'MDN — CredentialsContainer: preventSilentAccess() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/preventSilentAccess
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b9274d7549825dc88bf11539530bab8e3e916375ac3dcc9016bc965384e2b01e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — CredentialsContainer: preventSilentAccess() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/preventSilentAccess) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credentialscontainer/preventsilentaccess/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credentialscontainer/preventsilentaccess/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CredentialsContainer.preventSilentAccess`

## Reference text

*[secure context required]*

The **`preventSilentAccess()`** method of the [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md) interface sets a flag that specifies whether automatic log in is allowed for future visits to the current origin, then returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `undefined`.
For example, you might call this, after a user signs out of a website to ensure that they aren't automatically signed in on the next site visit.
Mediation varies by origin, and is an added check point of browser stored credentials, informing a user of an account login status. This method is typically called after a user signs out of a website, ensuring this user's login information is not automatically passed on the next site visit.

When using a [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md), this method generally has no effect; such authenticators typically require user interaction. However, it _is possible_ that certain authenticators may be excluded, which could otherwise have operated silently.

Earlier versions of the spec called this method `requireUserMediation()`.
The [Browser compatibility](Web-API-CredentialsContainer--46972f8ef5.md) section has support details.

## Syntax

```js-nolint
preventSilentAccess()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `undefined`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/preventSilentAccess)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/preventSilentAccess)
