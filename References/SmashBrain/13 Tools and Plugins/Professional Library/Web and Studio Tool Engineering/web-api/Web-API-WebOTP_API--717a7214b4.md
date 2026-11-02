---
title: MDN — WebOTP API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebOTP_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7906aa8131a907db0748cdd8d0a44b2d80474fdf8b006d446b10812ea89f54bd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1183
upstream_status:
- experimental
---

# MDN — WebOTP API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Credential Management API](Web-API-Credential_Management_API--5d32e0b588.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md) · [`autocomplete` HTML attribute](../web-html/Web-HTML-Reference-Attributes-autocomplete--34152da029.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebOTP_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webotp_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webotp_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.OTPCredential`
- spec-urls: `https://wicg.github.io/web-otp/`

## Reference text

[MDN DefaultAPISidebar — WebOTP API](https://developer.mozilla.org/en-US/docs/Web/API/WebOTP_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/WebOTP_API)*[secure context required]*

The **WebOTP API** provides a streamlined user experience for web apps to verify that a phone number belongs to a user when using it as a sign-in factor. WebOTP is an extension of the [Credential Management API](Web-API-Credential_Management_API--5d32e0b588.md).

The verification is done via a two-step process:

1. The app client requests a one-time password (OTP), which is obtained from a specially-formatted SMS message sent by the app server.
2. JavaScript is used to enter the OTP into a validation form on the app client and it is submitted back to the server to verify that it matches what was originally sent in the SMS.

## Concepts and usage

Phone numbers are often used as a way to identify the user of an app. An SMS is frequently deployed to verify that the number belongs to the user. The SMS typically contains an OTP that the user is required to copy and paste into a form in the app to verify that they own the number. This is a somewhat clunky user experience.

OTP use cases include:

- Improving sign-in security by using a phone number as an extra factor as part of a [multi-factor authentication](https://developer.mozilla.org/en-US/docs/Glossary/multi-factor%20authentication) system.
- Verifying sensitive actions such as payments.

The WebOTP API allows web apps to expedite this validation process by copying the OTP from the SMS and passing it to the app automatically after the user has provided consent (most native platforms have an equivalent API).

Note that an OTP is bound to the sending domain. This is a useful security constraint for verifying that the OTP is coming from the right source, which can mitigate the risk of phishing attacks during day-to-day reauthentication.

### Security concerns with SMS OTPs

SMS OTPs are useful for verifying phone numbers, and using SMS for a second factor is certainly better than having no second factor. In some regions, other identifiers such as email addresses and authenticators are not widely-used, so SMS OTPs are very common.

However, SMSes aren't that secure. Attackers can spoof an SMS and hijack a person's phone number. Carriers can recycle phone numbers to new users after an account is closed.

You are, therefore, recommended to use a stronger form of authentication if possible, such as a [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md)-based solution involving a password and security key or a passkey.

## How does the WebOTP API work?

The process works like so:

1. At the point where phone number verification is required, an app client will ask a user to enter their phone number into a form, which is then submitted to the app server.
2. The app client then invokes [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) with an `otp` option specifying a `transport` type of `"sms"`. This triggers a request for an OTP from the underlying system, the source of which will be a [specially-formatted SMS message](#sms_message_format) (containing the OTP and the app's domain) received from the app server. The `get()` call is [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based and waits for the SMS message to be received.
3. The app server sends the SMS message to the specified phone number. This must be done just after Step 2 has occurred.
4. When the SMS is received on the device, provided it contains the app's domain, the browser will ask the user if they consent to the OTP being retrieved/used. Chrome, for example, displays a dialog asking them for their permission to retrieve the OTP from the SMS; other browsers may handle it differently. If they do consent, the `get()` call will fulfill with an [OTPCredential](https://developer.mozilla.org/en-US/docs/Web/API/OTPCredential) object containing the OTP.
5. You can then use the OTP in any way you wish. Typical usage would be to set it as the value of the validation form on the app client and then submit the form, making the process as seamless as possible.
6. The app server will then verify that the OTP sent back to it matches what it originally sent in the SMS and, if so, complete the process (for example, sign the user in).

### SMS message format

A typical SMS message looks like so:

```plain
Your verification code is 123456.

@www.example.com #123456
```

- The first line and second blank line are optional and are for human readability.
- The last line is mandatory. It must be the last line if there are others present, and must consist of:
  - The domain part of the URL of the website that invoked the API, preceded by a `@`.
  - Followed by a space.
  - Followed by the OTP, preceded by a pound sign (`#`).

> [!NOTE]
> The provided domain value must not include a URL scheme, port, or other URL features not shown above.

If the `get()` method is invoked by a third-party site embedded in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), the SMS structure should be:

```plain
Your verification code is 123456.

@top-level.example.com #123456 @embedded.com
```

In this case, the last line must consist of:

- The domain part of the top-level domain, preceded by a `@`.
- Followed by a space.
- Followed by the OTP, preceded by a pound sign (`#`).
- Followed by a space.
- Followed by the domain part of the embedded domain, preceded by a `@`.

## Controlling access to the API

The availability of WebOTP can be controlled using a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) specifying an [otp-credentials](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/otp-credentials) directive. This directive has a default allowlist value of `"self"`, meaning that by default, these methods can be used in top-level document contexts.

You could specify a directive allowing the use of WebOTP in a specific cross-origin domain (i.e., inside an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) like this:

```http
Permissions-Policy: otp-credentials=(self "https://embedded.com")
```

Or you could specify it directly on the `<iframe>` like this:

```html
<iframe src="https://embedded.com/..." allow="otp-credentials"> ... </iframe>
```

> [!NOTE]
> Where a policy forbids use of WebOTP `get()`, [promises](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by it will reject with a `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md).

## Interfaces

- [OTPCredential](https://developer.mozilla.org/en-US/docs/Web/API/OTPCredential)
  - : Returned when a WebOTP `get()` call fulfills; includes a `code` property that contains the retrieved OTP.

### Extensions to other interfaces

- [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md), the `otp` option
  - : Calling `get()` with an `otp` option instructs the user agent to attempt to retrieve an OTP from the underlying system's SMS app.

## Examples

In this example, when an SMS message arrives and the user grants permission, an [OTPCredential](https://developer.mozilla.org/en-US/docs/Web/API/OTPCredential) object is returned with an OTP. This password is then prefilled into the verification form field, and the form is submitted.

[Try this demo using a phone](https://chrome.dev/web-otp-demo/).

The form field includes an [`autocomplete`](../web-html/Web-HTML-Reference-Attributes-autocomplete--34152da029.md) attribute with the value of `one-time-code`. This is not needed for the WebOTP API to work, but it is worth including. As a result, Safari will prompt the user to autofill this field with the OTP when a correctly-formatted SMS is received, even though the WebOTP API isn't fully supported in Safari.

```html
<input type="text" autocomplete="one-time-code" inputmode="numeric" />
```

The JavaScript is as follows:

```js
// Detect feature support via OTPCredential availability
if ("OTPCredential" in window) {
  const input = document.querySelector('input[autocomplete="one-time-code"]');
  if (!input) return;
  // Set up an AbortController to use with the OTP request
  const ac = new AbortController();
  const form = input.closest("form");
  if (form) {
    // Abort the OTP request if the user attempts to submit the form manually
    form.addEventListener("submit", (e) => {
      ac.abort();
    });
  }
  // Request the OTP via get()
  navigator.credentials
    .get({
      otp: { transport: ["sms"] },
      signal: ac.signal,
    })
    .then((otp) => {
      // When the OTP is received by the app client, enter it into the form
      // input and submit the form automatically
      input.value = otp.code;
      if (form) form.submit();
    })
    .catch((err) => {
      console.error(err);
    });
}
```

Another good use for the [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) is to cancel the `get()` request after a certain amount of time:

```js
setTimeout(() => {
  // abort after 30 seconds
  ac.abort();
}, 30 * 1000);
```

If the user becomes distracted or navigates somewhere else, it is good to cancel the request so that they don't get presented with a permission prompt that is no longer relevant to them.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebOTP_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebOTP_API)

## See also

- [Verify phone numbers on the web with WebOTP](https://developer.chrome.com/docs/identity/web-apis/web-otp) on developer.chrome.com (2023)
- [Fill OTP forms within cross-origin iframes with WebOTP API](https://web.dev/articles/web-otp-iframe)
