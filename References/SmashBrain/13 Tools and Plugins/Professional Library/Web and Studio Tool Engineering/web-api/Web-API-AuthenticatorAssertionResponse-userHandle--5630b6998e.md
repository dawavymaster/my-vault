---
title: 'MDN — AuthenticatorAssertionResponse: userHandle property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/userHandle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4932a914c0d3bb952027b99bbbae0491af3a7867cde5f5c234003f822f968e16
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — AuthenticatorAssertionResponse: userHandle property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/userHandle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/authenticatorassertionresponse/userhandle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/authenticatorassertionresponse/userhandle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AuthenticatorAssertionResponse.userHandle`

## Reference text

*[secure context required]*

The **`userHandle`** read-only property of the [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) interface is an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) object providing an opaque identifier for the given user. Such an identifier can be used by the relying party's server to link the user account with its corresponding credentials and other data.

This value is specified as `user.id` in the options passed to the originating [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) call.

## Value

An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) object representing an identifier for the current user. This is not intended to be human-readable. The relying party should make sure that the `user.id` passed into the originating `create()` call does **not** contain any personally identifying information (for example user name, email, or phone number).

For [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) calls made with a non-empty `allowCredentials` properties, the returned `userHandle` may be null.

## Examples

See [Retrieving a public key credential](Web-API-CredentialsContainer-get--4a6d3e5087.md) for a detailed example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/userHandle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/userHandle)

## See also

- [CredentialsContainer.create()](Web-API-CredentialsContainer-create--c385dff349.md) that sets the value of this property
