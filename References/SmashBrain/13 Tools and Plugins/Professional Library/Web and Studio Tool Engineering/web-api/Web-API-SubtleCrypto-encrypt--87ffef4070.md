---
title: 'MDN — SubtleCrypto: encrypt() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/encrypt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 47c60da36e36af8cd3d3eae7d367a10c53b23e44a0f6aadf48e8c132f947479a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1127
---

# MDN — SubtleCrypto: encrypt() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AesCtrParams](Web-API-AesCtrParams--dffad65f4d.md) · [AesGcmParams](Web-API-AesGcmParams--7c05fdbe26.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) · [SubtleCrypto: decrypt() method](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/encrypt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/encrypt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/encrypt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SubtleCrypto.encrypt`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`encrypt()`** method of the [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) interface encrypts data.

It takes as its arguments a [key](https://developer.mozilla.org/en-US/docs/Glossary/key) to encrypt with, some algorithm-specific parameters, and the data to encrypt (also known as "plaintext").
It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will be fulfilled with the encrypted data (also known as "ciphertext").

## Syntax

```js-nolint
encrypt(algorithm, key, data)
```

### Parameters

- `algorithm`
  - : An object specifying the [algorithm](#supported_algorithms) to be used and any extra parameters if required:
    - To use [RSA-OAEP](#rsa-oaep), pass an [RsaOaepParams](https://developer.mozilla.org/en-US/docs/Web/API/RsaOaepParams) object.
    - To use [AES-CTR](#aes-ctr), pass an [AesCtrParams](Web-API-AesCtrParams--dffad65f4d.md) object.
    - To use [AES-CBC](#aes-cbc), pass an [AesCbcParams](https://developer.mozilla.org/en-US/docs/Web/API/AesCbcParams) object.
    - To use [AES-GCM](#aes-gcm), pass an [AesGcmParams](Web-API-AesGcmParams--7c05fdbe26.md) object.

- `key`
  - : A [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) containing the key to be used for encryption.
- `data`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
    containing the data to be encrypted (also known as the [plaintext](https://developer.mozilla.org/en-US/docs/Glossary/plaintext)).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the "ciphertext".

### Exceptions

The promise is rejected when the following exceptions are encountered:

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when the requested operation is not valid for the provided key (e.g., invalid encryption algorithm, or invalid key for the specified encryption algorithm).
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when the operation failed for an operation-specific reason (e.g., algorithm parameters of invalid sizes, or AES-GCM plaintext longer than 2<sup>39</sup>−256 bytes). See [Supported algorithms](#supported_algorithms) for length restrictions.

## Supported algorithms

The Web Crypto API provides four algorithms that support the `encrypt()` and `decrypt()` operations.

One of these algorithms — RSA-OAEP — is a [public-key cryptosystem](https://developer.mozilla.org/en-US/docs/Glossary/public-key%20cryptography).

The other three encryption algorithms here are all [symmetric algorithms](https://developer.mozilla.org/en-US/docs/Glossary/Symmetric-key%20cryptography), and they're all based on the same underlying cipher, AES (Advanced Encryption Standard).
The difference between them is the [mode](https://developer.mozilla.org/en-US/docs/Glossary/Block%20cipher%20mode%20of%20operation).
The Web Crypto API supports three different AES modes:

- CTR (Counter Mode)
- CBC (Cipher Block Chaining)
- GCM (Galois/Counter Mode)

It's strongly recommended to use _authenticated encryption_, which includes checks that the ciphertext has not been modified by an attacker.
Authentication helps protect against _chosen-ciphertext_ attacks, in which an attacker can ask the system to decrypt arbitrary messages, and use the result to deduce information about the
secret key.
While it's possible to add authentication to CTR and CBC modes, they do not provide it by default and when implementing it manually one can easily make minor, but serious mistakes.
GCM does provide built-in authentication, and for this reason it's often recommended over the other two AES modes.

> [!NOTE]
> The plaintext length limits below are upper bounds, not guarantees that a browser can encrypt messages of those sizes. The Web Crypto API and the underlying cryptographic implementation can impose additional restrictions, and available memory can further limit the size of the input.

### RSA-OAEP

The RSA-OAEP public-key encryption system is specified in [RFC 8017](https://datatracker.ietf.org/doc/html/rfc8017).

The plaintext must be no longer than `k - 2 * hLen - 2` bytes, where `k` is the RSA modulus length in bytes and `hLen` is the output length in bytes of the hash function associated with the key. For example, a 2048-bit RSA key with SHA-256 can encrypt at most `256 - 2 * 32 - 2 = 190` bytes. Exceeding this limit causes the promise to reject with an `OperationError`. See [RSAES-OAEP encryption](https://datatracker.ietf.org/doc/html/rfc8017#section-7.1.1) for the full constraints.

### AES-CTR

This represents AES in Counter Mode, as specified in [NIST SP800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final).

AES is a block cipher, meaning that it splits the message into blocks and encrypts it a block at a time.
In CTR mode, every time a block of the message is encrypted, an extra block of data is mixed in. This extra block is called the "counter block".

A given counter block value must never be used more than once with the same key:

- Given a message _n_ blocks long, a different counter block must be used for every block.
- If the same key is used to encrypt more than one message, a different counter block must be used for all blocks across all messages.

Typically this is achieved by splitting the initial counter block value into two concatenated parts:

- A [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) (that is, a number that may only be used once). The nonce part of the block stays the same for every block in the message. Each time a new message is to be encrypted, a new nonce is chosen. Nonces don't have to be secret, but they must not be reused with the same key.
- A counter. This part of the block gets incremented each time a block is encrypted.

Essentially: the nonce should ensure that counter blocks are not reused from one message to the next, while the counter should ensure that counter blocks are not reused within a single message.

To prevent the counter from repeating within a message, the caller must ensure that the number of 16-byte blocks, including a final partial block, does not exceed `2 ** length`, where `length` is the counter length in bits specified in [AesCtrParams](Web-API-AesCtrParams--dffad65f4d.md). This is a requirement for secure use, regardless of whether an implementation rejects an oversized message.

> [!NOTE]
> See [Appendix B of the NIST SP800-38A standard](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38a.pdf#%5B%7B%22num%22%3A70%2C%22gen%22%3A0%7D%2C%7B%22name%22%3A%22Fit%22%7D%5D) for more information.

### AES-CBC

This represents AES in Cipher Block Chaining Mode, as specified in [NIST SP800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final).

The [Web Crypto API specification](https://w3c.github.io/webcrypto/#aes-cbc-operations-encrypt) does not define a maximum plaintext length for AES-CBC.

### AES-GCM

This represents AES in Galois/Counter Mode, as specified in [NIST SP800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final).

One major difference between this mode and the others is that GCM is an "authenticated" mode, which means that it includes checks that the ciphertext has not been modified by an attacker.

The GCM specification limits the plaintext for a single encryption operation to `2 ** 39 - 256` bits (64 GiB minus 32 bytes). See section 5.2.1.1 of [NIST SP800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf).

> [!NOTE]
> The [Web Crypto API specification](https://w3c.github.io/webcrypto/#aes-gcm-operations-encrypt) states that plaintext longer than `2 ** 39 - 256` _bytes_ causes an `OperationError`. This threshold is larger than the GCM algorithm's limit above. The smaller GCM limit and any smaller implementation limits still apply.

## Examples

> [!NOTE]
> You can [try the working examples](https://mdn.github.io/dom-examples/web-crypto/encrypt-decrypt/index.html) out on GitHub.

### RSA-OAEP

This code fetches the contents of a text box, encodes it for encryption, and encrypts
it with using RSA-OAEP. [See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/rsa-oaep.js)

```js
function getMessageEncoding() {
  const messageBox = document.querySelector(".rsa-oaep #message");
  let message = messageBox.value;
  let enc = new TextEncoder();
  return enc.encode(message);
}

function encryptMessage(publicKey) {
  let encoded = getMessageEncoding();
  return window.crypto.subtle.encrypt(
    {
      name: "RSA-OAEP",
    },
    publicKey,
    encoded,
  );
}
```

### AES-CTR

This code fetches the contents of a text box, encodes it for encryption, and encrypts it using AES in CTR mode.
[See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-ctr.js)

```js
function getMessageEncoding() {
  const messageBox = document.querySelector(".aes-ctr #message");
  let message = messageBox.value;
  let enc = new TextEncoder();
  return enc.encode(message);
}

function encryptMessage(key) {
  let encoded = getMessageEncoding();
  // counter will be needed for decryption
  counter = window.crypto.getRandomValues(new Uint8Array(16));
  return window.crypto.subtle.encrypt(
    {
      name: "AES-CTR",
      counter,
      length: 64,
    },
    key,
    encoded,
  );
}
```

### AES-CBC

This code fetches the contents of a text box, encodes it for encryption, and encrypts it using AES in CBC mode.
[See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-cbc.js)

```js
function getMessageEncoding() {
  const messageBox = document.querySelector(".aes-cbc #message");
  let message = messageBox.value;
  let enc = new TextEncoder();
  return enc.encode(message);
}

function encryptMessage(key) {
  let encoded = getMessageEncoding();
  // iv will be needed for decryption
  iv = window.crypto.getRandomValues(new Uint8Array(16));
  return window.crypto.subtle.encrypt({ name: "AES-CBC", iv }, key, encoded);
}
```

### AES-GCM

This code fetches the contents of a text box, encodes it for encryption, and encrypts it using AES in GCM mode.
[See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-gcm.js)

```js
function getMessageEncoding() {
  const messageBox = document.querySelector(".aes-gcm #message");
  const message = messageBox.value;
  const enc = new TextEncoder();
  return enc.encode(message);
}

function encryptMessage(key) {
  const encoded = getMessageEncoding();
  // iv will be needed for decryption
  const iv = window.crypto.getRandomValues(new Uint8Array(12));
  return window.crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, encoded);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/encrypt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/encrypt)

## See also

- [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md).
- [RFC 3447](https://datatracker.ietf.org/doc/html/rfc3447) specifies RSAOAEP.
- [NIST SP800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final) specifies CTR mode.
- [NIST SP800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final) specifies CBC mode.
- [NIST SP800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) specifies GCM mode.
