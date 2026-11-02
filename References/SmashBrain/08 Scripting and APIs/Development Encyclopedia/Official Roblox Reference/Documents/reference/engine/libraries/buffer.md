---
title: buffer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-library
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/libraries/buffer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/buffer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# buffer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/buffer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A library of buffer functions.


A buffer is an object that represents a fixed-size mutable block of memory.
The buffer library provides functions for creation and manipulation of buffer
objects, providing all its functions inside the global [buffer](buffer.md)
variable.

Buffer is intended to be used a low-level binary data storage structure,
replacing the uses of [string.pack()](string.md) and [string.unpack()](string.md).
Use cases include reading and writing existing binary formats, working with
data in a more compact form, serialization to custom binary formats, and
general work with native memory types like fixed-length integers and floats.

When passed through Roblox APIs, including sending a buffer through custom
events, the identity of the buffer object is not preserved and the target will
receive a copy. Similar to other limitations, the same buffer object cannot be
used from multiple [Actor](../classes/Actor.md) scripts (Parallel Luau).

Many of the functions accept an offset in bytes from the start of the buffer.
Offset of `0` from the start of the buffer memory block accesses the first
byte. All offsets, counts and sizes should be non-negative integer numbers. If
the bytes that are accessed by any read or write operation are outside the
buffer memory, an error is thrown.

The `read` and `write` methods that work with integers and floats use
[little-endian](https://en.wikipedia.org/wiki/Endianness) encoding.


## Functions

### buffer.create

Creates a buffer.


Creates a buffer of the requested size with all bytes initialized to `0`.
Size limit is 1 GiB, or 1,073,741,824 bytes. Keep in mind that larger
buffers might fail to allocate if device is running low on memory.


**Parameters**

- size (`number`): Size of the buffer in bytes. Must be a positive integer.


**Returns**

- result (`buffer`): 

### buffer.fromstring

Creates a buffer from a string.


Creates a buffer initialized to the contents of the string. The size of
the buffer equals the length of the string.


**Parameters**

- str (`string`): The string whose bytes initialize the new buffer.


**Returns**

- result (`buffer`): 

### buffer.tostring

Converts a buffer to a string.


Returns the buffer data as a string.


**Parameters**

- b (`buffer`): The buffer to convert.


**Returns**

- result (`string`): 

### buffer.len

Returns the size of the buffer in bytes.


Returns the size of the buffer in bytes.


**Parameters**

- b (`buffer`): The buffer to get the size of.


**Returns**

- result (`number`): 

### buffer.readbits

Reads a range of bits into an unsigned integer from the buffer based on a
specific `bitCount` integer from `0` to `32`, inclusive.


Reads a range of bits into an unsigned integer from the buffer based on a
specific `bitCount` integer from `0` to `32`, inclusive. For example:

- `buffer.readbits(b, 0, 8)` is equivalent to
  [buffer.readu8(b, 0)](buffer.md).
- `buffer.readbits(b, 0, 16)` is equivalent to
  [buffer.readu16(b, 0)](buffer.md).
- `buffer.readbits(b, 0, 32)` is equivalent to
  [buffer.readu32(b, 0)](buffer.md).
- `buffer.readbits(b, 0, 24)` reads 24 bits from the buffer.

Note that `0` bit width is supported only to not error in generalized
cases where bit count is dynamic, and reading 0 bits returns `0`. Also
note that, since the max size of the buffer is 1&nbsp;GB, `bitOffset`
cannot be handled as a 32‑bit integer number like byte offset in other
buffer functions.


**Parameters**

- b (`buffer`): The buffer to read from.


- bitOffset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- bitCount (`number`): Integer bit count to read. Error is thrown if this value is not in
range of `0` to `32`, inclusive.


**Returns**

- result (`number`): 

### buffer.readi8

Reads an 8-bit signed integer from the buffer.


Reads the data from the buffer by reinterpreting bytes at the offset as an
8-bit signed integer and converting it into a number.


**Parameters**

- b (`buffer`): The buffer to read from.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


**Returns**

- result (`number`): 

### buffer.readu8

Reads an 8-bit unsigned integer from the buffer.


Reads the data from the buffer by reinterpreting bytes at the offset as an
8-bit unsigned integer and converting it into a number.


**Parameters**

- b (`buffer`): The buffer to read from.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


**Returns**

- result (`number`): 

### buffer.readi16

Reads a 16-bit signed integer from the buffer.


Reads the data from the buffer by reinterpreting bytes at the offset as a
16-bit signed integer and converting it into a number.


**Parameters**

- b (`buffer`): The buffer to read from.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


**Returns**

- result (`number`): 

### buffer.readu16

Reads a 16-bit unsigned integer from the buffer.


Reads the data from the buffer by reinterpreting bytes at the offset as a
16-bit unsigned integer and converting it into a number.


**Parameters**

- b (`buffer`): The buffer to read from.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


**Returns**

- result (`number`): 

### buffer.readi32

Reads a 32-bit signed integer from the buffer.


Reads the data from the buffer by reinterpreting bytes at the offset as a
32-bit signed integer and converting it into a number.


**Parameters**

- b (`buffer`): The buffer to read from.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


**Returns**

- result (`number`): 

### buffer.readu32

Reads a 32-bit unsigned integer from the buffer.


Reads the data from the buffer by reinterpreting bytes at the offset as a
32-bit unsigned integer and converting it into a number.


**Parameters**

- b (`buffer`): The buffer to read from.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


**Returns**

- result (`number`): 

### buffer.readf32

Reads a 32-bit floating-point value from the buffer.


Reads the data from the buffer by reinterpreting bytes at the offset as a
32-bit floating-point value and converting it into a number. If the
floating-point value matches any bit patterns that represent `NaN` (not a
number), the returned value may be converted to a different quiet `NaN`
representation.


**Parameters**

- b (`buffer`): The buffer to read from.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


**Returns**

- result (`number`): 

### buffer.readf64

Reads a 64-bit floating-point value from the buffer.


Reads the data from the buffer by reinterpreting bytes at the offset as a
64-bit floating-point value and converting it into a number. If the
floating-point value matches any bit patterns that represent `NaN` (not a
number), the returned value may be converted to a different quiet `NaN`
representation.


**Parameters**

- b (`buffer`): The buffer to read from.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


**Returns**

- result (`number`): 

### buffer.writebits

Writes data to the buffer based on a specific `bitCount` integer from `0`
to `32`, inclusive.


Writes data to the buffer based on a specific `bitCount` integer from `0`
to `32`, inclusive. `value` is treated as an unsigned 32‑bit number and
only `bitCount` least significant bits are written.

Note that `0` bit width is supported only to not error in generalized
cases where bit count is dynamic, and writing 0 bits has no effect. Also
note that, since the max size of the buffer is 1&nbsp;GB, `bitOffset`
cannot be handled as a 32‑bit integer number like byte offset in other
buffer functions.


**Parameters**

- b (`buffer`): The buffer to write to.


- bitOffset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- bitCount (`number`): Integer bit count to write. Error is thrown if this value is not in
range of `0` to `32`, inclusive.


- value (`number`): Unsigned 32‑bit number. Only `bitCount` least significant bits are
written.


**Returns**

- result (`()`): 

### buffer.writei8

Writes an 8-bit signed integer to the buffer.


Writes data to the buffer by converting the number into an 8-bit signed
integer and writing a single byte.


**Parameters**

- b (`buffer`): The buffer to write to.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`number`): An integer number in range [-128, 127].


**Returns**

- result (`()`): 

### buffer.writeu8

Writes an 8-bit unsigned integer to the buffer.


Writes data to the buffer by converting the number into an 8-bit unsigned
integer and writing a single byte.


**Parameters**

- b (`buffer`): The buffer to write to.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`number`): An integer number in range [0, 255].


**Returns**

- result (`()`): 

### buffer.writei16

Writes a 16-bit signed integer to the buffer.


Writes data to the buffer by converting the number into a 16-bit signed
integer and reinterpreting it as individual bytes.


**Parameters**

- b (`buffer`): The buffer to write to.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`number`): An integer number in range [-32,768, 32,767].


**Returns**

- result (`()`): 

### buffer.writeu16

Writes a 16-bit unsigned integer to the buffer.


Writes data to the buffer by converting the number into a 16-bit unsigned
integer and reinterpreting it as individual bytes.


**Parameters**

- b (`buffer`): The buffer to write to.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`number`): An integer number in range [0, 65,535].


**Returns**

- result (`()`): 

### buffer.writei32

Writes a 32-bit signed integer to the buffer.


Writes data to the buffer by converting the number into a 32-bit signed
integer and reinterpreting it as individual bytes.


**Parameters**

- b (`buffer`): The buffer to write to.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`number`): An integer number in range [-2,147,483,648, 2,147,483,647].


**Returns**

- result (`()`): 

### buffer.writeu32

Writes a 32-bit unsigned integer to the buffer.


Writes data to the buffer by converting the number into a 32-bit unsigned
integer and reinterpreting it as individual bytes.


**Parameters**

- b (`buffer`): The buffer to write to.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`number`): An integer number in range [0, 4,294,967,295].


**Returns**

- result (`()`): 

### buffer.writef32

Writes a 32-bit floating-point value to the buffer.


Writes data to the buffer by converting the number into a 32-bit
floating-point value and reinterpreting it as individual bytes.


**Parameters**

- b (`buffer`): The buffer to write to.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`number`): A single-precision floating-point number.


**Returns**

- result (`()`): 

### buffer.writef64

Writes a 64-bit floating-point value to the buffer.


Writes data to the buffer by converting the number into a 64-bit
floating-point value and reinterpreting it as individual bytes.


**Parameters**

- b (`buffer`): The buffer to write to.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`number`): A double-precision floating-point number.


**Returns**

- result (`()`): 

### buffer.readstring

Reads a string from the buffer.


Reads a string of length `count` from the buffer at the specified
`offset`.


**Parameters**

- b (`buffer`): The buffer to read from.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- count (`number`): Length to read.


**Returns**

- result (`string`): 

### buffer.writestring

Writes a string to the buffer.


Writes data from a string into the buffer at the specified `offset`. If an
optional `count` is specified, only `count` bytes are taken from the
string.


**Parameters**

- b (`buffer`): The buffer to write to.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`string`): Data to write.


- count (`number?`): Number of bytes to take from the string. This value cannot be larger
than the string length.


**Returns**

- result (`()`): 

### buffer.copy

Copies bytes between buffers.


Copies `count` bytes from `source` starting at offset `sourceOffset` into
the `target` at `targetOffset`.

It's possible for `source` and `target` to be the same. Copying an
overlapping region inside the same buffer acts as if the source region is
copied into a temporary buffer and then that buffer is copied over to the
target.


**Parameters**

- target (`buffer`): Buffer to copy data into.


- targetOffset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- source (`buffer`): Buffer to take the data from.


- sourceOffset (`number?`): Offset from the beginning of the buffer memory, starting from `0`.


- count (`number?`): Number of bytes to copy. If omitted, the whole `source` data starting
from `sourceOffset` is taken.


**Returns**

- result (`()`): 

### buffer.fill

Sets a region of the buffer memory to some 8-bit unsigned integer value.


Sets `count` bytes in the buffer starting at the specified `offset` to
`value`.


**Parameters**

- b (`buffer`): Buffer to write the data into.


- offset (`number`): Offset from the beginning of the buffer memory, starting from `0`.


- value (`number`): An integer number in range [0, 255].


- count (`number?`): Number of bytes to write. If omitted, all bytes after the specified
offset are set.


**Returns**

- result (`()`):

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20libraries.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Libraries.md#buffer) — 23 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
