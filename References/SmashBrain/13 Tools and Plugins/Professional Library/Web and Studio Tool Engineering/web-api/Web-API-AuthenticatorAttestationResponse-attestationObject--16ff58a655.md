---
title: 'MDN — AuthenticatorAttestationResponse: attestationObject property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAttestationResponse/attestationObject
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0166f14efe2a750c841e6554d20d5efeaf313864fb131ba82590aa520c005ddc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — AuthenticatorAttestationResponse: attestationObject property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) · [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [Authenticator data](Web-API-Web_Authentication_API-Authenticator_data--34975a4abb.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAttestationResponse/attestationObject) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/authenticatorattestationresponse/attestationobject/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/authenticatorattestationresponse/attestationobject/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AuthenticatorAttestationResponse.attestationObject`

## Reference text

*[secure context required]*

The **`attestationObject`** property of the
[AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) interface returns an
[ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the new public key, as well as signature over the
entire `attestationObject` with a private key that is stored in the
authenticator when it is manufactured.

As part of the [CredentialsContainer.create()](Web-API-CredentialsContainer-create--c385dff349.md) call, an authenticator will
create a new key pair as well as an `attestationObject` for that key pair. The public key
that corresponds to the private key that has created the attestation signature is well
known; however, there are various well-known attestation public key chains for different
ecosystems (for example, Android or TPM attestations).

## Value

After decoding the [CBOR](https://datatracker.ietf.org/doc/html/rfc8949) encoded
`ArrayBuffer`, the resulting JavaScript object will contain the following
properties:

- `authData`
  - : The [Authenticator data](Web-API-Web_Authentication_API-Authenticator_data--34975a4abb.md) for the operation. Note that in [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md), the `authenticatorData` is exposed as a property in a JavaScript object (see [AuthenticatorAssertionResponse.authenticatorData](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/authenticatorData)) while in [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md), the `authenticatorData` is a property in a [CBOR](https://datatracker.ietf.org/doc/html/rfc8949) map.

    The same [AuthenticatorAssertionResponse.authenticatorData](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/authenticatorData) field is used by both `AuthenticatorAttestationResponse` and by `AuthenticatorAssertionResponse`. When used in attestation, it contains an optional field, `attestedCredentialData`. This field is not included when used in the `AuthenticatorAssertionResponse`. The attestedCredentialData field contains the `credentialId` and `credentialPublicKey`.

- `fmt`
  - : A text string that indicates the format of the attStmt. The [WebAuthn specification defines a number of formats](https://w3c.github.io/webauthn/#sctn-defined-attestation-formats); however, formats may also be defined
    in other specifications and registered in an [IANA registry](https://w3c.github.io/webauthn/#sctn-att-fmt-reg). Formats
    defined by WebAuthn are:
    - `"packed"`
    - `"tpm"`
    - `"android-key"`
    - `"android-safetynet"`
    - `"fido-u2f"`
    - `"none"`

- `attStmt`
  - : An attestation statement that is of the format defined by `"fmt"`. For
    now, [see the WebAuthn specification for details on each format](https://w3c.github.io/webauthn/#sctn-defined-attestation-formats).

## Examples

See [Creating a public key credential](Web-API-CredentialsContainer-create--c385dff349.md) for a detailed example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAttestationResponse/attestationObject)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAttestationResponse/attestationObject)

## See also

- [CredentialsContainer.create()](Web-API-CredentialsContainer-create--c385dff349.md): the method used to create a statement with
  a cryptographic `challenge` which signature by the authenticator is contained in `attStmt`,
  with the specified `attestation` transport option.
