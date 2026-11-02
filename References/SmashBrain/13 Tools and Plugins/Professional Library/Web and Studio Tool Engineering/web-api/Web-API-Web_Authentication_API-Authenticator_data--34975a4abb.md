---
title: MDN — Authenticator data
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API/Authenticator_data
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 524c7d901788d57e61647c2ba3c92556c8c4f10fc6ee5e8b8984a0e64d5eb284
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 746
---

# MDN — Authenticator data

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) · [PublicKeyCredential: getClientExtensionResults() method](Web-API-PublicKeyCredential-getClientExtensionResults--b400c0951d.md) · [Web Authentication extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API/Authenticator_data) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_authentication_api/authenticator_data/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_authentication_api/authenticator_data/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API/Authenticator_data)

The authenticator data structure contains information from the authenticator about the processing of a credential creation or authentication request — such as the Relying Party ID Hash (`rpIdHash`), a signature counter, test of user presence, user verification flags, and any extensions processed by the authenticator. This page explains what is contained in the data structure.

## Accessing authenticator data

Authenticator data is made available to the browser as an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), and can be accessed in multiple ways. The two most convenient are:

- Via the [PublicKeyCredential.response.getAuthenticatorData()](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAttestationResponse/getAuthenticatorData) method made available on the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) returned from a successful [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) (credential creation) call.
- In the [PublicKeyCredential.response.authenticatorData](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/authenticatorData) property made available on the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) returned from a successful [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) (authentication) call.

## Data structure

An authenticator data [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) is at least 37 bytes in length, and contains the following fields:

- **rpIdHash** (32 bytes)
  - : The SHA-256 hash of the [Relying Party ID](https://w3c.github.io/webauthn/#relying-party-identifier) that the credential is scoped to. The server will ensure that this hash matches the SHA256 hash of its own relying party ID in order to prevent phishing or other [manipulator in the middle (MITM)](../web-security/Web-Security-Attacks-MITM--27dd614a85.md) attacks.
- **flags** (1 bytes)
  - : A bitfield that indicates various attributes that were asserted by the authenticator. The bits are as follows, where Bit 0 is the least significant bit and all bits not specifically mentioned below are "reserved for future use":
    - Bit 0, User Presence (UP): If set (i.e., to `1`), the authenticator validated that the user was present through some Test of User Presence (TUP), such as touching a button on the authenticator.
    - Bit 2, User Verification (UV): If set, the authenticator verified the actual user through a biometric, PIN, or other method.
    - Bit 3, Backup Eligibility (BE): If set, the public key credential source used by the authenticator to generate an assertion is backup-eligible. This means that it can be backed up in some fashion (for example via cloud or local network sync) and as such may become present on an authenticator other than its generating authenticator. Backup-eligible credential sources are therefore also known as multi-device credentials.
    - Bit 4, Backup State (BS): If set, the public key credential source is currently backed up (see Bit 3 for context).
    - Bit 6, Attested Credential Data (AT): If set, the attested credential data will immediately follow the first 37 bytes of this `authenticatorData`.
    - Bit 7, Extension Data (ED): If set, extension data is present. Extension data will follow attested credential data if it is present, or will immediately follow the first 37 bytes of the `authenticatorData` if no attested credential data is present.

- **signCount** (4 bytes)
  - : A signature counter, if supported by the authenticator (set to 0 otherwise). Servers may optionally use this counter to detect authenticator cloning.
- **attestedCredentialData** (variable length)
  - : The credential that was created. This is only present during a [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) call. This is a sequence of bytes with the following format:
    - **AAGUID** (16 bytes): The Authenticator Attestation Globally Unique Identifier, a unique number that identifies the model of the authenticator (not the specific instance of the authenticator). A relying party can use this to find out the characteristics of the authenticator by looking up its metadata statement via the [FIDO metadata service](https://fidoalliance.org/metadata/). This is relevant in certain situations such as enterprise deployments or where regulatory requirements dictate a certain type of authenticator be used; it should be ignored otherwise.

    - **_credentialIdLength_** (2 bytes): The length of the credential ID that immediately follows these bytes.
    - **_credentialId_** (variable length): A unique identifier for this credential so that it can be requested for future authentications. The credential is "_credentialIdLength_" bytes long.
    - **credentialPublicKey** (variable length): A [COSE](https://datatracker.ietf.org/doc/html/rfc8152)-encoded public key. This public key will be stored on the server associated with a user's account and be used for future authentications. Relying parties can retrieve the DER-encoded form of it without parsing the COSE-encoded authenticator data via the [AuthenticatorAttestationResponse.getPublicKey()](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAttestationResponse/getPublicKey) method.

- **extensions** (variable length)
  - : An optional [CBOR](https://datatracker.ietf.org/doc/html/rfc7049) map containing the response outputs from extensions processed by the authenticator

    Extensions are optional and different browsers may recognize different extensions. Processing extensions is always optional for the browser: if a browser does not recognize a given extension, it will just ignore it. For information on using extensions, and which ones are supported by which browsers, see [Web Authentication extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md).

    > [!NOTE]
    > The authenticator data only contains the results from extensions processed by the authenticator. The results from extensions processed by the browser (client) can be accessed via [PublicKeyCredential.getClientExtensionResults](Web-API-PublicKeyCredential-getClientExtensionResults--b400c0951d.md).

## See also

[Authenticator data definition in the WebAuthn specification](https://w3c.github.io/webauthn/#sctn-authenticator-data)
