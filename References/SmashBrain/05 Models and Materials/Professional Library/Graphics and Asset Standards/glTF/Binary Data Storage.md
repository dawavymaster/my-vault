---
title: "Binary Data Storage"
tags: ["graphics-reference", "gltf", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc"
license: "CC-BY-4.0"
---

# Binary Data Storage

> **Applicability:** Asset-interchange reference; exporter/importer support must be verified in the current tools.

Source: [pinned upstream entry](https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc). Copyright 2013–2026 The Khronos Group Inc. and glTF contributors. Source-markup adaptation under CC-BY-4.0; not an official ratified publication.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

### Buffers

#### Overview

A _buffer_ is arbitrary data stored as a binary blob. Buffers **MAY** contain any combination of any data used by the glTF asset.

Binary blobs allow efficient creation of GPU buffers and textures since they require no additional parsing, except perhaps decompression.

A buffer is defined by the `byteLength` and `uri` properties that specify the byte size of the buffer and the URI to the buffer data, respectively. glTF assets **MAY** have any number of buffers. Buffers are defined in the asset's `buffers` array.

While there's no hard upper limit on a buffer's byte size, glTF assets **SHOULD NOT** use buffers bigger than 2^53^-1 bytes because some JSON parsers may be unable to parse the value of their `byteLength` property correctly. Buffers stored in a chunk of a GLBv2 file have an implicit size limit, since the entire file may be at most 2^32^-4 bytes.

**NOTE**
### Example
```json
{
   "buffers": [
       {
           "byteLength": 102040,
           "uri": "duck.bin"
       }
   ]
}
```

The byte length of the referenced resource **MUST** be greater than or equal to the buffer's `byteLength` property. Only the resource's byte range from zero (inclusive) to `byteLength` (exclusive) is considered referenced by the buffer object.

Buffer data **MAY** alternatively be embedded in the glTF file via `data:` URIs. When a `data:` URI is used for buffer storage, its `mediatype` field **MUST** be set to `application/gltf-buffer` or `application/octet-stream`.

If the `uri` property is undefined, the buffer's data is provided by other means, such as a GLBv2 chunk (see below) or additional extensions. In absence of data sources, the buffer's content is undefined and handling of such buffers is implementation-dependent.

#### GLB-stored Buffer

The glTF asset **MAY** use the GLBv2 file container format to pack glTF JSON and one glTF buffer into the same file. Data for that buffer is provided by the GLB-stored `BIN` chunk.

When the glTF asset is stored inside a GLBv2 file, a glTF buffer that has index zero, i.e., the first element of the `buffers` array, and has its `uri` property undefined represents the GLB-stored buffer. The GLB file **MUST** have a `BIN` chunk in this case.

**NOTE**
### Example
In the following snippet, the first buffer object refers to GLB-stored data, while the second buffer uses an external resource.

```json
{
    "buffers": [
        {
            "byteLength": 35884
        },
        {
            "byteLength": 504,
            "uri": "external.bin"
        }
    ]
}
```

Any glTF buffer with undefined `uri` property that is not the first element of the `buffers` array does not refer to the GLB-stored BIN chunk, and the behavior of such buffers is left undefined to accommodate future extensions and specification versions.

The byte length of the GLB's `BIN` chunk **MUST** be greater than or equal to the byte length of the corresponding glTF buffer.

**NOTE**
### Implementation Note
Not requiring strict equality of chunk's and buffer's lengths is consistent with how buffers use external resources and slightly simplifies glTF to GLBv2 conversion: buffer's `byteLength` does not need to be updated after applying GLBv2 padding.

See GLB File Format Specification for details on GLBv2 File Format.

### Buffer Views

#### Overview

A _buffer view_ represents a span of bytes defined by the `byteLength`, `buffer`, `byteOffset`, `byteStride`, and `target` properties. The `byteLength` property defines the buffer view's byte length, the `buffer` and `byteOffset` properties define the buffer to use as the data source and the byte offset within it, respectively, the `byteStride` property defines the stride when the buffer view is used for vertex attributes, and the optional `target` property hints at the buffer usage when transferring mesh data. Buffer views are defined in the asset's `bufferViews` array.

If the `byteOffset` property is not defined, it is assumed to be zero.

**NOTE**
### Example
The following snippet defines two buffer views: the first holds the vertex indices for an indexed mesh primitive, and the second holds the vertex data for a mesh primitive.

```json
{
    "bufferViews": [
        {
            "buffer": 0,
            "byteLength": 25272,
            "byteOffset": 0,
            "target": 34963
        },
        {
            "buffer": 0,
            "byteLength": 76768,
            "byteOffset": 25272,
            "byteStride": 32,
            "target": 34962
        }
    ]
}
```

The referenced buffer **MUST** have enough bytes for the buffer view, i.e., the buffer's byte length **MUST** be greater than or equal to the sum of the buffer view's `byteOffset` and `byteLength` property values.

Buffer views directly used by vertex indices accessors, vertex attribute accessors, or inverse bind matrices accessors **MUST NOT** contain more than one kind of data, e.g., if a buffer view is used by a vertex attribute accessor, that buffer view cannot be used by anything else except other vertex attribute accessors.

Buffer views used by images or any other objects introduced by extensions or future Specification versions that refer to a buffer view as a whole, i.e., without specifying byte offset and/or byte length, **MUST NOT** be used by any objects that can refer to buffer view regions, such as accessors.

When a buffer view is directly used by vertex indices accessors or vertex attribute accessors, it **MAY** define the `target` property with a value of _element array buffer_ or _array buffer_, respectively. The `target` value uses integer enums defined in the Properties Reference. Buffer views used for other kinds of data **MUST NOT** define the `target` property.

**NOTE**
### Implementation Note
This allows client implementations to early designate each buffer view to a proper processing step, e.g., data from buffer views with vertex indices and vertex attributes would be copied to the appropriate GPU buffers, while buffer views with image data would be passed to format-specific image decoders.

When a buffer view is used for vertex attribute data, it **MAY** define the `byteStride` property. This property specifies the stride in bytes between the first bytes of any two consecutive vertex attribute values. If two or more vertex attributes use the same buffer view, that buffer view **MUST** define its byte stride. Buffer views with other kinds of data **MUST NOT** define the byte stride.

If the `byteStride` property is defined, all of the following restrictions apply to it:

- its value **MUST** be a multiple of four;
- its value **MUST** be greater than or equal to 4 and less than or equal to 252;
- its value **MUST** be less than or equal to the value of the `byteLength` property.

### Accessors

#### Overview

Buffers and buffer views do not contain type information. They simply define the byte ranges for retrieval from the referenced resources. Structured binary data needed by objects within the glTF asset, such as meshes, skins, and animations, is accessed via _accessors_. Accessors are stored in the asset's `accessors` array.

An accessor provides a finite non-empty sequence of typed values. The number of elements provided by the accessor is defined by its `count` property.

The dimensionality of accessor elements is defined by the `type` property and the data type of those elements is defined by the `componentType` and `normalized` properties.

If the `bufferView` accessor property is defined, the accessor elements are sourced from the referenced buffer view and the `byteOffset` property defines the byte offset of the first accessed element within it. If the `byteOffset` property is not defined, it is assumed to be zero. If the buffer view's `byteStride` property is present, it defines the stride in bytes between the first bytes of consecutive accessor elements.

If the `bufferView` accessor property is not defined, the accessor elements are not sourced from a buffer view and the `byteOffset` property **MUST NOT** be defined.

An accessor element source **MAY** be defined by an extension. In absence of element sources, accessor elements are sourced from an infinite sequence of zero bytes.

If the `sparse` accessor property is defined, the accessor elements are selectively replaced based on the properties of the `sparse` object. Such replacements happen after resolving the element source.

Optional `min` and `max` properties provide minimum and maximum values that the accessor can provide, respectively.

**NOTE**
### Example
The following snippet shows two accessors, the first is a scalar 16-bit integer accessor, and the second is a floating-point three-component vector accessor.

```json
{
    "accessors": [
        {
            "bufferView": 0,
            "byteOffset": 0,
            "componentType": 5123,
            "count": 12636,
            "type": "SCALAR"
        },
        {
            "bufferView": 1,
            "byteOffset": 12,
            "componentType": 5126,
            "count": 2399,
            "max": [  0.9617, 1.6397,  0.5392 ],
            "min": [ -0.6929, 0.0992, -0.6132 ],
            "type": "VEC3"
        }
    ]
}
```

The following sections provide more details on each aspect of accessors.

#### Accessor Data Types

The effective component type of accessor elements is defined by the combination of the enumerated `componentType` and boolean `normalized` properties.

The following table lists effective component types with their corresponding accessor properties and short names used in the subsequent sections of the Specification.

```text
|   Short Name   | Description                               | Size in Bytes | `componentType` | `normalized`
|  _**sint8**_   | 8-bit signed integer                      | 1             | `5120`          | false
|  _**snorm8**_  | 8-bit signed normalized integer           | 1             | `5120`          | true
|  _**uint8**_   | 8-bit unsigned integer                    | 1             | `5121`          | false
|  _**unorm8**_  | 8-bit unsigned normalized integer         | 1             | `5121`          | true
|  _**sint16**_  | 16-bit signed integer                     | 2             | `5122`          | false
|  _**snorm16**_ | 16-bit signed normalized integer          | 2             | `5122`          | true
|  _**uint16**_  | 16-bit unsigned integer                   | 2             | `5123`          | false
|  _**unorm16**_ | 16-bit unsigned normalized integer        | 2             | `5123`          | true
|  _**uint32**_  | 32-bit unsigned integer                   | 4             | `5125`          | false
|  _**float32**_ | 32-bit signed IEEE-754 float | 4             | `5126`          | false
```

All multi-byte component types use little endian byte order.

Signed integers use two's complement representation.

The `normalized` property **MUST NOT** be true when the `componentType` is `5125` or `5126`.

Only the values of the `componentType` property present in the table above are in scope of this Specification; support for others **MAY** be added by extensions or future Specification versions.

Unsigned normalized integers represent floating-point numbers in the range $[0, 1]$. Signed normalized integers represent floating-point numbers in the range $[-1, +1]$. The conversions for the supported `componentType` property values are defined as follows, where $c$ is the accessed integer value and $f$ is the effective floating-point value. These conversions **SHOULD** use at least 32-bit floating-point precision.

```text
|  Short Name   | Conversion
| _**snorm8**_  | $f = \frac{\max(c, -127)}{127.0}$
| _**unorm8**_  | $f = \frac{c}{255.0}$
| _**snorm16**_ | $f = \frac{\max(c, -32767)}{32767.0}$
| _**unorm16**_ | $f = \frac{c}{65535.0}$
```

**NOTE**
### Implementation Note
Signed normalized representations have redundant encodings. Both `-127` and `-128` represent `-1.0` for _snorm8_; both `-32767` and `-32768` represent `-1.0` for _snorm16_.

**NOTE**
### Implementation Note
When accessor elements are used for vertex attributes, these normalization conversions are usually performed by GPU hardware.

#### Accessor Components

The number and semantics of components per a single accessor element are defined by the `type` property as follows.

```text
| `type`    | Description            | Number of components
| `"SCALAR"`| Scalar value           | 1
| `"VEC2"`  | Two-component vector   | 2
| `"VEC3"`  | Three-component vector | 3
| `"VEC4"`  | Four-component vector  | 4
| `"MAT2"`  | 2x2 matrix             | 4
| `"MAT3"`  | 3x3 matrix             | 9
| `"MAT4"`  | 4x4 matrix             | 16
```

The vector components are stored in `(x, y, z, w)` order. The matrix elements are stored in the column-major order.

#### Accessor Element Size

The byte size of one non-matrix accessor element is a product of its component type byte size and the number of components as defined above.

The following table provides element byte sizes for all supported combinations of non-matrix accessor types and component byte sizes.

```text
| `type`     | Component size in bytes | Element size in bytes
| `"SCALAR"` | 1                       | 1
| `"SCALAR"` | 2                       | 2
| `"SCALAR"` | 4                       | 4
| `"VEC2"`   | 1                       | 2
| `"VEC2"`   | 2                       | 4
| `"VEC2"`   | 4                       | 8
| `"VEC3"`   | 1                       | 3
| `"VEC3"`   | 2                       | 6
| `"VEC3"`   | 4                       | 12
| `"VEC4"`   | 1                       | 4
| `"VEC4"`   | 2                       | 8
| `"VEC4"`   | 4                       | 16
```

The byte size of one matrix accessor element is a product of the number of matrix columns and the byte size of one matrix column. The byte size of one matrix column is the accessor component type byte size multiplied by the number of matrix rows and rounded up to the nearest multiple of four.

The following table provides element byte sizes for all supported combinations of matrix accessor types and component byte sizes.

```text
| `type`     | Component size in bytes | Element size in bytes
| `"MAT2"`   | 1                       | 8
| `"MAT2"`   | 2                       | 8
| `"MAT2"`   | 4                       | 16
| `"MAT3"`   | 1                       | 12
| `"MAT3"`   | 2                       | 24
| `"MAT3"`   | 4                       | 36
| `"MAT4"`   | 1                       | 16
| `"MAT4"`   | 2                       | 32
| `"MAT4"`   | 4                       | 64
```

Data layouts for accessors of `"MAT2"` type and any one-byte component type as well as accessors of `"MAT3"` type and any one- or two-byte component types include extra padding bytes (marked as `X`) as follows.

### Matrix 2x2, 1-byte components
[Source figure: pdfwidth=2in,align=left] — see the pinned upstream document.

### Matrix 3x3, 1-byte components
[Source figure: pdfwidth=2in,align=left] — see the pinned upstream document.

### Matrix 3x3, 2-byte components
[Source figure: pdfwidth=4in,align=left] — see the pinned upstream document.

#### Accessing Data from Buffer Views

When the accessor's `bufferView` property is defined, the referenced buffer view is the source of accessor elements.

Let:

- _offset_ be the value of the accessor's `byteOffset` property;
- _size_ be the accessor's element size in bytes as defined above;
- _stride_ be the value of the buffer view's `byteStride` property if it is defined or _size_ otherwise;
- _count_ be the value of the accessor's `count` property.

Then the byte offset of the _i_-th accessor element within the buffer view is defined by the following expression where _i_ is the accessor element index from zero (inclusive) to _count_ (exclusive).

\mathit{offset} + i \times \mathit{stride}

**NOTE**
### Implementation Note
When _stride_ is greater than _size_, accessor elements are not tightly-packed and thus interleaved bytes would need to be skipped during iteration over accessor elements. Graphics APIs usually support that directly by accepting byte stride values associated with vertex attributes.

The referenced buffer view **MUST** be large enough to fit all accessed elements, i.e., the buffer view's byte length **MUST** be greater than or equal to the value of the following expression.

\mathit{offset} + (\mathit{count} - 1) \times \mathit{stride} + \mathit{size}

The accessor's byte offset into the buffer view and the buffer view's byte offset into the buffer **MUST** be multiples of the accessor's component type byte size.

**NOTE**
### Implementation Note
These alignment requirements allow client implementations to more efficiently process binary buffers because creating aligned data views usually does not require extra copying.

Accessors used for vertex attributes **MAY** reference buffer views with a defined `byteStride` property; accessors that are not used for vertex attributes **MUST NOT** reference buffer views that define byte stride. If two or more vertex attribute accessors use the same buffer view, that buffer view **MUST** define its byte stride.

If the referenced buffer view defines its byte stride, the following restrictions apply in addition to those mentioned in the section about buffer views:

- The byte stride of the referenced buffer view **MUST** be greater than or equal to the accessor's element byte size.
**NOTE**
### Rationale
This restriction ensures that adjacent accessor elements do not overlap.

- The byte stride of the referenced buffer view **MUST** be a multiple of the accessor's component type byte size.
**NOTE**
### Rationale
This restriction is currently redundant because the byte stride value has to be a multiple of four anyway and that implicitly covers all component type byte sizes defined in this Specification. However, if an extension or a future Specification version add support for accessors with another component type byte size, e.g., greater than four, the byte stride of buffer views used with such accessors would have to be a multiple of that size.

If the accessor is used for vertex attributes, its elements **MUST** be aligned to 4-byte boundaries inside the buffer view, i.e., the accessor's byte offset **MUST** be a multiple of four and either the component type byte size **MUST** be a multiple of four or the buffer view's byte stride **MUST** be defined.

**NOTE**
### Implementation Note
Multiple GPU platforms require vertex data alignment for performance and/or compatibility reasons.

**NOTE**
### Example
The following snippet defines two accessors that refer to a buffer view with a byte stride greater than the byte size of the accessor elements. The first accessor provides 3 two-component vectors of the _unorm16_ component type and the second accessor provides 3 three-component vectors of the _unorm8_ type. The first accessor retrieves data from the `[0, 3]`, `[8, 11]`, and `[16, 19]` inclusive byte ranges of the buffer view, and the second accessor retrieves data from the `[4, 6]`, `[12, 14]`, and `[20, 22]` inclusive byte ranges of the buffer view. Note that bytes `7` and `15` are not accessed, and the byte `23` does not even have to be included in the buffer view (as per the rules of this section).

```json
{
    "bufferViews": [
        {
            "buffer": 0,
            "byteLength": 23,
            "byteStride": 8
        }
    ],
    "accessors": [
        {
            "bufferView": 0,
            "componentType": 5123,
            "count": 3,
            "normalized": true,
            "type": "VEC2"
        },
        {
            "bufferView": 0,
            "byteOffset": 4,
            "componentType": 5121,
            "count": 3,
            "normalized": true,
            "type": "VEC3"
        }
    ]
}
```

#### Sparse Accessors

##### Overview

Sparse data encoding is usually more memory-efficient than dense encoding when describing incremental changes with respect to reference values. This is often the case when encoding morph targets; it is, in general, more efficient to describe a few displaced vertices in a morph target than transmitting all morph target vertices.

The `sparse` property of the accessor object defines which accessor elements are replaced. The `sparse` property value is a JSON object that contains the following **REQUIRED** properties:

- `count`: the number of replaced elements, it **MUST** be greater than zero and less than or equal to the value of the accessor's `count` property;
- `indices`: the object describing the location and the component type of indices of accessor elements to be replaced;
- `values`: the object describing the location of the replacement elements corresponding to the indices.

**NOTE**
### Example
The following snippet shows a sparse accessor with ten replaced elements.

```json
{
    "accessors": [
        {
            "bufferView": 0,
            "byteOffset": 0,
            "componentType": 5126,
            "count": 12636,
            "type": "VEC3",
            "sparse": {
                "count": 10,
                "indices": {
                    "bufferView": 1,
                    "byteOffset": 0,
                    "componentType": 5123
                },
                "values": {
                    "bufferView": 2,
                    "byteOffset": 0
                }
            }
        }
    ]
}
```

##### Sparse Accessor Indices

The `indices` object contains three properties: `componentType`, `bufferView`, and `byteOffset`.

The `componentType` property defines the component type of the sparse index values and it **MUST** correspond to any of the unsigned integer data types defined above.

The `bufferView` and `byteOffset` properties define the buffer view containing the indices of the replaced elements and the byte offset of the first index value within the buffer view, respectively. If the `byteOffset` property is not defined, it is assumed to be zero. The referenced buffer view **MUST NOT** have its `byteStride` or `target` properties defined.

The index values are tightly packed, i.e., the distance between the first bytes of adjacent index values is equal to the byte size of the index component type.

Let:

- _sparseCount_ be the number of replaced elements;
- _sparseIndexSize_ be the byte size of the sparse index component type;
- _sparseIndicesOffset_ be the value of the `byteOffset` property of the `indices` object.

The _sparseIndicesOffset_ and the buffer view's byte offset into the buffer **MUST** be multiples of the _sparseIndexSize_.

Then the byte offset of the _j_-th sparse index within the sparse indices buffer view is defined by the following expression where _j_ is the sparse index from zero (inclusive) to _sparseCount_ (exclusive).

\mathit{sparseIndicesOffset} + j \times \mathit{sparseIndexSize}

The referenced buffer view **MUST** be large enough to fit all indices, i.e., the byte length of the referenced buffer view **MUST** be greater than or equal to the value of the following expression.

\mathit{sparseIndicesOffset} + \mathit{sparseCount} \times \mathit{sparseIndexSize}

The sequence of stored indices **MUST** be strictly increasing and all index values **MUST** be less than the value of the accessor's `count` property.

##### Sparse Accessor Values

The `values` object contains `bufferView` and `byteOffset` properties. They define the buffer view containing the replacement accessor elements and the byte offset of the first replacement element within the buffer view, respectively. If the `byteOffset` property is not defined, it is assumed to be zero. The referenced buffer view **MUST NOT** have its `byteStride` or `target` properties defined.

The replacement elements have the same dimensionality and component type as the original accessor elements. The replacement elements are always tightly packed, i.e., the distance between the first bytes of adjacent replacement elements is equal to the accessor element byte size.

Let:

- _sparseCount_ be the number of replaced elements;
- _size_ be the accessor's element size in bytes;
- _sparseValuesOffset_ be the value of the `byteOffset` property of the `values` object.

The _sparseValuesOffset_ and the buffer view's byte offset into the buffer **MUST** be multiples of the accessor's component byte size.

Then the byte offset of the _j_-th replacement element within the sparse values buffer view is defined by the following expression where _j_ is the replacement element index from zero (inclusive) to _sparseCount_ (exclusive).

\mathit{sparseValuesOffset} + j \times \mathit{size}

The referenced buffer view **MUST** be large enough to fit all replacement elements, i.e., the byte length of the referenced buffer view **MUST** be greater than or equal to the value of the following expression.

\mathit{sparseValuesOffset} + \mathit{sparseCount} \times \mathit{size}

##### Sparse Accessor Usage

When the accessor has sparse data, retrieving the _i_-th accessor element is done by performing the following steps, where _i_ is the accessor element index from zero (inclusive) to _count_ (exclusive):

1. Let _sparseCount_ be the number of replaced elements as defined by the `count` property of the `sparse` object.
2. Let _sparseIndices_ be the array of sparse indices and _sparseValues_ be the array of replacement elements as defined above; both arrays have _sparseCount_ elements.
3. If the _sparseIndices_ array contains the value of _i_, the value of the _i_-th accessor element is the _j_-th value of the _sparseValues_ array where _j_ is the index of the value of _i_ in the _sparseIndices_ array.
**NOTE**
### Implementation Note
Binary search can be used for finding _i_ in the _sparseIndices_ array because the array is pre-sorted and does not contain duplicates. For the same reasons, the search can be avoided entirely if iterating over all accessor elements.
4. Else if the _sparseIndices_ array does not contain the value of _i_, the value of the _i_-th accessor element is as if the `sparse` property is not defined.

#### Accessor Bounds

The `min` and `max` properties of the accessor are arrays that contain per-component minimum and maximum values, respectively. The length of these arrays **MUST** be equal to the number of accessor's components.

If the accessor's component type is a non-normalized integer type, the minimum and maximum values stored as JSON decimal numbers **MUST** exactly match minimum and maximum values that would be accessed.

If the accessor's component type is a normalized integer type, the minimum and maximum values stored as JSON decimal numbers **MUST** exactly match integer minimum and maximum values that would be accessed before they are converted to normalized floats. In other words, even if the accessor's `normalized` property is true, the bounds are stored as if it is false.

If the accessor's component type is a floating-point type, the minimum and maximum values stored as JSON decimal numbers **SHOULD** exactly match minimum and maximum values that would be accessed. If they do not match exactly as-is, they **MUST** match exactly after being rounded to the accessor's specific floating-point component type.

**NOTE**
### Implementation Note
JSON usually implies double precision and some tools output JSON numbers that are not representable with single-precision floats but are close enough to match the accessed values after being rounded to the accessor's component type.

Let's say the accessor's component type is _float32_ and the exact minimum value accessed with it is `1.2000000476837158203125`. The accessor's `min` property can be `1.2` in this case because rounding `1.2` to a single-precision float would produce the accessed value.

It is therefore recommended to apply rounding to the `min` and `max` property values of floating-point accessors when loading glTF assets to avoid any potential runtime mismatches. If using ECMAScript, the `Math.fround` function could be used to round a JSON number to the nearest single-precision float.

**NOTE**
### Implementation Note
The rules above imply that values of the `min` and `max` properties are always in the range of the accessor's component type and therefore implementations can internally use the same data type for the bounds as for the accessor elements.

If the accessor is sparse, its `min` and `max` properties correspond to the minimum and maximum component values after applying the sparse replacements.

When neither `sparse` nor `bufferView` properties are defined, i.e., if all accessed elements are implicit zeros, the `min` and `max` properties **MAY** have any values representable with the accessor's component type. This is intended for use cases when data is supplied by external means (e.g., via extensions) and accessors are only used as format descriptors.

Although the `min` and `max` properties are optional in general, accessors used for vertex positions or animation sampler inputs **MUST** define these properties.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
