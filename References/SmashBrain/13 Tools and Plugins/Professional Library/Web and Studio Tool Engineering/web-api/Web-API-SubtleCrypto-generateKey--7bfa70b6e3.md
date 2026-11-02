---
title: 'MDN — SubtleCrypto: generateKey() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/generateKey
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 424e7c491945b581210a176ce3c5b3c7cdd2316997fdf020d876e980c6ac7ae4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 793
---

# MDN — SubtleCrypto: generateKey() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AesKeyGenParams](Web-API-AesKeyGenParams--a1332ba8ef.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [CryptoKeyPair](Web-API-CryptoKeyPair--49e58f12f6.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HmacKeyGenParams](Web-API-HmacKeyGenParams--eb7c9406ec.md) · [RsaHashedKeyGenParams](Web-API-RsaHashedKeyGenParams--d2618dbeed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/generateKey) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/generatekey/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/generatekey/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SubtleCrypto.generateKey`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`generateKey()`** method of the [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) interface is used to generate a new key (for symmetric algorithms) or key pair (for public-key algorithms).

## Syntax

```js-nolint
generateKey(algorithm, extractable, keyUsages)
```

### Parameters

- `algorithm`
  - : An object defining the type of key to generate and providing extra algorithm-specific parameters.
    - For [RSASSA-PKCS1-v1_5](Web-API-SubtleCrypto-sign--aaa2e216b2.md), [RSA-PSS](Web-API-SubtleCrypto-sign--aaa2e216b2.md),
      or [RSA-OAEP](Web-API-SubtleCrypto-encrypt--87ffef4070.md):
      pass an [`RsaHashedKeyGenParams`](Web-API-RsaHashedKeyGenParams--d2618dbeed.md) object.
    - For [ECDSA](Web-API-SubtleCrypto-sign--aaa2e216b2.md) or [ECDH](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md):
      pass an [`EcKeyGenParams`](https://developer.mozilla.org/en-US/docs/Web/API/EcKeyGenParams) object.
    - For [HMAC](Web-API-SubtleCrypto-sign--aaa2e216b2.md): pass an [`HmacKeyGenParams`](Web-API-HmacKeyGenParams--eb7c9406ec.md) object.
    - For [AES-CTR](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [AES-CBC](Web-API-SubtleCrypto-encrypt--87ffef4070.md),
      [AES-GCM](Web-API-SubtleCrypto-encrypt--87ffef4070.md), or [AES-KW](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md):
      pass an [`AesKeyGenParams`](Web-API-AesKeyGenParams--a1332ba8ef.md) object.
    - For [Ed25519](Web-API-SubtleCrypto-sign--aaa2e216b2.md): pass the string `Ed25519` or an object of the form `{ name: "Ed25519" }`.
    - For [X25519](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md): pass the string `X25519` or an object of the form `{ name: "X25519" }`.

- `extractable`
  - : A boolean value indicating whether it will be possible to export the key using [SubtleCrypto.exportKey()](Web-API-SubtleCrypto-exportKey--499fe91e8b.md) or [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md).
    Note that when generating asymmetric key pairs (such as RSA or ECDSA), the `extractable` parameter determines whether the private key can be exported; the public key is always extractable.
- `keyUsages`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of strings indicating what can be done with the newly generated key.
    Possible values for array elements are:
    - `encrypt`
      - : The key may be used to [encrypt](Web-API-SubtleCrypto-encrypt--87ffef4070.md) messages.
    - `decrypt`
      - : The key may be used to [decrypt](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md) messages.
    - `sign`
      - : The key may be used to [sign](Web-API-SubtleCrypto-sign--aaa2e216b2.md) messages.
    - `verify`
      - : The key may be used to [verify](Web-API-SubtleCrypto-verify--b41291a943.md) signatures.
    - `deriveKey`
      - : The key may be used in [deriving a new key](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md).
    - `deriveBits`
      - : The key may be used in [deriving bits](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md).
    - `wrapKey`
      - : The key may be used to [wrap a key](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md).
    - `unwrapKey`
      - : The key may be used to [unwrap a key](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) (for symmetric algorithms) or a [CryptoKeyPair](Web-API-CryptoKeyPair--49e58f12f6.md) (for public-key algorithms).

### Exceptions

The promise is rejected when the following exception is encountered:

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when the result is a [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) of type `secret` or `private` but `keyUsages` is empty, or invalid for the algorithm type.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when the result is a [CryptoKeyPair](Web-API-CryptoKeyPair--49e58f12f6.md) and its `privateKey.usages` attribute is empty, or invalid for the algorithm type.

## Examples

> [!NOTE]
> You can [try the working examples](https://mdn.github.io/dom-examples/web-crypto/encrypt-decrypt/index.html) on GitHub.

### RSA key pair generation

This code generates an RSA-OAEP encryption key pair.
[See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/rsa-oaep.js)

```js
let keyPair = await window.crypto.subtle.generateKey(
  {
    name: "RSA-OAEP",
    modulusLength: 4096,
    publicExponent: new Uint8Array([1, 0, 1]),
    hash: "SHA-256",
  },
  true,
  ["encrypt", "decrypt"],
);
```

### Elliptic curve key pair generation

This code generates an ECDSA signing key pair.
[See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/sign-verify/ecdsa.js)

```js
let keyPair = await window.crypto.subtle.generateKey(
  {
    name: "ECDSA",
    namedCurve: "P-384",
  },
  true,
  ["sign", "verify"],
);
```

### HMAC key generation

This code generates an HMAC signing key.
[See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/sign-verify/hmac.js)

```js
let key = await window.crypto.subtle.generateKey(
  {
    name: "HMAC",
    hash: { name: "SHA-512" },
  },
  true,
  ["sign", "verify"],
);
```

### AES key generation

This code generates an AES-GCM encryption key.
[See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-gcm.js)

```js
let key = await window.crypto.subtle.generateKey(
  {
    name: "AES-GCM",
    length: 256,
  },
  true,
  ["encrypt", "decrypt"],
);
```

### Ed25519 key generation

This code generates an Ed25519 signing key pair.
It is derived from [this source code on GitHub](https://github.com/mdn/dom-examples/blob/main/web-crypto/sign-verify/ed25519.js), which you can [run live here](https://mdn.github.io/dom-examples/web-crypto/sign-verify/).

```html hidden
<input id="run-button" type="button" value="Run" />
<pre id="log">Click "Run" button</pre>
```

```css hidden
#log {
  height: 170px;
  white-space: pre-wrap; /* wrap pre blocks */
  overflow-wrap: break-word; /* break on words */
  overflow-y: auto;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

#### JavaScript

Code for generating a key pair using the `Ed25519` algorithm and logging the information in each key is shown below.
Note that the code is run in a `try..catch` block because not all browsers support this algorithm.

The JavaScript first gets the `#sign-button` and `#message` [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements, then adds a listener for the `click` event on the button.
The event handler clears the log and runs the other operations passing the content of the `<input>` element.

```js
const button = document.querySelector("#run-button");
const input = document.querySelector("#log");

button.addEventListener("click", () => {
  // Clear log
  logElement.innerText = "";
  logElement.scrollTop = logElement.scrollHeight;
  // Run test
  test();
});

async function test() {
  try {
    // Create a key pair and use destructuring assignment to assign to variables
    const { publicKey, privateKey } = await crypto.subtle.generateKey(
      {
        name: "Ed25519",
      },
      true,
      ["sign", "verify"],
    );

    // Log the properties of the keys
    log(`publicKey: ${publicKey}`);
    log(` type: ${publicKey.type}`);
    log(` extractable: ${publicKey.extractable}`);
    log(` algorithm: ${JSON.stringify(publicKey.algorithm)}`);
    log(` usages: ${publicKey.usages}`);
    log(`privateKey: ${privateKey}`);
    log(` type: ${privateKey.type}`);
    log(` extractable: ${privateKey.extractable}`);
    log(` algorithm: ${JSON.stringify(privateKey.algorithm)}`);
    log(` usages: ${privateKey.usages}`);
  } catch (error) {
    log(error);
  }
}
```

#### Result

The information about the created keys is logged below (or an error string if the browser does not allow the key to be created).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/generateKey)

### X25519 key generation

This code generates an X25519 public and private key pair that can be used in [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) to create a shared key, or in [SubtleCrypto.deriveBits()](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md) to create a shared secret.

```html hidden
<input id="run-button" type="button" value="Run" />
<pre id="log">Click "Run" button</pre>
```

```css hidden
#log {
  height: 170px;
  white-space: pre-wrap; /* wrap pre blocks */
  overflow-wrap: break-word; /* break on words */
  overflow-y: auto;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

#### JavaScript

Code for generating a key pair using the `X25519` algorithm and logging the information in each key is shown below.
Note that the code is run in a `try..catch` block because not all browsers support this algorithm.

The JavaScript first gets the `#run-button` and `#log` [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements, then adds a listener for the `click` event on the button.
The event handler clears the log, generates an X25519 key pair, and logs some of its properties.

```js
const button = document.querySelector("#run-button");
const input = document.querySelector("#log");

button.addEventListener("click", () => {
  // Clear log
  logElement.innerText = "";
  logElement.scrollTop = logElement.scrollHeight;
  // Run test
  test();
});

async function test() {
  try {
    // Create a key pair and use destructuring assignment to assign to variables
    const { publicKey, privateKey } = await crypto.subtle.generateKey(
      {
        name: "X25519",
      },
      true,
      ["deriveKey", "deriveBits"],
    );

    // Log the properties of the keys
    log(`publicKey: ${publicKey}`);
    log(` type: ${publicKey.type}`);
    log(` extractable: ${publicKey.extractable}`);
    log(` algorithm: ${JSON.stringify(publicKey.algorithm)}`);
    log(` usages: ${publicKey.usages}`);
    log(`privateKey: ${privateKey}`);
    log(` type: ${privateKey.type}`);
    log(` extractable: ${privateKey.extractable}`);
    log(` algorithm: ${JSON.stringify(privateKey.algorithm)}`);
    log(` usages: ${privateKey.usages}`);
  } catch (error) {
    log(error);
  }
}
```

#### Result

The information about the created keys is logged below (or an error string if the browser does not allow the key to be created).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/generateKey)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/generateKey)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/generateKey)

## See also

- [Cryptographic key length recommendations](https://www.keylength.com/).
- [NIST Transitioning the Use of Cryptographic Algorithms and Key Lengths](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final).
