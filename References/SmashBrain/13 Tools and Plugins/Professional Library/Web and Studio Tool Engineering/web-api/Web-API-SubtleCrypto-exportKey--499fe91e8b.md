---
title: 'MDN — SubtleCrypto: exportKey() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/exportKey
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3a096b4aa64789dc030ff3667719515fac5c8aeb9019ef4dd2e3aec5eb49d162
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 399
---

# MDN — SubtleCrypto: exportKey() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) · [SubtleCrypto: importKey() method](Web-API-SubtleCrypto-importKey--f8637082f2.md) · [SubtleCrypto: wrapKey() method](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/exportKey) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/exportkey/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/exportkey/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SubtleCrypto.exportKey`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`exportKey()`** method of the [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md)
interface exports a key: that is, it takes as input a [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) object
and gives you the key in an external, portable format.

To export a key, the key must have [CryptoKey.extractable](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/extractable) set to
`true`.

Keys can be exported in several formats: see [Supported formats](Web-API-SubtleCrypto-importKey--f8637082f2.md) in the
[`SubtleCrypto.importKey()`](Web-API-SubtleCrypto-importKey--f8637082f2.md)
page for details.

Keys are not exported in an encrypted format: to encrypt keys when exporting them use
the
[`SubtleCrypto.wrapKey()`](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md)
API instead.

## Syntax

```js-nolint
exportKey(format, key)
```

### Parameters

- `format`
  - : A string value describing the data format in which the key should be exported. It can be one of the following:
    - `raw`: [Raw](Web-API-SubtleCrypto-importKey--f8637082f2.md) format.
    - `pkcs8`: [PKCS #8](Web-API-SubtleCrypto-importKey--f8637082f2.md) format.
    - `spki`: [SubjectPublicKeyInfo](Web-API-SubtleCrypto-importKey--f8637082f2.md) format.
    - `jwk`: [JSON Web Key](Web-API-SubtleCrypto-importKey--f8637082f2.md) format.
- `key`
  - : The [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) to export.

### Return value

A [`Promise`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

- If `format` was `jwk`, then the promise fulfills
  with a JSON object containing the key.
- Otherwise the promise fulfills with an
  [`ArrayBuffer`](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
  containing the key.

### Exceptions

The promise is rejected when one of the following exceptions is encountered:

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when trying to export a non-extractable key.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when trying to export in an unknown format.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Raised when trying to use an invalid format.

## Examples

> [!NOTE]
> You can [try the working examples](https://mdn.github.io/dom-examples/web-crypto/export-key/index.html) out on GitHub.

### Raw export

This example exports an AES key as an `ArrayBuffer` containing the bytes for
the key. [See the complete code on GitHub](https://github.com/mdn/dom-examples/blob/main/web-crypto/export-key/raw.js).

```js
/*
Export the given key and write it into the "exported-key" space.
*/
async function exportCryptoKey(key) {
  const exported = await window.crypto.subtle.exportKey("raw", key);
  const exportedKeyBuffer = new Uint8Array(exported);

  const exportKeyOutput = document.querySelector(".exported-key");
  exportKeyOutput.textContent = `[${exportedKeyBuffer}]`;
}

/*
Generate an encrypt/decrypt secret key,
then set up an event listener on the "Export" button.
*/
window.crypto.subtle
  .generateKey(
    {
      name: "AES-GCM",
      length: 256,
    },
    true,
    ["encrypt", "decrypt"],
  )
  .then((key) => {
    const exportButton = document.querySelector(".raw");
    exportButton.addEventListener("click", () => {
      exportCryptoKey(key);
    });
  });
```

### PKCS #8 export

This example exports an RSA private signing key as a PKCS #8 object. The exported key
is then PEM-encoded. [See the complete code on GitHub](https://github.com/mdn/dom-examples/blob/main/web-crypto/export-key/pkcs8.js).

```js
/*
Convert an ArrayBuffer into a string
from https://developer.chrome.com/blog/how-to-convert-arraybuffer-to-and-from-string/
*/
function ab2str(buf) {
  return String.fromCharCode.apply(null, new Uint8Array(buf));
}

/*
Export the given key and write it into the "exported-key" space.
*/
async function exportCryptoKey(key) {
  const exported = await window.crypto.subtle.exportKey("pkcs8", key);
  const exportedAsString = ab2str(exported);
  const exportedAsBase64 = window.btoa(exportedAsString);
  const pemExported = `-----BEGIN PRIVATE KEY-----\n${exportedAsBase64}\n-----END PRIVATE KEY-----`;

  const exportKeyOutput = document.querySelector(".exported-key");
  exportKeyOutput.textContent = pemExported;
}

/*
Generate a sign/verify key pair,
then set up an event listener on the "Export" button.
*/
window.crypto.subtle
  .generateKey(
    {
      name: "RSA-PSS",
      // Consider using a 4096-bit key for systems that require long-term security
      modulusLength: 2048,
      publicExponent: new Uint8Array([1, 0, 1]),
      hash: "SHA-256",
    },
    true,
    ["sign", "verify"],
  )
  .then((keyPair) => {
    const exportButton = document.querySelector(".pkcs8");
    exportButton.addEventListener("click", () => {
      exportCryptoKey(keyPair.privateKey);
    });
  });
```

### SubjectPublicKeyInfo export

This example exports an RSA public encryption key as a PEM-encoded SubjectPublicKeyInfo
object. [See the complete code on GitHub](https://github.com/mdn/dom-examples/blob/main/web-crypto/export-key/spki.js).

```js
/*
Convert an ArrayBuffer into a string
from https://developer.chrome.com/blog/how-to-convert-arraybuffer-to-and-from-string/
*/
function ab2str(buf) {
  return String.fromCharCode.apply(null, new Uint8Array(buf));
}

/*
Export the given key and write it into the "exported-key" space.
*/
async function exportCryptoKey(key) {
  const exported = await window.crypto.subtle.exportKey("spki", key);
  const exportedAsString = ab2str(exported);
  const exportedAsBase64 = window.btoa(exportedAsString);
  const pemExported = `-----BEGIN PUBLIC KEY-----\n${exportedAsBase64}\n-----END PUBLIC KEY-----`;

  const exportKeyOutput = document.querySelector(".exported-key");
  exportKeyOutput.textContent = pemExported;
}

/*
Generate an encrypt/decrypt key pair,
then set up an event listener on the "Export" button.
*/
window.crypto.subtle
  .generateKey(
    {
      name: "RSA-OAEP",
      // Consider using a 4096-bit key for systems that require long-term security
      modulusLength: 2048,
      publicExponent: new Uint8Array([1, 0, 1]),
      hash: "SHA-256",
    },
    true,
    ["encrypt", "decrypt"],
  )
  .then((keyPair) => {
    const exportButton = document.querySelector(".spki");
    exportButton.addEventListener("click", () => {
      exportCryptoKey(keyPair.publicKey);
    });
  });
```

### JSON Web Key export

This example exports an ECDSA private signing key as a JSON Web Key object. [See the complete code on GitHub](https://github.com/mdn/dom-examples/blob/main/web-crypto/export-key/jwk.js).

```js
/*
Export the given key and write it into the "exported-key" space.
*/
async function exportCryptoKey(key) {
  const exported = await window.crypto.subtle.exportKey("jwk", key);
  const exportKeyOutput = document.querySelector(".exported-key");
  exportKeyOutput.textContent = JSON.stringify(exported, null, " ");
}

/*
Generate a sign/verify key pair,
then set up an event listener on the "Export" button.
*/
window.crypto.subtle
  .generateKey(
    {
      name: "ECDSA",
      namedCurve: "P-384",
    },
    true,
    ["sign", "verify"],
  )
  .then((keyPair) => {
    const exportButton = document.querySelector(".jwk");
    exportButton.addEventListener("click", () => {
      exportCryptoKey(keyPair.privateKey);
    });
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/exportKey)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/exportKey)

## See also

- [`SubtleCrypto.importKey()`](Web-API-SubtleCrypto-importKey--f8637082f2.md)
- [`SubtleCrypto.wrapKey()`](Web-API-SubtleCrypto-importKey--f8637082f2.md)
- [PKCS #8 format](https://datatracker.ietf.org/doc/html/rfc5208).
- [SubjectPublicKeyInfo format](https://datatracker.ietf.org/doc/html/rfc5280#section-4.1).
- [JSON Web Key format](https://datatracker.ietf.org/doc/html/rfc7517).
