---
title: MDN — Identity provider integration with FedCM
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API/IDP_integration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f863fab9a1e383ee65936bdd0ff08b3267e683d992f38b0c6fdedf21539d3cac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3004
---

# MDN — Identity provider integration with FedCM

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cross-site request forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [Relying party federated sign-in](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) · [IdentityCredential: disconnect() static method](Web-API-IdentityCredential-disconnect_static--06a6999e2b.md) · [IdentityCredential: isAutoSelected property](Web-API-IdentityCredential-isAutoSelected--eceb55ff3e.md) · [IdentityCredentialError](Web-API-IdentityCredentialError--abf7543fb0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API/IDP_integration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fedcm_api/idp_integration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fedcm_api/idp_integration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — FedCM API](https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API/IDP_integration)

This article details all the steps an [identity provider](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider) (IdP) needs to take to integrate with the Federated Credential Management (FedCM) API.

## IdP integration steps

To integrate with FedCM, an IdP needs to do the following:

1. [Provide a well-known file](#provide_a_well-known_file) to identify the IdP.
2. [Provide a config file and endpoints](#provide_a_config_file_and_endpoints) for accounts list and assertion issuance (and optionally, client metadata).
3. [Update its login status](#update_login_status_using_the_login_status_api) using the Login Status API.

## Provide a well-known file

There is a potential privacy issue whereby an [IdP is able to discern whether a user visited a relying party (RP) without explicit consent](https://github.com/w3c-fedid/FedCM/issues/230). This has tracking implications, so an IdP is required to provide a well-known file to verify its identity and mitigate this issue.

The well-known file is requested via an uncredentialed [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request, which doesn't follow redirects. This effectively prevents the IdP from learning who made the request and which [RP](https://developer.mozilla.org/en-US/docs/Glossary/Relying%20party) is attempting to connect.

The well-known file must be served from the [registrable domain](https://developer.mozilla.org/en-US/docs/Glossary/registrable%20domain) of the IdP at `/.well-known/web-identity`. For example, if the IdP endpoints are served under `https://accounts.idp.example/`, they must serve a well-known file at `https://idp.example/.well-known/web-identity`. The well-known file's content should have the following JSON structure:

```json
{
  "provider_urls": ["https://accounts.idp.example/config.json"]
}
```

The `provider_urls` member should contain an array of URLs pointing to valid IdP config files that can be used by RPs to interact with the IdP. The array length is currently limited to one.

## The `Sec-Fetch-Dest` HTTP header

All requests sent from the browser via FedCM include a `{{httpheader("Sec-Fetch-Dest")}}: webidentity` header. All IdP endpoints that receive credentialed requests (i.e., `accounts_endpoint` and `id_assertion_endpoint`) must confirm this header is included to protect against [CSRF](../glossary/Glossary-CSRF--b408b798ab.md) attacks.

## Provide a config file and endpoints

The IdP config file provides a list of the endpoints the browser needs to process the identity federation flow and manage the sign-ins. The endpoints need to be same-origin with the config.

The browser makes an uncredentialed request for the config file via the [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) method, which doesn't follow redirects. This effectively prevents the IdP from learning who made the request and which RP is attempting to connect.

The config file (hosted at `https://accounts.idp.example/config.json` in our example) should have the following JSON structure:

```json
{
  "accounts_endpoint": "/accounts.php",
  "account_label": "developer",
  "supports_use_other_account": true,
  "client_metadata_endpoint": "/client_metadata.php",
  "disconnect_endpoint": "/disconnect.php",
  "id_assertion_endpoint": "/assertion.php",
  "login_url": "/login",
  "branding": {
    "background_color": "green",
    "color": "0xFFEEAA",
    "icons": [
      {
        "url": "https://idp.example/icon.ico",
        "size": 25
      }
    ]
  }
}
```

The properties are as follows:

- `accounts_endpoint`
  - : The URL for the accounts list endpoint, which returns a list of accounts that the user is currently signed in to on the IdP. The browser uses these to create a list of sign-in choices to show to the user in the browser-provided FedCM UI.
- `account_label` *[optional]*
  - : A string that, if included, specifies an identifier for a subset of accounts that should be returned when this IdP is used for federated authentication. When a `get()` request is made, only accounts matching this string in their `label_hints` parameters will be returned from the [accounts endpoint](#the_accounts_list_endpoint).
- `supports_use_other_account` *[optional]*
  - : A boolean that defaults to `false`; if set to `true`, it means that users can sign in with an account different from the one they're currently logged in with (if the IdP supports multiple accounts). This only applies to `get()` calls that specify [active mode](Web-API-IdentityCredentialRequestOptions--162f6f61e3.md).
    > [!NOTE]
    > In the browser sign-in UI, this will likely manifest as some kind of "Choose other account" button.
- `client_metadata_endpoint` *[optional]*
  - : The URL for the client metadata endpoint, which provides URLs pointing to the RP's metadata and terms of service pages, to be used in the FedCM UI.
- `disconnect_endpoint` *[optional]*
  - : The URL for the [disconnect endpoint](#the_disconnect_endpoint), which is used by the RP to disconnect from the IdP, via the [IdentityCredential.disconnect()](Web-API-IdentityCredential-disconnect_static--06a6999e2b.md) method.
- `id_assertion_endpoint`
  - : The URL for the ID assertion endpoint, which when sent valid user credentials should respond with a validation token that the RP can use to validate the authentication.
- `login_url`
  - : The login page URL for the user to sign into the IdP.
- `branding` *[optional]*
  - : Contains branding information that will be used in the browser-supplied FedCM UI to customize its appearance as desired by the IdP. The provided icon size must be greater than or equal to `25` (`25px`) in passive mode and greater than or equal to `40` (`40px`) in active mode (see [Active versus passive mode](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) for more details).

The following table summarizes the different requests made by the FedCM API:

| Endpoint/resource          | Method | Credentialed (with cookies) | Includes [Origin](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md) |
| -------------------------- | ------ | --------------------------- | --------------------------------- |
| `well-known`/`config.json` | `GET`  | No                          | No                                |
| `accounts_endpoint`        | `GET`  | Yes                         | No                                |
| `client_metadata_endpoint` | `GET`  | No                          | Yes                               |
| `disconnect_endpoint`      | `POST` | Yes                         | Yes                               |
| `id_assertion_endpoint`    | `POST` | Yes                         | Yes                               |

> [!NOTE]
> For a description of the FedCM flow in which these endpoints are accessed, see [FedCM sign-in flow](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md).

> [!NOTE]
> None of the requests made by the FedCM API to the endpoints detailed here allow for following redirects, for privacy purposes.

### The accounts list endpoint

The browser sends requests to this endpoint using the `GET` method. The request has no `client_id` parameter, [Origin](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md) header, or [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header. This effectively prevents the IdP from learning which RP the user is trying to sign in to.

For example:

```http
GET /accounts.php HTTP/1.1
Host: idp.example
Accept: application/json
Cookie: 0x23223
Sec-Fetch-Dest: webidentity
```

The request is credentialed: that is, it includes cookies for the IdP's site, which the IdP can use to identify which IdP accounts the user is signed into.

Note that because the browser's request to this endpoint is a cross-site request, cookies will only be included if they have a [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) attribute value of `None`. This means that IdP's can't use `SameSite` as part of their defense against [Cross-Site Request Forgery(CSRF)](../web-security/Web-Security-Attacks-CSRF--1e41b0dd19.md) attacks, so they must implement alternative defenses.

The response returns a list of all the IdP accounts that the user is currently signed in with (not specific to any particular RP), with a JSON structure that matches the following:

```json
{
  "accounts": [
    {
      "id": "elaina_maduro",
      "given_name": "Elaina",
      "name": "Elaina Maduro",
      "email": "elaina_maduro@idp.example",
      "tel": "+491234567890",
      "username": "elaina420",
      "picture": "https://idp.example/profile/123",
      "approved_clients": ["123", "456", "789"],
      "domain_hints": ["rp1.example.com", "rp3.example.com"],
      "label_hints": ["developer", "admin"],
      "login_hints": ["elaina_maduro", "elaina_maduro@idp.example"]
    },
    {
      "id": "elly",
      "given_name": "Elly",
      "username": "elly123",
      "email": "Elly@idp.example",
      "picture": "https://idp.example/profile/456",
      "approved_clients": ["abc", "def", "ghi"],
      "domain_hints": ["rp1.example.com", "rp2.example.com"],
      "label_hints": ["developer", "test"],
      "login_hints": ["elly", "elly@idp.example"]
    }
  ]
}
```

This includes the following information where `name`, `email`, `username`, and `tel` are optional but at least one of them must be present and nonempty.

- `id`
  - : The unique ID of the user.
- `name` *[optional]*
  - : The family name of the user.
- `email` *[optional]*
  - : The email address of the user.
- `tel` *[optional]*
  - : The telephone number of the user. Can be in any format.
- `username` *[optional]*
  - : The username of the user.
- `given_name` *[optional]*
  - : The given name of the user.
- `picture` *[optional]*
  - : The URL of the user's avatar image.
- `approved_clients` *[optional]*
  - : An array of client IDs, each identifying an RP that the user has an account with. When a user tries to sign into an RP using federated identity, the browser checks the IdP's `approved_clients` array. If the RP's `clientId` is found in the array, no [disclosure text](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) is displayed to the user, and they may also be able to take advantage of [auto-reauthentication](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md).

    The IdP should add the RP ID to `approved_clients` when the user first registers on the RP using their federated credential, and should remove the RP ID from `approved_clients` when the RP account is [disconnected](#the_disconnect_endpoint) from the IdP.
- `domain_hints` *[optional]*
  - : An array of domains the account is associated with. The RP can make a `get()` call that includes a [`domainHint`](Web-API-IdentityCredentialRequestOptions--162f6f61e3.md) property to filter the returned accounts by domain.
- `label_hints` *[optional]*
  - : An array of strings specifying labels that define account types that the account is identified with. If the config file specifies an [`account_label`](#account_label), only accounts that contain that label in their `label_hints` will be returned from the accounts list endpoint.
- `login_hints` *[optional]*
  - : An array of strings representing the account. These strings are used to filter the list of account options that the browser offers for the user to sign-in. This occurs when the `loginHint` property is provided within [`identity.providers`](Web-API-IdentityCredentialRequestOptions--162f6f61e3.md) in a related `get()` call. Any account with a string in its `login_hints` array that matches the provided `loginHint` is included.

> [!NOTE]
> If the user is not signed in to any IdP accounts, the endpoint should respond with [HTTP 401 (Unauthorized)](../web-http/Web-HTTP-Reference-Status-401--1d4721811e.md).

### The client metadata endpoint

The browser sends uncredentialed requests to this endpoint via the `GET` method, with the `clientId` passed into the `get()` call as a parameter.

For example:

```http
GET /client_metadata.php?client_id=1234 HTTP/1.1
Host: idp.example
Origin: https://rp.example/
Accept: application/json
Sec-Fetch-Dest: webidentity
```

The response to a successful request includes URLs pointing to the RP's metadata and terms of service pages, to be used in the browser-supplied FedCM UI. This should follow the JSON structure seen below:

```json
{
  "privacy_policy_url": "https://rp.example/privacy_policy.html",
  "terms_of_service_url": "https://rp.example/terms_of_service.html"
}
```

### The disconnect endpoint

By invoking [IdentityCredential.disconnect()](Web-API-IdentityCredential-disconnect_static--06a6999e2b.md), the browser sends a cross-origin [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request with cookies and a [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) of `application/x-www-form-urlencoded` to the disconnect endpoint with the following information:

- `account_hint`
  - : A string specifying an account hint that the IdP uses the identify the account to disconnect.
- `client_id`
  - : A string specifying the RP's client identifier.

For example:

```http
POST /disconnect HTTP/1.1
Host: idp.example
Origin: rp.example
Content-Type: application/x-www-form-urlencoded
Cookie: 0x123
Sec-Fetch-Dest: webidentity

account_hint=account456&client_id=rp123
```

Upon receiving the request, the IdP server should:

1. Respond to the request with [CORS (Cross-Origin Resource Sharing)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md).
2. Verify that the request contains a [Sec-Fetch-Dest](../web-http/Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md) HTTP header with a directive of `webidentity`.
3. Match the [Origin](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md) header against the RP origin determined by the `client_id`. Reject the promise if they don't match.
4. Find the account that matches the `account_hint`.
5. Disconnect the user account from the list of RP's connected accounts. This means removing its ID from the [`approved_clients`](#approved_clients) list.
6. Respond with the identified user's `account_id` in JSON format:

   ```json
   {
     "account_id": "account456"
   }
   ```

> [!NOTE]
> If the IdP wishes to disconnect all accounts associated with the RP, it can pass a string that does not match any `account_id`, for example `"account_id": "*"`.

### The ID assertion endpoint

The browser sends credentialed requests to this endpoint via the [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) method, with a content type of `application/x-www-form-urlencoded`. The request also includes a payload including details about the attempted sign-in and the account to be validated.

It should look something like this:

```http
POST /assertion.php HTTP/1.1
Host: idp.example
Origin: https://rp.example/
Content-Type: application/x-www-form-urlencoded
Cookie: 0x23223
Sec-Fetch-Dest: webidentity
account_id=123&client_id=client1234&disclosure_text_shown=true&is_auto_selected=true
```

A request to this endpoint is sent as a result of the user choosing an account to sign in with from the relevant browser UI. When sent valid user credentials, this endpoint should respond with a validation token that the RP can use to validate the user on its own server, according to the usage instructions outlined by the IdP they are using for identity federation. Once the RP validates the user, they can sign them in, sign them up to their service, etc.

```json
{
  "token": "***********"
}
```

The request payload contains the following params:

- `client_id`
  - : The RP's client identifier (which matches the `clientId` from the original `get()` request).
- `account_id`
  - : The unique ID of the user account to be signed in (which matches the user's `id` from the accounts list endpoint response).
- `params` *[optional]*
  - : The serialization of the `params` object from the original `get()` request.
- `disclosure_text_shown`
  - : A string of `"true"` or `"false"` indicating whether the [disclosure text](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) was shown or not. The disclosure text is not shown if any of the following conditions are true:
    - The RP's `clientId` was found inside the [`approved_clients`](#approved_clients) array contained in the JSON returned from the [accounts list endpoint](#the_accounts_list_endpoint).
    - The browser has observed a sign-up by the same user in the recent past in the absence of `approved_clients`.
- `is_auto_selected`
  - : A string of `"true"` or `"false"` indicating whether the authentication validation request has been issued as a result of [auto-reauthentication](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md), i.e., without user mediation. This can occur when the [get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call is issued with a [`mediation`](Web-API-CredentialsContainer-get--4a6d3e5087.md) option value of `"optional"` or `"silent"`. It is useful for the IdP to know whether auto reauthentication occurred for performance evaluation and in case higher security is desired. For example, the IdP could return an error code telling the RP that it requires explicit user mediation (`mediation="required"`).

> [!NOTE]
> If the [get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call succeeds, the `is_auto_selected` value is also communicated to the RP via the [IdentityCredential.isAutoSelected](Web-API-IdentityCredential-isAutoSelected--eceb55ff3e.md) property.

#### CORS headers for the ID assertion endpoint

The ID assertion endpoint response must include the [Access-Control-Allow-Origin](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) and [Access-Control-Allow-Credentials](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Credentials--d058f663e6.md) headers, and the `Access-Control-Allow-Origin` must include the requester's origin:

```http
Access-Control-Allow-Origin: https://rp.example
Access-Control-Allow-Credentials: true
```

Note that the `Access-Control-Allow-Origin` must be set to the specific origin of the requester (the RP) and cannot be the wildcard value `*`.

Without these headers, the request will fail with a network error.

#### ID assertion error responses

If the IdP cannot issue a token — for example if the client is unauthorized — the ID assertion endpoint will respond with an error response containing information about the nature of the error. For example:

```json
{
  "error": {
    "code": "access_denied",
    "url": "https://idp.example/error?type=access_denied"
  }
}
```

The error response fields are as follows:

- `code` *[optional]*
  - : A string. This can be either a known error from the [OAuth 2.0 specified error list](https://datatracker.ietf.org/doc/html/rfc6749#section-4.1.2.1) or an arbitrary string.
- `url` *[optional]*
  - : A URL. This should be a web page containing human-readable information about the error to display to users, such as how to fix the error or contact customer service. The URL must be same-site with the IdP's config URL.

This information can be used in a couple of different ways:

- The browser can display a custom UI to the user informing them of what went wrong (see the [Chrome documentation](https://privacysandbox.google.com/blog/fedcm-chrome-120-updates#error-api) for an example). Bear in mind that if the request failed because the IdP server is unavailable, it obviously can't return any information. In such cases, the browser will report this via a generic message.
- The associated RP [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call used to attempt sign-in will reject its promise with an [IdentityCredentialError](Web-API-IdentityCredentialError--abf7543fb0.md), which contains the error information. An RP can catch this error and then follow up the browser's custom UI with some information to help the user succeed in a future sign-in attempt.

## Update login status using the Login Status API

The **Login Status API** allows an IdP to inform a browser of its login (sign-in) status in that particular browser — by this, we mean "whether any users are logged into the IdP on the current browser or not". The browser stores this state for each IdP; the FedCM API then uses it to reduce the number of requests it makes to the IdP (because it does not need to waste time requesting accounts when there are no users logged in to the IdP). It also mitigates [potential timing attacks](https://github.com/w3c-fedid/FedCM/issues/447).

For each known IdP (identified by its config URL) the browser keeps a tri-state variable representing the login state with three possible values:

- `"logged-in"`: The IdP has at least one user account signed in. Note that, at this stage, the RP and browser don't know which user that is. Information on specific users is returned from the IdP's [`accounts_endpoint`](#the_accounts_list_endpoint) at a later point in the FedCM flow.
- `"logged-out"`: All IdP accounts are currently signed out.
- `"unknown"`: The sign-in status of this IdP is not known. This is the default value.

### Setting login status

The IdP should update its login status when a user signs into or out of the IdP. This can be done in two different ways:

- The [Set-Login](../web-http/Web-HTTP-Reference-Headers-Set-Login--0358465266.md) HTTP response header can be set in a top-level navigation or a same-origin subresource request:

  ```http
  Set-Login: logged-in

  Set-Login: logged-out
  ```

- The [Navigator.login.setStatus()](Web-API-NavigatorLogin-setStatus--81f8426e91.md) method can be called from the IdP origin:

  ```js
  /* Set logged-in status */
  navigator.login.setStatus("logged-in");

  /* Set logged-out status */
  navigator.login.setStatus("logged-out");
  ```

### How login status affects federated sign-in flow

When an [RP attempts federated sign-in](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md), the login status is checked:

- If an IdP's login status is `"logged-in"`, a request is made to the [accounts list endpoint](#the_accounts_list_endpoint) and available accounts for sign-in are displayed to the user in the browser-provided FedCM dialog.
- If all IdPs' login statuses are `"logged-out"`, the promise returned by the FedCM `get()` request rejects without making a request to the accounts list endpoint. In such a case, it is up to the developer to handle the flow, for example by prompting the user to go and sign in to a suitable IdP.
- If an IdP's login status is `"unknown"`, a request is made to the accounts list endpoint and the login status is updated depending on the response:
  - If the endpoint returns a list of available accounts for sign-in, update the status to `"logged-in"` and display the sign-in options to the user in the browser-provided FedCM dialog.
  - If the endpoint returns no accounts, update the status to `"logged-out"`; the promise returned by the FedCM `get()` request will reject if no other `logged-in` IdPs are available.

### What if the browser and the IdP login status become out of sync?

Despite the Login Status API informing the browser of IdP login status, it is possible for the browser and an IdP to become out of sync. For example, the IdP sessions might expire, meaning that all user accounts end up signed out but the login status is still set to `"logged-in"` (the application was not able to set the login status to `"logged-out"`). In such a case, when federated sign-in is attempted, a request will be made to the IdP's accounts list endpoint but no available accounts will be returned because the session is no longer available.

When this occurs, the browser can dynamically let a user sign into an IdP by opening the IdP's sign-in page in a dialog (the sign-in URL is found in the IdP's [config file](#provide_a_config_file_and_endpoints) `login_url`). The exact nature of this flow is up to the browser; for example, [Chrome handles it like this](https://privacysandbox.google.com/blog/fedcm-chrome-120-updates#what_if_the_user_session_expires_let_the_user_sign_in_through_a_dynamic_login_flow).

Once the user is signed in to the IdP, the IdP should:

- Inform the browser that the user has signed in by [setting login status](#setting_login_status) to `"logged-in"`.
- Close the sign-in dialog by calling the [IdentityProvider.close()](Web-API-IdentityProvider-close_static--812a772dca.md) method.

## See also

- [Federated Credential Management API](https://developer.chrome.com/docs/identity/fedcm/overview) on developer.chrome.com (2023)
