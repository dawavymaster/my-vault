---
title: "Asset"
tags: ["graphics-reference", "gltf", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc"
license: "CC-BY-4.0"
---

# Asset

> **Applicability:** Asset-interchange reference; exporter/importer support must be verified in the current tools.

Source: [pinned upstream entry](https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc). Copyright 2013–2026 The Khronos Group Inc. and glTF contributors. Source-markup adaptation under CC-BY-4.0; not an official ratified publication.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

Each glTF asset **MUST** have an `asset` property.

The `asset` object **MUST** contain a `version` property that specifies the target glTF version of the asset. Additionally, an optional `minVersion` property **MAY** be used to specify the minimum glTF version support required to load the asset.

Both `version` and `minVersion` properties **MUST** conform to the asset version string syntax defined as follows.

The version string is a concatenation of a major version component, a single "`dot`" character (`0x2E`), and a minor version component. Each version component is either a string consisting of a single decimal "`zero`" character (`0x30`), or a single non-zero decimal character (with codes from `0x31` to `0x39`) optionally followed by up to eight any decimal characters (with codes from `0x30` to `0x39`).

**NOTE**
In other words, a version string is two decimal numbers from 0 to 999999999 without leading zeros joined with a single dot.

**NOTE**
### Example valid version strings
`````
"0.0", "0.12", "2.0", "12.34", "999999999.999999999"
`````

**NOTE**
### Example invalid version strings
`````
"+1.0", "2.0.1", "2.00", "01.1"
`````

A version `"A.B"` is less than a version `"C.D"`, if and only if `A` is less than `C`, or if `A` is equal to `C` and `B` is less than `D`, where `A`, `B`, `C`, and `D` are version components of the version strings as described above.

**NOTE**
### Version string comparison examples
- `"2.0"` is less than `"3.0"`
- `"2.0"` is less than `"2.1"`
- `"2.1"` is less than `"2.10"`
- `"2.10"` is less than `"3.0"`

The `minVersion` property allows asset creators to specify a minimum version that a client implementation **MUST** support in order to load the asset. If present, the minimum version specified by the `minVersion` property **MUST** be less than or equal to the version specified by the `version` property.

**NOTE**
### Implementation Note
Client implementations should first check whether a `minVersion` property is specified and ensure both its major and minor versions can be supported. If no `minVersion` is specified, then clients should check the `version` property and ensure its major version is supported.

**CAUTION**
### Implementation Note
The version specified in the GLB format header refers only to the GLB container version and is not related to the version of glTF JSON.

Additional metadata **MAY** be stored in optional properties such as `generator` or `copyright`.  For example,

```json
{
    "asset": {
        "version": "2.0",
        "generator": "collada2gltf@f356b99aef8868f74877c7ca545f2cd206b9d3b7",
        "copyright": "2017 (c) Khronos Group"
    }
}
```

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
