---
title: Content.fromObject — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Content/constructors/Content.fromObject
owner: Content
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Content.yaml
source_sha256: 86733eda32cdaf13c2ee3970738744e75dc2f4d47e075b07a9b3d0ddd3699929
member_sha256: c3eae4a1abeb406be991d563e1cfc24f3269a20c0a81eec7c7b786ee8cc907dc
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Content.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Content.fromObject — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) · [Owner symbol route](../../../Routes/Datatypes.md#content) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Content.fromObject(object: Object)
```

Returns a new `Content` with a strong reference to an [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

Returns a new `Content` with a strong reference to an [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

[Content.SourceType](SourceType%20-%20property.md) will be [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContentSourceType.md), and
[Content.Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) will contain a non‑`nil` [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md)
reference.

[Content.Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) references are **strong** references that hold
**shared ownership** of the [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md). Any [Content.Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)
reference will extend the lifetime of that [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md) and prevent it
from being garbage collected.

Throws if `object` is `nil`.

### Parameters

**object** — `Object` — [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md) to reference.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Content.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Content#fromObject) · [Exact member record](../../../Records/Members/2e42a9aec446a8b6dbcd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
