---
title: 'MDN — SubtleCrypto: deriveBits() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/deriveBits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bcd2c7b74139b8eb82f4a0645ca1a8a1e075ac2ac65e5470e87cf6f2175dc2f8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 949
---

# MDN — SubtleCrypto: deriveBits() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [EcdhKeyDeriveParams](Web-API-EcdhKeyDeriveParams--e62c61237d.md) · [HkdfParams](Web-API-HkdfParams--faeec6a0a3.md) · [Pbkdf2Params](Web-API-Pbkdf2Params--67b2bc896c.md) · [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/deriveBits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/derivebits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/derivebits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SubtleCrypto.deriveBits`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`deriveBits()`** method of the [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) interface can be used to derive an array of bits from a base key.

It takes as its arguments the base key, the derivation algorithm to use, and the length of the bits to derive.
It returns a [`Promise`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
which will be fulfilled with an
[`ArrayBuffer`](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
containing the derived bits.

This method is very similar to [`SubtleCrypto.deriveKey()`](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), except that `deriveKey()` returns a [`CryptoKey`](Web-API-CryptoKey--4dec4f8b68.md) object rather than an `ArrayBuffer`.
Essentially `deriveKey()` is composed of `deriveBits()` followed by [`importKey()`](Web-API-SubtleCrypto-importKey--f8637082f2.md).

This function supports the same derivation algorithms as `deriveKey()`: ECDH, HKDF, PBKDF2, and X25519.
See [Supported algorithms](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) for some more detail on these algorithms.

## Syntax

```js-nolint
deriveBits(algorithm, baseKey, length)
```

### Parameters

- `algorithm`
  - : An object defining the [derivation algorithm](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) to use.
    - To use [ECDH](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), pass an [`EcdhKeyDeriveParams`](Web-API-EcdhKeyDeriveParams--e62c61237d.md) object, specifying the string `ECDH` as the `name` property.
    - To use [HKDF](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), pass an [`HkdfParams`](Web-API-HkdfParams--faeec6a0a3.md) object.
    - To use [PBKDF2](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), pass a [`Pbkdf2Params`](Web-API-Pbkdf2Params--67b2bc896c.md) object.
    - To use [X25519](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), pass an [`EcdhKeyDeriveParams`](Web-API-EcdhKeyDeriveParams--e62c61237d.md) object, specifying the string `X25519` as the `name` property.
- `baseKey`
  - : A [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) representing the input to the derivation algorithm.
    If `algorithm` is ECDH or X25519, this will be the private key.
    Otherwise it will be the initial key material for the derivation function: for example, for PBKDF2 it might be a password, imported as a `CryptoKey` using [`SubtleCrypto.importKey()`](Web-API-SubtleCrypto-importKey--f8637082f2.md).
- `length`
  - : A number representing the number of bits to derive.
    To be compatible with all browsers, the number should be a multiple of 8.

### Return value

A [`Promise`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
that fulfills with an [`ArrayBuffer`](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
containing the derived bits.

### Exceptions

The promise is rejected when one of the following exceptions are encountered:

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Raised if the _length_ parameter of the `deriveBits()` call is negative, non-finite (`NaN` or `Infinity`), or greater than 4294967295 (`2^32 - 1`).
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised for reasons specific to the requested derivation algorithm.
    - For HKDF and PBKDF2, raised if the [`length`](#length) parameter is `null` or is not a multiple of 8.
    - For PBKDF2, also raised if the `iterations` parameter is zero.
    - For ECDH and X25519, raised if the requested `length` is greater than the number of bits the algorithm can derive (256 bits for X25519; the field size of the curve for ECDH).
      For X25519 only, if the derived secret is all zero.
- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when the base key is not a key for the requested derivation algorithm or if the [`CryptoKey.usages`](Web-API-CryptoKey--4dec4f8b68.md) value of that key doesn't contain `deriveBits`.
    For ECDH and X25519, also raised when the public key passed in `algorithm` is not a public key, the base key is not a private key, or the two keys don't share the same algorithm (and, for ECDH, the same curve).
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when trying to use an algorithm that is either unknown or isn't suitable for derivation.

## Supported algorithms

See the [Supported algorithms section of the `deriveKey()` documentation](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md).

## Examples

> [!NOTE]
> You can [try the working examples](https://mdn.github.io/dom-examples/web-crypto/derive-bits/index.html) on GitHub.

### ECDH

In this example Alice and Bob each generate an ECDH key pair.

We then use Alice's private key and Bob's public key to derive a shared secret.
[See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/derive-bits/ecdh.js)

```js
async function deriveSharedSecret(privateKey, publicKey) {
  const sharedSecret = await window.crypto.subtle.deriveBits(
    {
      name: "ECDH",
      namedCurve: "P-384",
      public: publicKey,
    },
    privateKey,
    128,
  );

  const buffer = new Uint8Array(sharedSecret, 0, 5);
  const sharedSecretValue = document.querySelector(".ecdh .derived-bits-value");
  sharedSecretValue.classList.add("fade-in");
  sharedSecretValue.addEventListener("animationend", () => {
    sharedSecretValue.classList.remove("fade-in");
  });
  sharedSecretValue.textContent = `${buffer}…[${sharedSecret.byteLength} bytes total]`;
}

// Generate 2 ECDH key pairs: one for Alice and one for Bob
// In more normal usage, they would generate their key pairs
// separately and exchange public keys securely
const generateAliceKeyPair = window.crypto.subtle.generateKey(
  {
    name: "ECDH",
    namedCurve: "P-384",
  },
  false,
  ["deriveBits"],
);

const generateBobKeyPair = window.crypto.subtle.generateKey(
  {
    name: "ECDH",
    namedCurve: "P-384",
  },
  false,
  ["deriveBits"],
);

Promise.all([generateAliceKeyPair, generateBobKeyPair]).then((values) => {
  const aliceKeyPair = values[0];
  const bobKeyPair = values[1];

  const deriveBitsButton = document.querySelector(".ecdh .derive-bits-button");
  deriveBitsButton.addEventListener("click", () => {
    // Alice then generates a secret using her private key and Bob's public key.
    // Bob could generate the same secret using his private key and Alice's public key.
    deriveSharedSecret(aliceKeyPair.privateKey, bobKeyPair.publicKey);
  });
});
```

### X25519

In this example Alice and Bob each generate an X25519 key pair.
We then use Alice's private key and Bob's public key to derive a secret, and compare that with the secret generated using Bob's private key and Alice's public key to show that they are shared/identical.

#### HTML

The HTML defines two buttons.
The "Change keys" button is pressed to generate new key pairs for Alice and Bob.
The "Derive bits" button is pressed to derive a shared secret with the current set of key pairs.

```html
<input id="buttonDeriveKeys" type="button" value="Derive bits" />
<input id="buttonChangeKeys" type="button" value="Change keys" />
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 150px;
  width: 90%;
  white-space: pre-wrap; /* wrap pre blocks */
  overflow-wrap: break-word; /* break on words */
  overflow-y: auto;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

The function to generate a shared secret using the X25519 algorithm is shown below.
This takes a private key from one party and the public key from another.

```js
async function deriveSharedSecret(privateKey, publicKey) {
  return await window.crypto.subtle.deriveBits(
    {
      name: "X25519",
      public: publicKey,
    },
    privateKey,
    128,
  );
}
```

The code below adds a function to generate new keys for Alice and Bob.
This is done the first time the JavaScript is loaded, and repeated whenever the "Change keys" button is pressed (this allows us to see the effect of changing the keys on the shared secret).

```js
let aliceKeyPair;
let bobKeyPair;

async function changeKeys() {
  try {
    aliceKeyPair = await window.crypto.subtle.generateKey(
      {
        name: "X25519",
      },
      false,
      ["deriveBits"],
    );

    bobKeyPair = await window.crypto.subtle.generateKey(
      {
        name: "X25519",
      },
      false,
      ["deriveBits"],
    );

    log("Keys changed");
  } catch (e) {
    log(e);
  }
}

changeKeys();

const changeKeysButton = document.querySelector("#buttonChangeKeys");

// Generate 2 X25519 key pairs: one for Alice and one for Bob
// In more normal usage, they would generate their key pairs
// separately and exchange public keys securely
changeKeysButton.addEventListener("click", changeKeys);
```

The code below adds a handler function that is invoked every time the "Derive bits" button is pressed.
The handler generates the shared secrets for Alice and Bob using the `deriveSharedSecret()` method defined above, and logs them for easy comparison.

```js
const deriveBitsButton = document.querySelector("#buttonDeriveKeys");

deriveBitsButton.addEventListener("click", async () => {
  // Generate 2 X25519 key pairs: one for Alice and one for Bob
  // In more normal usage, they would generate their key pairs
  // separately and exchange public keys securely

  // Alice then generates a secret using her private key and Bob's public key.
  // Bob could generate the same secret using his private key and Alice's public key.

  const sharedSecretAlice = await deriveSharedSecret(
    aliceKeyPair.privateKey,
    bobKeyPair.publicKey,
  );

  let buffer = new Uint8Array(sharedSecretAlice, 0, 10);
  log(`${buffer}…[${sharedSecretAlice.byteLength} bytes total] (Alice secret)`);

  const sharedSecretBob = await deriveSharedSecret(
    bobKeyPair.privateKey,
    aliceKeyPair.publicKey,
  );

  buffer = new Uint8Array(sharedSecretBob, 0, 10);
  log(`${buffer}…[${sharedSecretAlice.byteLength} bytes total] (Bob secret)`);
});
```

#### Result

Press the "Derive bits" button to generate and log a shared secret from Bob and Alice's keys.
Press the "Change keys" button to change the X25519 keys used by both parties.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/deriveBits)

### PBKDF2

In this example we ask the user for a password, then use it to derive some bits using PBKDF2.
[See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/derive-bits/pbkdf2.js)

```js
let salt;

/*
Get some key material to use as input to the deriveBits method.
The key material is a password supplied by the user.
*/
function getKeyMaterial() {
  const password = window.prompt("Enter your password");
  const enc = new TextEncoder();
  return window.crypto.subtle.importKey(
    "raw",
    enc.encode(password),
    { name: "PBKDF2" },
    false,
    ["deriveBits", "deriveKey"],
  );
}

/*
Derive some bits from a password supplied by the user.
*/
async function getDerivedBits() {
  const keyMaterial = await getKeyMaterial();
  salt = window.crypto.getRandomValues(new Uint8Array(16));
  const derivedBits = await window.crypto.subtle.deriveBits(
    {
      name: "PBKDF2",
      salt,
      iterations: 100000,
      hash: "SHA-256",
    },
    keyMaterial,
    256,
  );

  const buffer = new Uint8Array(derivedBits, 0, 5);
  const derivedBitsValue = document.querySelector(
    ".pbkdf2 .derived-bits-value",
  );
  derivedBitsValue.classList.add("fade-in");
  derivedBitsValue.addEventListener("animationend", () => {
    derivedBitsValue.classList.remove("fade-in");
  });
  derivedBitsValue.textContent = `${buffer}…[${derivedBits.byteLength} bytes total]`;
}

const deriveBitsButton = document.querySelector(".pbkdf2 .derive-bits-button");
deriveBitsButton.addEventListener("click", () => {
  getDerivedBits();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/deriveBits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/deriveBits)

## See also

- [HKDF specification](https://datatracker.ietf.org/doc/html/rfc5869).
- [NIST guidelines for password-based key derivation](https://csrc.nist.gov/pubs/sp/800/132/final).
- [Password storage cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
- [Advice on choosing an iteration count for PBKDF2](https://security.stackexchange.com/questions/3959/recommended-of-iterations-when-using-pbkdf2-sha256/3993#3993).
