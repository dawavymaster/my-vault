---
title: EncodingService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/EncodingService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EncodingService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# EncodingService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EncodingService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service providing common encoding, hashing, and compression methods.


Service providing common encoding, hashing, and compression methods.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### EncodingService:Base64Decode

Decodes a Base64-encoded buffer into a new buffer containing the original
binary data.


Method takes a [buffer](../libraries/buffer.md) with data encoded in Base64 format and
decodes it into a new [buffer](../libraries/buffer.md).

If the input is not valid Base64 data, this method throws an error.

Base64 data is most often used for binary data encoding, so these
functions are designed to work on [buffer](../libraries/buffer.md) values.

If the data is stored in a string, [buffer.fromstring](../libraries/buffer.md) can be used
to quickly convert it into a buffer.


**Parameters**

- input (`buffer`): [buffer](../libraries/buffer.md) containing Base64 data to decode


**Returns**

- result (`buffer`): [buffer](../libraries/buffer.md) with the decoded result


**Security:** None

**Thread Safety:** Safe

### EncodingService:Base64Encode

Encodes binary data from a buffer into Base64 format, returning the result
as a new buffer.


Method takes a [buffer](../libraries/buffer.md) with binary data and encodes it using
Base64.

Encoded result is returned as a new [buffer](../libraries/buffer.md).


**Parameters**

- input (`buffer`): [buffer](../libraries/buffer.md) containing binary data to encode


**Returns**

- result (`buffer`): [buffer](../libraries/buffer.md) with the encoded result


**Security:** None

**Thread Safety:** Safe

### EncodingService:CompressBuffer

Compresses binary buffer data using the specified algorithm and
compression level.


Compresses the binary data stored in a [buffer](../libraries/buffer.md) using the
specified compression algorithm and compression level. The higher the
compression level, the longer it takes to compress, but the resulting
compression ratio might increase.

For [CompressionAlgorithm.Zstd](../enums/CompressionAlgorithm.md), the allowed compression values are
from -7 to 22 inclusive.


**Parameters**

- input (`buffer`): [buffer](../libraries/buffer.md) with binary data to compress


- algorithm (`CompressionAlgorithm`): [CompressionAlgorithm](../enums/CompressionAlgorithm.md) to use for compression


- compressionLevel (`int`): optional integer compression level to use


**Returns**

- result (`buffer`): [buffer](../libraries/buffer.md) with compressed binary data


**Security:** None

**Thread Safety:** Safe

### EncodingService:ComputeBufferHash

Computes a cryptographic hash of a buffer's binary data using the
specified algorithm.


Uses a
[cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function)
to compute a hash of the input [buffer](../libraries/buffer.md). Returns a new
[buffer](../libraries/buffer.md) with the binary data.

See descriptions of [HashAlgorithm](../enums/HashAlgorithm.md) to learn of the supported digest
size for each hash.

#### Do not use this for passwords

None of these hashes are password hashing algorithms. They were designed
to be fast to execute, whereas password hashing should never be fast. You
shouldn't use this function for computing password hashes that will be
stored, or for deriving keys from passwords.


**Parameters**

- input (`buffer`): [buffer](../libraries/buffer.md) with binary data to compute hash for


- algorithm (`HashAlgorithm`): [HashAlgorithm](../enums/HashAlgorithm.md) cryptographic hash function


**Returns**

- result (`buffer`): [buffer](../libraries/buffer.md) with the binary data of the hash


**Security:** None

**Thread Safety:** Safe

### EncodingService:ComputeStringHash

Computes a cryptographic hash of a string using the specified algorithm.


Uses a
[cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function)
to compute a hash of the input string. Returns a new string with the
binary data.

See descriptions of [HashAlgorithm](../enums/HashAlgorithm.md) to learn of the supported digest
size for each hash.

#### Do not use this for passwords

None of these hashes are password hashing algorithms. They were designed
to be fast to execute, whereas password hashing should never be fast. You
shouldn't use this function for computing password hashes that will be
stored, or for deriving keys from passwords.


**Parameters**

- input (`string`): string to compute the hash for


- algorithm (`HashAlgorithm`): [HashAlgorithm](../enums/HashAlgorithm.md) cryptographic hash function


**Returns**

- result (`string`): String with the binary data of the hash


**Security:** None

**Thread Safety:** Safe

### EncodingService:DecompressBuffer

Decompresses binary buffer data that was compressed with the specified
algorithm.


Decompresses the binary data stored in a [buffer](../libraries/buffer.md) using the
specified compression algorithm.

Decompression might throw an error if the compressed data doesn't contain
expected decompressed size, if it is larger than 1GB or if it is invalid.

It is recommended to use [EncodingService.GetDecompressedBufferSize](EncodingService.md)
to find out the decompressed data size before attempting to decompress.
This is very important if the input buffer contents are outside of your
control (for example, from a client [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md%29)


**Parameters**

- input (`buffer`): [buffer](../libraries/buffer.md) with compressed binary data


- algorithm (`CompressionAlgorithm`): [CompressionAlgorithm](../enums/CompressionAlgorithm.md) to use for decompression


**Returns**

- result (`buffer`): [buffer](../libraries/buffer.md) with the decompressed binary data


**Security:** None

**Thread Safety:** Safe

### EncodingService:GetDecompressedBufferSize

Returns the expected decompressed size of a compressed buffer, or nil if
the size is unknown or invalid.


Reports the size of the decompressed data stored in a compressed
[buffer](../libraries/buffer.md). If the compressed data doesn't have a size or the size
is corrupted or invalid (larger than 1GB), function returns `nil`. When a
`nil` is returned, attempting to use
[EncodingService.DecompressBuffer](EncodingService.md) on this [buffer](../libraries/buffer.md) will
throw an error.


**Parameters**

- input (`buffer`): [buffer](../libraries/buffer.md) with compressed binary data


- algorithm (`CompressionAlgorithm`): [CompressionAlgorithm](../enums/CompressionAlgorithm.md) used to compress it


**Returns**

- result (`int?`): Integer size of the decompressed data or 'nil'


**Security:** None

**Thread Safety:** Safe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#encodingservice) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
