---
title: MDN — IdentityCredentialRequestOptions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialRequestOptions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a890d18b9ac41281d34ed7095a3d02f7f7be190ad73a9e77b28659c328be67ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 729
---

# MDN — IdentityCredentialRequestOptions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [Identity provider integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) · [Relying party federated sign-in](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) · [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialRequestOptions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredentialrequestoptions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredentialrequestoptions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CredentialsContainer.get.identity_option`
- spec-urls: `https://w3c-fedid.github.io/FedCM/#dictdef-identitycredentialrequestoptions`

## Reference text

*[secure context required]*

The **`IdentityCredentialRequestOptions`** dictionary represents the object passed to [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) as the value of the `identity` option.

When an `identity` option is provided in a `get()` call made on a [relying party](https://developer.mozilla.org/en-US/docs/Glossary/Relying%20party) (RP) website, the user is offered a list of [federated identity providers](https://developer.mozilla.org/en-US/docs/Glossary/identity%20provider) (IdPs) as sign-in options. Once the user signs in successfully using one of these options, the promise returned by the `get()` call returns an [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) object.

## Instance properties

- `context` *[optional]*
  - : A string specifying the context in which the user is authenticating with FedCM. The browser uses this value to vary the text in its FedCM UI to better suit the context. Possible values are:
    - `"continue"`
      - : Suitable for situations where the user is choosing an identity to continue to the next page in the flow, which requires a sign-in. Browsers will provide a text string similar to:

        > _Continue to \<page-origin\> with \<IdP\>_

    - `"signin"`
      - : Suitable for general situations where the user is signing in with an IdP account they've already used on this origin. Browsers will provide a text string similar to:

        > _Sign in to \<page-origin\> with \<IdP\>_

    - `"signup"`
      - : An option for situations where the user is signing in to the origin with a new IdP account they've not used here before. Browsers will provide a text string similar to:

        > _Sign up to \<page-origin\> with \<IdP\>_

    - `"use"`
      - : Suitable for situations where a different action, such as validating a payment, is being performed. Browsers will provide a text string similar to:

        > _Use \<page-origin\> with \<IdP\>_

    The default value is `"signin"`.

- `mode` *[optional]*
  - : A string specifying the UI mode to use for the sign-in flow. Possible values are:
    - `active`
      - : The sign-in flow must be initiated via a user action such as clicking a button. If `mode` is set to `active`, `providers` can only have a length of `1`, otherwise the `get()` promise will reject.
    - `passive`
      - : The sign-in flow can be initiated without direct user interaction. This is the default value.

    See [Active versus passive mode](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) for more details of the difference between the two modes.

- `providers`
  - : An array of objects specifying details of the IdPs that the user should be presented with as options for signing in. These objects can contain the following properties:
    - `configURL`
      - : A string specifying the URL of the IdP's config file. See [Provide a config file](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) for more information.
    - `clientId`
      - : A string specifying the RP client identifier. This information is issued by the IdP to the RP in a separate process that is specific to the IdP.
    - `domainHint` *[optional]*
      - : A string hinting at the domain of accounts that the RP is interested in. If provided, the user agent will only show accounts that match the domain hint value in their [`domain_hints`](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) array. If `"any"` is specified, the RP will show any account that is associated with at least one domain hint.
    - `fields` *[optional]*
      - : An array of strings specifying user information that the RP wishes to obtain from the IdP for use in the sign-in process. The exact strings will vary by IdP, but tend to be similar to `"name"`, `"email"`, or `"profile-picture-url"`.
    - `loginHint` *[optional]*
      - : A string providing a hint about the account option(s) the browser should provide for the user to sign in with. This is useful in cases where the user has already signed in and the site asks them to reauthenticate. Otherwise, the reauthentication process can be confusing when a user has multiple accounts and can't remember which one they used to sign in previously. The value for the `loginHint` property can be taken from the user's previous sign-in, and is matched against the `login_hints` values provided by the IdP in the array of user information returned from the IdP's [accounts list endpoint](Web-API-FedCM_API-IDP_integration--8aa98439fe.md).
    - `nonce` *[optional]*
      - : A random string that can be included to ensure the response is issued specifically for this request and prevent [replay attacks](https://developer.mozilla.org/en-US/docs/Glossary/replay%20attack).

        > [!NOTE]
        > This property has been removed from the specification, because not all the protocols that use the FedCM API require a nonce. If the RP does need to include a nonce, it should be provided in the [`params`](#params) property.

    - `params` *[optional]*
      - : Any additional parameters that the RP needs to pass to the IdP.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialRequestOptions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialRequestOptions)
