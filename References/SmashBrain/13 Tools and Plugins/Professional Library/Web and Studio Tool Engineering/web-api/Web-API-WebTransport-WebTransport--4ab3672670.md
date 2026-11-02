---
title: 'MDN — WebTransport: WebTransport() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/WebTransport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87c1247ecf1d0ef2737d4287aeaedaa7bfb017069c21424dbffb6652684865d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1042
---

# MDN — WebTransport: WebTransport() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebTransport](Web-API-WebTransport--2880d15eec.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/WebTransport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/webtransport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransport/webtransport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.WebTransport.WebTransport`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`WebTransport()`** constructor creates a new [WebTransport](Web-API-WebTransport--2880d15eec.md) object instance.

## Syntax

```js-nolint
new WebTransport(url)
new WebTransport(url, options)
```

### Parameters

- `url`
  - : A string representing the URL of the HTTP/3 server to connect to.
    The scheme must be HTTPS, and the port number needs to be explicitly specified.
- `options` *[optional]*
  - : An object that may have the following properties:
    - `allowPooling` *[optional]*
      - : A boolean value.
        If `true`, the network connection for this [WebTransport](Web-API-WebTransport--2880d15eec.md) can be shared with a pool of other HTTP/3 sessions.
        By default the value is `false`, and the connection cannot be shared.
    - `congestionControl` *[optional]*
      - : A string indicating the application's preference that the congestion control algorithm used when sending data over this connection be tuned for either throughput or low-latency.
        This is a hint to the user agent.
        The allowed values are: `default` (default), `throughput`, and `low-latency`.
    - `protocols` *[optional]*
      - : An array of strings, each indicating an application-specific protocol name, listed in order of preference.
        By default, the value is an empty array.

        The server may select and return one of the protocols.
        In this case, the selected value becomes available in the [protocol](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/protocol) property once the [ready](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/ready) promise fulfills.
        The server may also choose not to select any of the offered protocols, in which case `protocol` will return an empty string (`""`).
        The server may also reject the connection if it doesn't support any of the protocols, in which case [ready](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/ready) will reject with an error.

    - `requireUnreliable` *[optional]*
      - : A boolean value.
        If `true`, the connection cannot be established over HTTP/2 if an HTTP/3 connection is not possible.
        By default, the value is `false`.
    - `serverCertificateHashes` *[optional]*
      - : An array of objects, each defining the hash value of a server certificate along with the name of the algorithm that was used to generate it.
        This option is only supported for transports using dedicated connections (`allowPooling` is `false`).

        If specified, the browser will attempt to authenticate the certificate provided by the server against the provided certificate hash(es) in order to connect, instead of using the Web public key infrastructure (PKI).
        If any hashes match, the browser knows that the server possesses a trusted certificate and will connect as normal.
        If empty, the user agent uses the same PKI certificate verification procedures it would use for a normal fetch operation.

        This feature allows developers to connect to WebTransport servers that would normally find it challenging to obtain a publicly trusted certificate, such as hosts that are not publicly routable, or ephemeral hosts like virtual machines.

        > [!NOTE]
        > The web application might typically fetch the hashes from a trusted intermediary.
        > For example, you might use a cloud provider to provision VMs that run your WebTransport servers.
        > The provider has trusted access to the server and can request its certificate, generate hashes, and provide these to the application via an API (mediated via PKI) or a cloud console.
        > The web application can now connect directly to the VM-hosted server using the supplied hashes, even though the VM itself does not have a long-lived TLS certificate.

        The certificate must be an X.509v3 certificate with a validity period of less than 2 weeks, and the current time must be within that validity period.
        The format of the public key in the certificate depends on the implementation, but must minimally include ECDSA with the secp256r1 (NIST P-256) named group, and must not include RSA keys.
        An ECSDA key is, therefore, an interoperable default public key format.
        A user agent may add further requirements; these will be listed in the [browser compatibility](#browser_compatibility) section if known.

        Each object in the array has the following properties:
        - `algorithm`
          - : A string with the value: `sha-256` (case-insensitive).
            Note that this string represents the algorithm to use to verify the hash, and that any hash using an unknown algorithm will be ignored.
            At the time of writing, `SHA-256` is the only hash algorithm listed in the specification.

        - `value`
          - : An [`ArrayBuffer`](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or [`DataView`](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing the hash value.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `serverCertificateHashes` is specified but the transport protocol does not support this feature.
- `SyntaxError`
  - : Thrown if the specified `url` is invalid, if the scheme is not HTTPS, or if the URL includes a fragment.
    Also thrown if `protocols` contains a duplicate value, a value with characters not allowed in a protocol token, or a value whose encoded length is `0` or greater than `512` bytes.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if a `serverCertificateHashes` is set for a non-dedicated connection (in other words, if `allowPooling` is `true`).

## Examples

### Connecting with default options

This example shows how you might construct a `WebTransport` using just a URL, wait for it to connect, and then monitor the transport and report when it closes.

First, we define an `async` method that takes a URL and uses it to construct the `WebTransport` object.
No constructor options are specified, so the connection uses default options: dedicated connection, support for unreliable transports isn't required, default congestion control, and normal Web PKI authentication with the server.
Note that the scheme must be HTTPS, and the port number must be explicitly specified.

Once the [WebTransport.ready](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/ready) promise fulfills, you can start using the connection.

```js
async function initTransport(url) {
  // Initialize transport connection
  const transport = new WebTransport(url);

  // The connection can be used once ready fulfills
  await transport.ready;
  return transport;
}
```

You can respond to the connection closing by waiting for the [WebTransport.closed](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/closed) promise to fulfill.
Errors returned by `WebTransport` operations are of type [WebTransportError](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportError), and contain additional data on top of the standard [DOMException](Web-API-DOMException--e2b088cb9e.md) set.

The `closeTransport()` method below shows how.
Within a `try...catch` block, it uses `await` to wait for the `closed` promise to fulfill or reject, and then reports whether or not the connection closed intentionally or due to an error.

```js
async function closeTransport(transport) {
  // Respond to connection closing
  try {
    await transport.closed;
    console.log(`The HTTP/3 connection to ${url} closed gracefully.`);
  } catch (error) {
    console.error(`The HTTP/3 connection to ${url} closed due to ${error}.`);
  }
}
```

We might call the asynchronous functions above in their own asynchronous function, as shown below.

```js
// Use the transport
async function useTransport(url) {
  const transport = await initTransport(url);

  // Use the transport object to send and receive data
  // …

  // When done, close the transport
  await closeTransport(transport);
}

const url = "https://example.com:4999/wt";
useTransport(url);
```

### Connecting with server certificate hashes

The example below shows the code to construct a `WebTransport` that specifies the `serverCertificateHashes` option.
In this case, the array contains two hashes, both encoded using the SHA-256 algorithm.
Note that the `allowPooling` option must be `false` (the default).

The `value` of each hash can be an `ArrayBuffer`, a `TypedArray` (for example, a `Uint8Array`), or a `DataView`. The example below represents each SHA-256 hash value as a `Uint8Array`; for example, the hexadecimal string `5a1559...` corresponds to the byte values `0x5a`, `0x15`, `0x59`, and so on.

```js
const transport = new WebTransport(url, {
  serverCertificateHashes: [
    {
      // 5a155927eba7996228455e4721e6fe5f739ae15db6915d765e5db302b4f8a274
      algorithm: "sha-256",
      value: new Uint8Array([
        0x5a, 0x15, 0x59, 0x27, 0xeb, 0xa7, 0x99, 0x62, 0x28, 0x45, 0x5e, 0x47,
        0x21, 0xe6, 0xfe, 0x5f, 0x73, 0x9a, 0xe1, 0x5d, 0xb6, 0x91, 0x5d, 0x76,
        0x5e, 0x5d, 0xb3, 0x02, 0xb4, 0xf8, 0xa2, 0x74,
      ]),
    },
    {
      // 7d7094e7a8d3097feff3b5ee84fa5cab58e4de78f38bcfdee5ea8b51f4bfa8fd
      algorithm: "sha-256",
      value: new Uint8Array([
        0x7d, 0x70, 0x94, 0xe7, 0xa8, 0xd3, 0x09, 0x7f, 0xef, 0xf3, 0xb5, 0xee,
        0x84, 0xfa, 0x5c, 0xab, 0x58, 0xe4, 0xde, 0x78, 0xf3, 0x8b, 0xcf, 0xde,
        0xe5, 0xea, 0x8b, 0x51, 0xf4, 0xbf, 0xa8, 0xfd,
      ]),
    },
  ],
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/WebTransport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/WebTransport)

## See also

- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
- [WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets%20API)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [WebTransport over HTTP/3](https://datatracker.ietf.org/doc/html/draft-ietf-webtrans-http3/)
