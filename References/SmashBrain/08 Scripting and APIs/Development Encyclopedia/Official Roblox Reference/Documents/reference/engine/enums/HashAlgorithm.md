---
title: HashAlgorithm — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/HashAlgorithm.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HashAlgorithm.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HashAlgorithm

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HashAlgorithm.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A Cryptographic hash function to use in [EncodingService](../classes/EncodingService.md) methods.


A
[Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function)
to use in [EncodingService](../classes/EncodingService.md) methods.


## Items

### Blake2b

Used to compute a 256-bit (32-byte) hash digest using the
[BLAKE2b](https://en.wikipedia.org/wiki/BLAKE2) algorithm.


**Value:** 0

### Blake3

Used to compute a 256-bit (32-byte) hash digest using the
[BLAKE3](https://en.wikipedia.org/wiki/BLAKE3) algorithm.


**Value:** 1

### Md5

Used to compute a 128-bit (16-byte) hash digest using the
[MD5](https://en.wikipedia.org/wiki/MD5) algorithm.


**Value:** 2

### Sha1

Used to compute a 160-bit (20-byte) hash digest using the
[SHA-1](https://en.wikipedia.org/wiki/SHA-1) algorithm.


**Value:** 3

### Sha256

Used to compute a 256-bit (32-byte) hash digest using the
[SHA256](https://en.wikipedia.org/wiki/SHA-2) algorithm.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
