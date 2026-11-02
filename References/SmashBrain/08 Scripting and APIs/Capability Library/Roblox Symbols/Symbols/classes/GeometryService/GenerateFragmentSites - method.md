---
title: GeometryService:GenerateFragmentSites — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GeometryService/methods/GeometryService:GenerateFragmentSites
owner: GeometryService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GeometryService.yaml
source_sha256: 716defe01b4825672cb75a0c0726184292832abee706f3ced39ccd342dcc96d6
member_sha256: d4849c2091a09c390df4bb8aee9a60e32bdacf60e3a856e119a0471a2baf4c81
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GeometryService:GenerateFragmentSites — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GeometryService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#geometryservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GeometryService:GenerateFragmentSites(part: BasePart, options: Dictionary = nil) -> Array
```

Provides an array of positions which can easily be passed into
`FragmentAsync` to perform simple types of destruction.

Provides an array of positions which can easily be passed into
[FragmentAsync()](FragmentAsync%20-%20method.md) to perform common
types of destruction: Fragmenting an entire [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) into pieces,
or a localized area of a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) into pieces.

The positions outputted are partially random, so the output should not be
relied on to look exactly the same as the first time it is run with the
same parameters.

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.
Luau code to mimic this API has also been provided on that page, which can
be freely modified if a slightly different effect is desired.

### Parameters

**part** — `BasePart` — [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md), [PartOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md), or [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) which you
are planning to pass into
[FragmentAsync()](FragmentAsync%20-%20method.md). This is
necessary to make the fragment site generation and the subsequent
[FragmentAsync()](FragmentAsync%20-%20method.md) call
efficient.

**options** — `Dictionary`

Default field: `"nil"`.

Options table containing all the controls for the method:

- `SiteSpacing` — The approximate distance between sites, which
  directly corresponds to the diameter of the resulting fragments. If
  not specified, a reasonable value will be chosen.
- `Origin` — If provided, this will be the center of the area to be
  fragmented. If not provided, the entire object will be fragmented.
- `Radius` — If provided, this will be the center of the area to be
  fragmented. Either `Origin` and `Radius` should both be provided, or
  neither.

### Returns

**Result 1** — `Array`

An array of `Vector3` which is typically passed into
[FragmentAsync()](FragmentAsync%20-%20method.md). The output
depends on the options provided. If `Origin` and `Radius` are
provided, then the output array will contain several `Vector3`
elements which will all be located within the radius, but the first
element of the array will be an inner array containing many `Vector3`
sites which are outside the radius. If `Origin` and `Radius` are not
provided, the output will simply be an array of `Vector3` positions
within the extents of the input `part`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "CSG"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GeometryService-GenerateFragmentSites"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GeometryService#GenerateFragmentSites) · [Exact member record](../../../Records/Members/ea2bc296ef8e64eecd7b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
