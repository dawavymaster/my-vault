---
title: 'MDN — CryptoKey: usages property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/usages
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ddff81200080aa08357fd50e84140d117c504d37a2bf7fb14192aa6e30508ca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
---

# MDN — CryptoKey: usages property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [SubtleCrypto: decrypt() method](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md) · [SubtleCrypto: deriveBits() method](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md) · [SubtleCrypto: deriveKey() method](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) · [SubtleCrypto: encrypt() method](Web-API-SubtleCrypto-encrypt--87ffef4070.md) · [SubtleCrypto: sign() method](Web-API-SubtleCrypto-sign--aaa2e216b2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/usages) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cryptokey/usages/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cryptokey/usages/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CryptoKey.usages`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The read-only **`usages`** property of the [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) interface indicates what can be done with the key.

## Value

An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of strings from the following list:

- `"encrypt"`: The key may be used to [encrypt](Web-API-SubtleCrypto-encrypt--87ffef4070.md) messages.
- `"decrypt"`: The key may be used to [decrypt](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md) messages.
- `"sign"`: The key may be used to [sign](Web-API-SubtleCrypto-sign--aaa2e216b2.md) messages.
- `"verify"`: The key may be used to [verify](Web-API-SubtleCrypto-verify--b41291a943.md) signatures.
- `"deriveKey"`: The key may be used in [deriving a new key](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md).
- `"deriveBits"`: The key may be used in [deriving bits](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md).
- `"wrapKey"`: The key may be used to [wrap a key](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md).
- `"unwrapKey"`: The key may be used to [unwrap a key](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md).

## Examples

```js
const rawKey = window.crypto.getRandomValues(new Uint8Array(16));

// Import an AES secret key from an ArrayBuffer containing the raw bytes.
// Takes an ArrayBuffer string containing the bytes, and returns a Promise
// that will resolve to a CryptoKey representing the secret key.
function importSecretKey(rawKey) {
  return window.crypto.subtle.importKey("raw", rawKey, "AES-GCM", true, [
    "encrypt",
    "decrypt",
  ]);
}

importSecretKey(rawKey).then((key) =>
  console.log(
    `The following usages are reported for this key: ${key.usages.toString()}`,
  ),
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/usages)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/usages)
