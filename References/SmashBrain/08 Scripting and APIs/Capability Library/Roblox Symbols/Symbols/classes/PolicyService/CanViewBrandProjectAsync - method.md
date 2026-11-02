---
title: PolicyService:CanViewBrandProjectAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PolicyService/methods/PolicyService:CanViewBrandProjectAsync
owner: PolicyService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PolicyService.yaml
source_sha256: cf00a64b120e7ee6dc4de4caf1bfce75e696986c52cd3b4e74c5e63057f8e870
member_sha256: 6025a9eaa2881d62f83790e8dcc8976aa3324484558944acd280f75453be8aed
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PolicyService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PolicyService:CanViewBrandProjectAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PolicyService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#policyservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PolicyService:CanViewBrandProjectAsync(player: Player, brandProjectId: string) -> boolean
```

Determines if a user can see brand project assets inside your experience.

Determines if a user can see brand project assets inside your experience.
This method lets you work with brands to only show commercial assets to
brand-compliant audiences.

To use `CanViewBrandProjectAsync`, you must use a brand project ID
provided by Roblox. To request a brand project ID,
<a href="https://docs.google.com/forms/d/e/1FAIpQLSfGTRQwATB2wUg0P4HUSTtyXrhptFahJifo1ew84SyqtfSBfg/viewform">contact
us</a>.

You must call this method on a server-side Script and wrap it in a
[LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md).

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The `Player` object you're trying to show the brand project to.

**brandProjectId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The brand project ID provided by Roblox. Represents all assets
associated with a brand project.

### Returns

**Result 1** — `boolean`

Whether or not the brand project can be shown to the specific user.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "PolicyService-BrandProjectIntegrationServer",
  "PolicyService-BrandProjectIntegrationClient"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PolicyService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PolicyService#CanViewBrandProjectAsync) · [Exact member record](../../../Records/Members/dc8bf9fc01c1a1a0cfc0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
