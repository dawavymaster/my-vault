---
title: MDN — Digital signature
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Digital_signature
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 040b1a667f75f6da2832bd3a855c3860eee9a4b3c7fe012feff7f30c9198d8b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
---

# MDN — Digital signature

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Authentication](Glossary-Authentication--28dc5328c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Digital_signature) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/digital_signature/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/digital_signature/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **digital signature** is an object that can be used to [authenticate](Glossary-Authentication--28dc5328c7.md) the author of a document or message.

Digital signatures are usually based on [public-key cryptography](https://developer.mozilla.org/en-US/docs/Glossary/public-key%20cryptography), in which a key is created as a pair of keys, with the property that, if some input is encrypted with one key, it can only be decrypted with the other key, and vice versa.

The creator of the key pair makes one of the keys public and keeps the other one private. To sign a document, the key pair's owner creates a [hash](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) of the document and encrypts it with the private key.

The document and signature are sent to the verifier, who hashes the document, retrieves the public key, and decrypts the signature: if this matches the hash, then the signature has been verified, and the verifier can be confident that it was created by an entity with access to the private key.

The security of a digital signature system depends (among other things) on:

- The private key's owner keeping it safe: if other entities can access the private key, they can impersonate the owner.

- The public key used by the verifier being the genuine counterpart of the owner's private key: if an attacker could trick the verifier into trusting the wrong public key, they could impersonate the owner.

Verifiers often use [digital certificates](https://developer.mozilla.org/en-US/docs/Glossary/digital%20certificate) to check that public keys are genuine.

## See also

- Related glossary terms:
  - [Digital certificate](https://developer.mozilla.org/en-US/docs/Glossary/Digital%20certificate)
  - [Hash function](https://developer.mozilla.org/en-US/docs/Glossary/Hash%20function)
  - [Public-key cryptography](https://developer.mozilla.org/en-US/docs/Glossary/Public-key%20cryptography)
