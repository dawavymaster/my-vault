---
title: MDN — CredentialsContainer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 42fb0aca3f09b491f96e918d17f5b9d64064a2db1a523cc6744c47ba8774db13
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — CredentialsContainer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Credential Management API](Web-API-Credential_Management_API--5d32e0b588.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [CredentialsContainer: preventSilentAccess() method](Web-API-CredentialsContainer-preventSilentAccess--9ea3c93a0d.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credentialscontainer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credentialscontainer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CredentialsContainer`

## Reference text

*[secure context required]*

The **`CredentialsContainer`** interface of the [Credential Management API](Web-API-Credential_Management_API--5d32e0b588.md) exposes methods to request credentials and notify the user agent when events such as successful sign in or sign out happen. This interface is accessible from [Navigator.credentials](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/credentials).

## Instance properties

None.

## Instance methods

- [CredentialsContainer.create()](Web-API-CredentialsContainer-create--c385dff349.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a new [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential) instance based on the provided options, or `null` if no `Credential` object can be created. In exceptional circumstances, the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) may reject.
- [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential) instance that matches the provided parameters.
- [CredentialsContainer.preventSilentAccess()](Web-API-CredentialsContainer-preventSilentAccess--9ea3c93a0d.md)
  - : Sets a flag that specifies whether automatic log in is allowed for future visits to the current origin, then returns an empty [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). For example, you might call this, after a user signs out of a website to ensure that they aren't automatically signed in on the next site visit. Earlier versions of the spec called this method `requireUserMediation()`. See [Browser compatibility](#browser_compatibility) for support details.
- [CredentialsContainer.store()](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/store)
  - : Stores a set of credentials for a user, inside a provided [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential) instance and returns that instance in a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer)
