---
title: bit32 — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-library
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/libraries/bit32.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# bit32

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A library of functions to perform bitwise operations.


This library provides functions to perform bitwise operations.

#### Number Limitations

This library treats numbers as unsigned 32-bit integers; numbers will be
converted to this before being used (see image below). Numbers with decimal
numbers are rounded to the nearest whole number.

[Upstream media: 32-bit integer conversion (in hexadecimal)](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/libraries/bit32/32-Bit-Restriction.png)


## Functions

### bit32.arshift

Returns a number after its bits have been arithmetically shifted to the
right by a given displacement.


Returns the number `x` shifted `disp` bits to the right. The number `disp`
may be any representable integer. Negative displacements shift to the
left.

This shift operation is what is called arithmetic shift. Vacant bits on
the left are filled with copies of the higher bit of `x`; vacant bits on
the right are filled with zeros. In particular, displacements with
absolute values higher than 31 result in zero or 0xFFFFFFFF (all original
bits are shifted out).


**Parameters**

- x (`number`): The number whose bits shall be shifted.


- disp (`number`): The integer number of bits to shift by.


**Returns**

- result (`number`): The result of arithmetically shifting `x` by `disp` bits to the right.


### bit32.band

Returns the bitwise AND of all provided numbers.


Returns the bitwise AND of all provided numbers.

Each bit is tested against the following truth table:

<table>
  <thead>
    <tr>
      <th>A</th>
      <th>B</th>
      <th>Output</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>1</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0</td>
      <td>1</td>
      <td>0</td>
    </tr>
    <tr>
      <td>1</td>
      <td>1</td>
      <td>1</td>
    </tr>
  </tbody>
</table>

[Upstream media: Bitwise AND of 3 numbers](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/libraries/bit32/AND.png)


**Parameters**

- numbers (`Tuple`): The numbers to combine with bitwise AND.


**Returns**

- result (`number`): The bitwise AND of all provided numbers.


### bit32.bnot

Returns the bitwise negation of a given number.


Returns the bitwise negation of `x`.

[Upstream media: Negation of a provided number](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/libraries/bit32/NOT.png)

For any integer `x`, the following identity holds:

```lua
local x = 0xF0
assert(bit32.bnot(x) == (-1 - x) % 2^32)
```


**Parameters**

- x (`number`): The number to negate.


**Returns**

- result (`number`): The bitwise negation of `x`.


### bit32.bor

Returns the bitwise OR of all provided numbers.


Returns the bitwise OR of all provided numbers.

Each bit is tested against the following truth table:

<table>
  <thead>
    <tr>
      <th>A</th>
      <th>B</th>
      <th>Output</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>1</td>
      <td>0</td>
      <td>1</td>
    </tr>
    <tr>
      <td>0</td>
      <td>1</td>
      <td>1</td>
    </tr>
    <tr>
      <td>1</td>
      <td>1</td>
      <td>1</td>
    </tr>
  </tbody>
</table>

[Upstream media: Bitwise OR of 3 numbers](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/libraries/bit32/OR.png)


**Parameters**

- numbers (`Tuple`): The numbers to combine with bitwise OR.


**Returns**

- result (`number`): The bitwise OR of all provided numbers.


### bit32.btest

Returns a boolean describing whether the bitwise and of its operands is
different from zero.


Returns `true` if the bitwise AND of all its operands is different from
zero, `false` otherwise. This is functionally equivalent to
`bit32.band(...) ~= 0` but returns a boolean directly without the
intermediate number.

This function is useful for testing whether one or more specific bits are
set in a value. For example, you can check whether a particular flag is
active in a bitmask:

```lua
local flags = 0x5 -- bits 0 and 2 are set
print(bit32.btest(flags, 1)) --> true (bit 0 is set)
print(bit32.btest(flags, 2)) --> false (bit 1 is not set)
print(bit32.btest(flags, 4)) --> true (bit 2 is set)
```

When called with more than two arguments, all values are ANDed together
before the zero-test:

```lua
print(bit32.btest(0xFF, 0x0F, 0x03)) --> true (0xFF & 0x0F & 0x03 == 0x03)
```


**Parameters**

- numbers (`Tuple`): The numbers to test with bitwise AND.


**Returns**

- result (`bool`): True if the bitwise AND of all operands is non-zero, false otherwise.


### bit32.bxor

Returns the bitwise XOR of all provided numbers.


Returns the bitwise XOR of all provided numbers.

Each bit is tested against the following truth table:

<table>
  <thead>
    <tr>
      <th>A</th>
      <th>B</th>
      <th>Output</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>1</td>
      <td>0</td>
      <td>1</td>
    </tr>
    <tr>
      <td>0</td>
      <td>1</td>
      <td>1</td>
    </tr>
    <tr>
      <td>1</td>
      <td>1</td>
      <td>0</td>
    </tr>
  </tbody>
</table>

[Upstream media: Bitwise XOR of 3 numbers](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/libraries/bit32/XOR.png)


**Parameters**

- numbers (`Tuple`): The numbers to combine with bitwise XOR.


**Returns**

- result (`number`): The bitwise XOR of all provided numbers.


### bit32.byteswap

Returns the given number with the order of the bytes swapped.


Reverses the byte order of the 32-bit unsigned integer representation of
`x`. The four bytes are rearranged so that the most-significant byte
becomes the least-significant byte and vice versa, converting between
big-endian and little-endian representations.

```lua
print(bit32.byteswap(0xAABBCCDD)) --> 0xDDCCBBAA
print(bit32.byteswap(0x00000001)) --> 0x01000000
```

This is useful when reading or writing binary data that uses a different
byte order (endianness) than expected, such as network protocols or file
formats that store multi-byte integers in big-endian order.


**Parameters**

- x (`number`): The number whose bytes to swap.


**Returns**

- result (`number`): The number with its byte order reversed.


### bit32.countlz

Returns the number of consecutive zero bits in the 32-bit representation
of the provided number starting from the left-most (most significant) bit.


Returns the number of consecutive zero bits in the 32-bit representation
of the provided number starting from the left-most (most significant) bit.
Returns 32 if the provided number is zero.


**Parameters**

- n (`number`): The number to count leading zeros in.


**Returns**

- result (`number`): The count of consecutive zero bits from the most significant bit, or
32 if `n` is zero.


### bit32.countrz

Returns the number of consecutive zero bits in the 32-bit representation
of the provided number starting from the right-most (least significant)
bit.


Returns the number of consecutive zero bits in the 32-bit representation
of the provided number starting from the right-most (least significant)
bit. Returns 32 if the provided number is zero.


**Parameters**

- n (`number`): The number to count trailing zeros in.


**Returns**

- result (`number`): The count of consecutive zero bits from the least significant bit, or
32 if `n` is zero.


### bit32.extract

Extract a range of bits from a number and return them as an unsigned
number.


Returns the unsigned number formed by the bits `field` to
`field + width - 1` from `n`. Bits are numbered from 0 (least significant)
to 31 (most significant). All accessed bits must be in the range [0, 31].
The default for `width` is 1.


**Parameters**

- n (`number`): The number to extract bits from.


- field (`number`): The zero-based position of the least significant bit to extract.


- width (`number`): The number of bits to extract.


**Returns**

- result (`number`): The unsigned number formed by the extracted bit range.


### bit32.replace

Return a copy of a number with a range of bits replaced by a given value.


Returns a copy of `n` with the bits `field` to `field + width - 1`
replaced by the value `v`. See [bit32.extract()](bit32.md) for details about
`field` and `width`.


**Parameters**

- n (`number`): The number in which to replace bits.


- v (`number`): The replacement value to insert into the bit range.


- field (`number`): The zero-based position of the least significant bit to replace.


- width (`number`): The number of bits to replace.


**Returns**

- result (`number`): A copy of `n` with the specified bit range replaced by `v`.


### bit32.lrotate

Returns a number after its bits have been rotated to the left by a given
number of times.


Returns the number `x` rotated `disp` bits to the left. The number `disp`
may be any representable integer. For any valid displacement, the
following identity holds:

```lua
local x, disp = 0xF0, 35
assert(bit32.lrotate(x, disp) == bit32.lrotate(x, disp % 32))
```

In particular, negative displacements rotate to the right.


**Parameters**

- x (`number`): The number whose bits to rotate.


- disp (`number`): The number of bit positions to rotate left.


**Returns**

- result (`number`): The result of rotating `x` left by `disp` bits.


### bit32.lshift

Returns a number whose bits have been logically shifted to the left by a
given displacement.


Returns the number `x` shifted `disp` bits to the left. The number `disp`
may be any representable integer. Negative displacements shift to the
right. In any direction, vacant bits are filled with zeros. In particular,
displacements with absolute values higher than 31 result in zero (all bits
are shifted out).

[Upstream media: Number shifted 3 to the left](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/libraries/bit32/LSHIFT.png)

For positive displacements, the following equality holds:

```lua
local b, disp = 0xF0, 3
assert(bit32.lshift(b, disp) == (b * 2^disp) % 2^32)
```


**Parameters**

- x (`number`): The number whose bits to shift.


- disp (`number`): The number of bit positions to shift left.


**Returns**

- result (`number`): The result of logically shifting `x` left by `disp` bits.


### bit32.rrotate

Returns a number after its bits have been rotated to the right by a given
number of times.


Returns the number `x` rotated `disp` bits to the right. The number `disp`
may be any representable integer.

For any valid displacement, the following identity holds:

```lua
local x, disp = 0xF0, 35
assert(bit32.rrotate(x, disp) == bit32.rrotate(x , disp % 32))
```

In particular, negative displacements rotate to the left.


**Parameters**

- x (`number`): The number whose bits to rotate.


- disp (`number`): The number of bit positions to rotate right.


**Returns**

- result (`number`): The result of rotating `x` right by `disp` bits.


### bit32.rshift

Returns a number whose bits have been logically shifted to the right by a
given displacement.


Returns the number `x` shifted `disp` bits to the right. The number `disp`
may be any representable integer. Negative displacements shift to the
left. In any direction, vacant bits are filled with zeros. In particular,
displacements with absolute values higher than 31 result in zero (all bits
are shifted out).

[Upstream media: Number shifted 3 to the right](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/libraries/bit32/RSHIFT.png)

For positive displacements, the following equality holds:

```lua
local b, disp = 0xF00, 3
assert(bit32.rshift(b, disp) == (b % 2^32 / 2^disp) // 1)
```

This shift operation is what is called logical shift.


**Parameters**

- x (`number`): The number whose bits to shift.


- disp (`number`): The number of bit positions to shift right.


**Returns**

- result (`number`): The result of logically shifting `x` right by `disp` bits.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20libraries.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Libraries.md#bit32) — 15 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
