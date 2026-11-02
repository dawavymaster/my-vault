---
title: 'MDN — CredentialsContainer: get() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/get
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 36b191b2197589b186e63d276f2a597aee6f95ba1bf93d1c0021d3ef47a6f340
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1563
---

# MDN — CredentialsContainer: get() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [AbortSignal: timeout() static method](Web-API-AbortSignal-timeout_static--dec8c5f63b.md) · [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) · [Credential types](Web-API-Credential_Management_API-Credential_types--ea60eaaa68.md) · [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/get) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credentialscontainer/get/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credentialscontainer/get/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CredentialsContainer.get`

## Reference text

*[secure context required]*

The **`get()`** method of the [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a single [credential](https://developer.mozilla.org/en-US/docs/Glossary/credential), which can then be used to authenticate a user to a website.

The method accepts a single optional `options` argument, which may include:

- A `mediation` property indicating how and whether the user should be asked to participate in the operation.
  This controls, for example, whether the site can silently sign a user in using a stored credential.
- A `signal` property enabling the operation to be canceled using an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).
- One or more properties — `password`, `federated`, `identity`, `otp`, `publicKey` — which indicate the [types of credential](Web-API-Credential_Management_API-Credential_types--ea60eaaa68.md) being requested. If set, the values of these properties include any parameters that the browser needs in order to find an appropriate credential of the requested type.

The API always fulfills with a single credential or `null`. If multiple credentials are available and user mediation is allowed, then the browser will ask the user to select a single credential.

## Syntax

```js-nolint
get()
get(options)
```

### Parameters

- `options` *[optional]*
  - : An object that contains options for the request. It can contain the following properties:
    - `mediation` *[optional]*
      - : A string indicating how the user is involved in retrieving the credential. The value can be one of the following:
        - `"conditional"`
          - : Discovered credentials are presented to the user in a non-modal dialog box along with an indication of the origin requesting credentials. In practice, this means autofilling available credentials; see [Autofill UI](Web-API-Web_Authentication_API--e5a825c82d.md) for more details of how this is used.

        - `"optional"`
          - : If credentials can be handed over for a given operation without user mediation, they will be, enabling automatic reauthentication without user mediation. If user mediation is required, then the user agent will ask the user to authenticate. This value is intended for situations where you have reasonable confidence that a user won't be surprised or confused at seeing a login dialog box — for example on a site that doesn't automatically log users in, when a user has just clicked a "Login/Signup" button.

        - `"required"`
          - : The user will always be asked to authenticate. This value is intended for situations where you want to force user authentication — for example if you want a user to reauthenticate when a sensitive operation is being performed (like confirming a credit card payment), or when switching users.

        - `"silent"`
          - : The user will not be asked to authenticate. The user agent will automatically reauthenticate the user and log them in if possible. If consent is required, the promise will fulfill with `null`. This value is intended for situations where you would want to automatically sign a user in upon visiting a web app if possible, but if not, you don't want to present them with a confusing login dialog box. Instead, you'd want to wait for them to explicitly click a "Login/Signup" button.

        The default value is `"optional"`.

        > [!NOTE]
        > In the case of a [federated authentication (FedCM API)](Web-API-FedCM_API--a6e99dbfcf.md) request, a `mediation` value of `optional` or `silent` may result in attempted [auto-reauthentication](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md). Whether this occurred is communicated to the identity provider (IdP) via the [`is_auto_selected`](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) parameter sent to the IdP's `id_assertion_endpoint` during validation and the relying party (RP) via the [IdentityCredential.isAutoSelected](Web-API-IdentityCredential-isAutoSelected--eceb55ff3e.md) property. This is useful for performance evaluation, security requirements (the IdP may wish to reject automatic reauthentication requests and always require user mediation), and general UX (an IdP or RP may wish to present different UX for auto and non-auto login experiences).

    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) object instance that allows an ongoing `get()` operation to be aborted. An aborted operation may complete normally (generally if the abort was received after the operation finished) or reject with the signal's reason (which is an `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md) by default, or a custom value if one was provided when calling [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort)).

    - `password` *[optional]*
      - : This option asks the browser to retrieve a stored [password](Web-API-Credential_Management_API-Credential_types--ea60eaaa68.md) as a [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md) object. It is a boolean value.
    - `identity` *[optional]*
      - : This option asks the browser to retrieve a [federated identity credential](Web-API-Credential_Management_API-Credential_types--ea60eaaa68.md) as an [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) object, using the [Federated Credential Management API](Web-API-FedCM_API--a6e99dbfcf.md).

        This option's value is an [IdentityCredentialRequestOptions](Web-API-IdentityCredentialRequestOptions--162f6f61e3.md) object containing details of the specific identity providers that the website wants to use.

    - `federated` *[optional]*
      - : This option asks the browser to retrieve a [federated identity credential](Web-API-Credential_Management_API-Credential_types--ea60eaaa68.md) as a [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md) object. This interface is now superseded, and developers should prefer to use the `identity` option, if it is available.

        This option's value is an object with the following properties:
        - `protocols`
          - : An array of strings representing the protocols of the requested credentials' federated identity providers (for example, `"openidconnect"`).
        - `providers`
          - : An array of strings representing the credentials' federated identity providers (for example `"https://www.facebook.com"` or `"https://accounts.google.com"`).

    - `otp` *[optional]*
      - : This option asks the browser to retrieve a [one-time password (OTP)](Web-API-Credential_Management_API-Credential_types--ea60eaaa68.md) as an [OTPCredential](https://developer.mozilla.org/en-US/docs/Web/API/OTPCredential) object.

        This option's value is an array of strings which may only contain the string value `"sms"`.

    - `publicKey` *[optional]*
      - : This option asks the browser to retrieve an [assertion signed using the Web Authentication API](Web-API-Credential_Management_API-Credential_types--ea60eaaa68.md) as a [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md).

        This option's value is a [PublicKeyCredentialRequestOptions](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) object.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with one of the following subclasses of [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential):

- [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md)
- [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md)
- [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md)
- [OTPCredential](https://developer.mozilla.org/en-US/docs/Web/API/OTPCredential)
- [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md)

If [conditional mediation](#mediation) was specified in the `get()` call, the browser UI dialog is shown and the promise remains pending until the user picks an account to sign-in with from available autofill suggestions:

- If the user then makes a gesture outside of the browser UI dialog, it closes without resolving or rejecting the promise and without causing a user-visible error condition.
- If the user selects a credential, the relevant [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) is returned to the caller.

If a single credential cannot be unambiguously obtained, the promise resolves with `null`.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The request was aborted by a call to the [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) method of the [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) associated with this method's [`signal`](#signal) option.
    Note that if the caller of `abort()` provided a `reason` argument, then `get()` will be rejected with the value of `reason`, instead of an `AbortController` exception.

- `TimeoutError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The request was automatically aborted due to a timeout set using [AbortSignal.timeout()](Web-API-AbortSignal-timeout_static--dec8c5f63b.md).

- [IdentityCredentialError](Web-API-IdentityCredentialError--abf7543fb0.md)
  - : When requesting an [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md), the request to the [ID assertion endpoint](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) is unable to validate the authentication, and rejects with an error response containing information about the reason.

- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : When requesting an [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md), the [identity provider](https://developer.mozilla.org/en-US/docs/Glossary/identity%20provider) (IdP) did not respond within 60 seconds, the provided credentials were not valid/found, or the browser's login status for the IdP is set to `"logged-out"` (see [Update login status using the Login Status API](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) for more information about FedCM login status). In the latter case, there may be some delay in the rejection to avoid leaking the IdP login status to the RP.

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in one of the following situations:
    - The user canceled the request.

    - Use of this API was blocked by one of the following [permissions policies](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md):
      - [identity-credentials-get](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/identity-credentials-get)
      - [publickey-credentials-get](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/publickey-credentials-get)
      - [otp-credentials](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/otp-credentials)

    - The calling origin is an [opaque origin](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md).

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The calling domain is not a valid domain.

## Examples

### Retrieving a federated identity credential

Relying parties can call `get()` with the `identity` option to make a request for users to sign in to the relying party via an identity provider (IdP), using identity federation. A typical request would look like this:

```js
async function signIn() {
  const identityCredential = await navigator.credentials.get({
    identity: {
      providers: [
        {
          configURL: "https://accounts.idp.example/config.json",
          clientId: "********",
          params: {/* IdP-specific parameters */},
        },
      ],
    },
  });
}
```

Check out [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md) for more details on how this works. This call will start off the sign-in flow described in [FedCM sign-in flow](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md).

A similar call including the `context` and `loginHint` extensions would look like so:

```js
async function signIn() {
  const identityCredential = await navigator.credentials.get({
    identity: {
      context: "signup",
      providers: [
        {
          configURL: "https://accounts.idp.example/config.json",
          clientId: "********",
          params: {/* IdP-specific parameters */},
          loginHint: "user1@example.com",
        },
      ],
    },
  });
}
```

If the IdP is unable to validate a request to the [ID assertion endpoint](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) it will reject the promise returned from `CredentialsContainer.get()`:

```js
async function signIn() {
  try {
    const identityCredential = await navigator.credentials.get({
      identity: {
        providers: [
          {
            configURL: "https://accounts.idp.example/config.json",
            clientId: "********",
            params: {/* IdP-specific parameters */},
          },
        ],
      },
    });
  } catch (e) {
    // Handle the error in some way, for example provide information
    // to help the user succeed in a future sign-in attempt
    console.error(e);
  }
}
```

### Retrieving a public key credential

The following snippet shows a typical `get()` call with the WebAuthn `publicKey` option:

```js
const publicKey = {
  challenge: new Uint8Array([139, 66, 181, 87, 7, 203 /* ,… */]),
  rpId: "acme.com",
  allowCredentials: [
    {
      type: "public-key",
      id: new Uint8Array([64, 66, 25, 78, 168, 226, 174 /* ,… */]),
    },
  ],
  userVerification: "required",
};

navigator.credentials.get({ publicKey });
```

A successful `get()` call returns a promise that resolves with a [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) object instance, representing a public key credential previously created via a WebAuthn [create()](Web-API-CredentialsContainer-create--c385dff349.md) that has now been used to authenticate a user. Its [PublicKeyCredential.response](Web-API-PublicKeyCredential-response--14338d1d89.md) property contains an [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) object providing access to several useful pieces of information including the authenticator data, signature, and user handle.

```js
navigator.credentials.get({ publicKey }).then((publicKeyCredential) => {
  const response = publicKeyCredential.response;

  // Access authenticator data ArrayBuffer
  const authenticatorData = response.authenticatorData;

  // Access client JSON
  const clientJSON = response.clientDataJSON;

  // Access signature ArrayBuffer
  const signature = response.signature;

  // Access userHandle ArrayBuffer
  const userHandle = response.userHandle;
});
```

Some of this data will need to be stored on the server — for example the `signature` to provide proof that authenticator possesses the genuine private key used to create the credential, and the `userHandle` to link the user with the credential, sign in attempt, and other data.

See [Authenticating a user](Web-API-Web_Authentication_API--e5a825c82d.md) for more information about how the overall flow works.

### Retrieving a one-time password

The code below triggers the browser's permission flow when an SMS message arrives. If permission is granted, then the promise resolves with an `OTPCredential` object. The contained `code` value is then set as the value of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) form element, which is then submitted.

```js
navigator.credentials
  .get({
    otp: { transport: ["sms"] },
    signal: ac.signal,
  })
  .then((otp) => {
    input.value = otp.code;
    if (form) form.submit();
  })
  .catch((err) => {
    console.error(err);
  });
```

### Implementing a timeout

In this example, we use [AbortSignal.timeout()](Web-API-AbortSignal-timeout_static--dec8c5f63b.md) to automatically abort the request if it takes longer than 10 seconds.

```js
async function authenticateUser() {
  const publicKey = {
    challenge: new Uint8Array([139, 66, 181, 87, 7, 203 /* ,… */]),
    rpId: "acme.com",
    allowCredentials: [
      {
        type: "public-key",
        id: new Uint8Array([64, 66, 25, 78, 168, 226, 174 /* ,… */]),
      },
    ],
    userVerification: "required",
  };

  try {
    const credential = await navigator.credentials.get({
      publicKey,
      signal: AbortSignal.timeout(10000), // Abort after 10 seconds
    });
    console.log("Authentication successful:", credential);
  } catch (err) {
    if (err.name === "TimeoutError") {
      console.error("The authentication request timed out.");
    } else if (err.name === "AbortError") {
      console.log("The request was canceled by the user.");
    } else {
      console.error("An unexpected error occurred:", err);
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/get)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/get)
