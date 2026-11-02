---
title: 'MDN — CredentialsContainer: create() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/create
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c1b9b0bd4cbd9dac7fd2fa28e671853d2cb482c5abd454e8eae0a05d5f2dd796
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 608
---

# MDN — CredentialsContainer: create() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) · [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/create) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credentialscontainer/create/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credentialscontainer/create/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CredentialsContainer.create`

## Reference text

*[secure context required]*

The **`create()`** method of the [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md) interface creates a new [credential](https://developer.mozilla.org/en-US/docs/Glossary/credential), which can then be stored and later retrieved using the [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) method. The retrieved credential can then be used by a website to authenticate a user.

This method supports three different types of credential:

- A password credential, which enables a user to sign in using a password.
- A federated credential, which enables a user to sign in using a federated identity provider.
- A public key credential, which enables a user to sign in with an authenticator such as a biometric reader built into the platform or a removable hardware token.

Note that the [Federated Credential Management API (FedCM)](Web-API-FedCM_API--a6e99dbfcf.md) supersedes the federated credential type.

## Syntax

```js-nolint
create()
create(options)
```

### Parameters

- `options` *[optional]*
  - : An object that contains options for the requested new `Credentials` object. It can contain the following properties:
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) object instance that allows an ongoing `create()` operation to be aborted. An aborted operation may complete normally (generally if the abort was received after the operation finished) or reject with an `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md).

    Each of the following properties represents a _credential type_ being created. One and only one of them must be specified:
    - `federated` *[optional]*
      - : A [FederatedCredentialInit](Web-API-FederatedCredentialInit--d431a547d4.md) object containing requirements for creating a federated identify provider credential.
    - `password` *[optional]*
      - : A [PasswordCredentialInit](Web-API-PasswordCredentialInit--f22239c431.md) object containing requirements for creating a password credential.
    - `publicKey` *[optional]*
      - : A [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) object containing requirements for creating a public key credential. Causes the `create()` call to request that the user agent creates new credentials via an authenticator — either for registering a new account or for associating a new asymmetric key pair with an existing account.

        > [!NOTE]
        > Usage of `create()` with the `publicKey` parameter may be blocked by a [publickey-credentials-create](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-publickey-credentia--6afe985b19.md) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set on your server.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with one of the following:

- A [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md), if the credential type was `federated`.
- A [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md), if the credential type was `password`.
- A [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md), if the credential type was `publicKey`.

If no credential object can be created, the promise resolves with `null`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : In the case of a [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md) creation request, `id`, `origin`, or `password` were not provided (empty).
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Possible causes include:
    - Usage was blocked by a [publickey-credentials-create](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-publickey-credentia--6afe985b19.md) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
    - The function is called cross-origin but the iframe's [`allow`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute does not set an appropriate [publickey-credentials-create](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-publickey-credentia--6afe985b19.md) policy.
    - The function is called cross-origin and the `<iframe>` does not have [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation).
    - The function tried to create a [discoverable credential](Web-API-Web_Authentication_API--e5a825c82d.md) ([`residentKey`](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) is set to `required` in the `create()` call's [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) option), but the user does not have an authenticator that supports discoverable credentials.
- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The operation was aborted.

## Examples

### Creating a password credential

This example creates a password credential from a [PasswordCredentialInit](Web-API-PasswordCredentialInit--f22239c431.md) object.

```js
const credInit = {
  id: "serpent1234", // "username" in a typical username/password pair
  name: "Serpentina", // display name for credential
  origin: "https://example.org",
  password: "the last visible dog",
};

const makeCredential = document.querySelector("#make-credential");

makeCredential.addEventListener("click", async () => {
  const cred = await navigator.credentials.create({
    password: credInit,
  });
  console.log(cred.name);
  // Serpentina
  console.log(cred.id);
  // serpent1234
  console.log(cred.password);
  // the last visible dog
});
```

### Creating a federated credential

This example creates a federated credential from a [FederatedCredentialInit](Web-API-FederatedCredentialInit--d431a547d4.md) object.

```js
const credInit = {
  id: "1234",
  name: "Serpentina",
  origin: "https://example.org",
  protocol: "openidconnect",
  provider: "https://provider.example.org",
};

const makeCredential = document.querySelector("#make-credential");

makeCredential.addEventListener("click", async () => {
  const cred = await navigator.credentials.create({
    federated: credInit,
  });
  console.log(cred.name);
  console.log(cred.provider);
});
```

### Creating a public key credential

This example creates a public key credential from a [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) object.

```js
const publicKey = {
  challenge: challengeFromServer,
  rp: { id: "acme.com", name: "ACME Corporation" },
  user: {
    id: new Uint8Array([79, 252, 83, 72, 214, 7, 89, 26]),
    name: "jamiedoe",
    displayName: "Jamie Doe",
  },
  pubKeyCredParams: [{ type: "public-key", alg: -7 }],
};

const publicKeyCredential = await navigator.credentials.create({ publicKey });
```

The `create()` call, if successful, returns a promise that resolves with a [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) object instance, representing a public key credential that can later be used to authenticate a user via a WebAuthn [get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call. Its [PublicKeyCredential.response](Web-API-PublicKeyCredential-response--14338d1d89.md) property contains an [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) object providing access to several useful pieces of information including the authenticator data, public key, transport mechanisms, and more.

```js
navigator.credentials.create({ publicKey }).then((publicKeyCredential) => {
  const response = publicKeyCredential.response;

  // Access attestationObject ArrayBuffer
  const attestationObj = response.attestationObject;

  // Access client JSON
  const clientJSON = response.clientDataJSON;

  // Return authenticator data ArrayBuffer
  const authenticatorData = response.getAuthenticatorData();

  // Return public key ArrayBuffer
  const pk = response.getPublicKey();

  // Return public key algorithm identifier
  const pkAlgo = response.getPublicKeyAlgorithm();

  // Return permissible transports array
  const transports = response.getTransports();
});
```

Some of this data will need to be stored on the server for future authentication operations against this credential — for example the public key, the algorithm used, and the permissible transports.

> [!NOTE]
> See [Creating a key pair and registering a user](Web-API-Web_Authentication_API--e5a825c82d.md) for more information about how the overall flow works.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/create)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/create)
