---
title: MDN — SubtleCrypto
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3f48fec83a48e5e80f5f0f3409b0b3b2aad33d51c5950cd429fa54b6678d660
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1789
---

# MDN — SubtleCrypto

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [CryptoKeyPair](Web-API-CryptoKeyPair--49e58f12f6.md) · [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) · [SubtleCrypto: decrypt() method](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md) · [SubtleCrypto: deriveBits() method](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md) · [SubtleCrypto: deriveKey() method](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SubtleCrypto`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`SubtleCrypto`** interface of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) provides a number of low-level cryptographic functions.

The interface name includes the term "subtle" to indicate that many of its algorithms have subtle usage requirements, and hence that it must be used carefully in order to provide suitable security guarantees.

An instance of `SubtleCrypto` is available as the [subtle](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/subtle) property of the [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto) interface, which in turn is available in windows through the [Window.crypto](https://developer.mozilla.org/en-US/docs/Web/API/Window/crypto) property and in workers through the [WorkerGlobalScope.crypto](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/crypto) property.

> [!WARNING]
> This API provides a number of low-level cryptographic primitives. It's very easy to misuse them, and the pitfalls involved can be very subtle.
>
> Even assuming you use the basic cryptographic functions correctly, secure key management and overall security system design are extremely hard to get right, and are generally the domain of specialist security experts.
>
> Errors in security system design and implementation can make the security of the system completely ineffective.
>
> Please learn and experiment, but don't guarantee or imply the security of your work before an individual knowledgeable in this subject matter thoroughly reviews it. The [Crypto 101 Course](https://www.crypto101.io/) can be a great place to start learning about the design and implementation of secure systems.

## Instance properties

_This interface doesn't inherit any properties, as it has no parent interface._

## Instance methods

_This interface doesn't inherit any methods, as it has no parent interface._

- [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with the encrypted data corresponding to the clear text, algorithm, and key given as parameters.
- [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with the clear data corresponding to the encrypted text, algorithm, and key given as parameters.
- [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with the signature corresponding to the text, algorithm, and key given as parameters.
- [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a boolean value indicating if the signature given as a parameter matches the text, algorithm, and key that are also given as parameters.
- [SubtleCrypto.digest()](Web-API-SubtleCrypto-digest--2ef8abf045.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a digest generated from the algorithm and text given as parameters.
- [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a newly-generated [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md), for symmetrical algorithms, or a [CryptoKeyPair](Web-API-CryptoKeyPair--49e58f12f6.md), containing two newly generated keys, for asymmetrical algorithms. These will match the algorithm, usages, and extractability given as parameters.
- [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a newly generated [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) derived from the master key and specific algorithm given as parameters.
- [SubtleCrypto.deriveBits()](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a newly generated buffer of pseudo-random bits derived from the master key and specific algorithm given as parameters.
- [SubtleCrypto.importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) corresponding to the format, the algorithm, raw key data, usages, and extractability given as parameters.
- [SubtleCrypto.exportKey()](Web-API-SubtleCrypto-exportKey--499fe91e8b.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with the raw key data containing the key in the requested format.
- [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a wrapped symmetric key for usage (transfer and storage) in insecure environments. The wrapped key matches the format specified in the given parameters, and wrapping is done by the given wrapping key, using the specified algorithm.
- [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) corresponding to the wrapped key given in the parameter.

## Using SubtleCrypto

We can split the functions implemented by this API into two groups: cryptography functions and key management functions.

### Cryptography functions

These are the functions you can use to implement security features such as privacy and authentication in a system. The `SubtleCrypto` API provides the following cryptography functions:

- [sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) and [verify()](Web-API-SubtleCrypto-verify--b41291a943.md): create and verify digital signatures.
- [encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md) and [decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md): encrypt and decrypt data.
- [digest()](Web-API-SubtleCrypto-digest--2ef8abf045.md): create a fixed-length, collision-resistant digest of some data.

### Key management functions

Except for [digest()](Web-API-SubtleCrypto-digest--2ef8abf045.md), all the cryptography functions in the API use cryptographic keys. In the `SubtleCrypto` API a cryptographic key is represented using a [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) object. To perform operations like signing and encrypting, you pass a [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) object into the [sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) or [encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md) function.

#### Generating and deriving keys

The [generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) and [deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) functions both create a new [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) object.

The difference is that `generateKey()` will generate a new distinct key value each time you call it, while `deriveKey()` derives a key from some initial keying material. If you provide the same keying material to two separate calls to `deriveKey()`, you will get two `CryptoKey` objects that have the same underlying value. This is useful if, for example, you want to derive an encryption key from a password and later derive the same key from the same password to decrypt the data.

#### Importing and exporting keys

To make keys available outside your app, you need to export the key, and that's what [exportKey()](Web-API-SubtleCrypto-exportKey--499fe91e8b.md) is for. You can choose one of a number of export formats.

The inverse of `exportKey()` is [importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md). You can import keys from other systems, and support for standard formats like [PKCS #8](https://datatracker.ietf.org/doc/html/rfc5208) and [JSON Web Key](https://datatracker.ietf.org/doc/html/rfc7517) helps you do this. The `exportKey()` function exports the key in an unencrypted format.

If the key is sensitive you should use [wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md), which exports the key and then encrypts it using another key; the API calls a "key-wrapping key".

The inverse of `wrapKey()` is [unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), which decrypts then imports the key.

#### Storing keys

`CryptoKey` is a [serializable object](https://developer.mozilla.org/en-US/docs/Glossary/serializable%20object), which allows keys to be stored and retrieved using standard web storage APIs.

The specification expects that most developers will use the [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md), storing `CryptoKey` objects against some key string identifier that is meaningful to the application, along with any other metadata it finds useful.
This allows the storage and retrieval of the `CryptoKey` without having to expose its underlying key material to the application or the JavaScript environment.

### Supported algorithms

The cryptographic functions provided by the Web Crypto API can be performed by one or more different _cryptographic algorithms_: the `algorithm` argument to the function indicates which algorithm to use. Some algorithms need extra parameters: in these cases the `algorithm` argument is a dictionary object that includes the extra parameters.

The table below summarizes which algorithms are suitable for which cryptographic operations:

<table class="standard-table">
  <thead>
    <tr>
      <th scope="row"></th>
      <th scope="col">
        <a href="Web-API-SubtleCrypto-sign--aaa2e216b2.md">sign</a><br /><a href="Web-API-SubtleCrypto-verify--b41291a943.md">verify</a>
      </th>
      <th scope="col">
        <a href="Web-API-SubtleCrypto-encrypt--87ffef4070.md">encrypt</a><br /><a href="Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md">decrypt</a>
      </th>
      <th scope="col">
        <a href="Web-API-SubtleCrypto-digest--2ef8abf045.md">digest</a>
      </th>
      <th scope="col">
        <a href="Web-API-SubtleCrypto-deriveBits--bf14d01de6.md">deriveBits</a><br /><a href="Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md">deriveKey</a>
      </th>
      <th scope="col">
        <a href="Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md">wrapKey</a><br /><a href="Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md">unwrapKey</a>
      </th>
      <th scope="col">
        <a href="Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md">generateKey</a><br /><a href="Web-API-SubtleCrypto-exportKey--499fe91e8b.md">exportKey</a>
      </th>
      <th scope="col">
        <a href="Web-API-SubtleCrypto-importKey--f8637082f2.md">importKey</a>
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-sign--aaa2e216b2.md">RSASSA-PKCS1-v1_5</a></th>
      <td>✓</td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-sign--aaa2e216b2.md">RSA-PSS</a></th>
      <td>✓</td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-sign--aaa2e216b2.md">ECDSA</a></th>
      <td>✓</td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-sign--aaa2e216b2.md">Ed25519</a></th>
      <td>✓</td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-sign--aaa2e216b2.md">HMAC</a></th>
      <td>✓</td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-encrypt--87ffef4070.md">RSA-OAEP</a></th>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-encrypt--87ffef4070.md">AES-CTR</a></th>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-encrypt--87ffef4070.md">AES-CBC</a></th>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-encrypt--87ffef4070.md">AES-GCM</a></th>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md">AES-KW</a></th>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-digest--2ef8abf045.md">SHA-1</a></th>
      <td></td>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-digest--2ef8abf045.md">SHA-256</a></th>
      <td></td>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-digest--2ef8abf045.md">SHA-384</a></th>
      <td></td>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-digest--2ef8abf045.md">SHA-512</a></th>
      <td></td>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md">ECDH</a></th>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md">X25519</a></th>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td></td>
      <td>✓</td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md">HKDF</a></th>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td>✓</td>
    </tr>
    <tr>
      <th scope="row"><a href="Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md">PBKDF2</a></th>
      <td></td>
      <td></td>
      <td></td>
      <td>✓</td>
      <td></td>
      <td></td>
      <td>✓</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto)

## See also

- [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)
- [Non-cryptographic uses of SubtleCrypto](Web-API-Web_Crypto_API-Non-cryptographic_uses_of_subtle_crypto--a6c88aafbf.md)
- [Web security](../web-security/Web-Security--9f10cefc0d.md)
- [Privacy, permissions, and information security](../web-privacy/Web-Privacy--0ba38ab3ea.md)
- [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto) and [Crypto.subtle](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/subtle).
- [Crypto 101](https://www.crypto101.io/): an introductory course on cryptography.
