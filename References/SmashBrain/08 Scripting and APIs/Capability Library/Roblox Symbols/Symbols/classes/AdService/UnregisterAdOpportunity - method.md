---
title: AdService:UnregisterAdOpportunity — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AdService/methods/AdService:UnregisterAdOpportunity
owner: AdService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AdService.yaml
source_sha256: eebcb9e2bbd330e58daadfe5e8288cec40b73d8c0520272541c9e740be44da81
member_sha256: 7694609bc1270f9f702c1a88bee5ddacde62a775c6246b7a1fa8c888b2a3e439
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AdService:UnregisterAdOpportunity — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#adservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AdService:UnregisterAdOpportunity(instance: Instance) -> ()
```

Stops tracking an instance that was previously registered with
[RegisterAdOpportunityAsync](RegisterAdOpportunityAsync%20-%20method.md).

Removes `instance` from the ad opportunity tracker so that it no longer
counts toward the rewarded video ad opportunity reporting started by
[RegisterAdOpportunityAsync()](RegisterAdOpportunityAsync%20-%20method.md).
Call it once an instance should no longer be treated as an ad opportunity,
such as when its associated UI is closed or removed.

If the supplied `instance` is not currently being tracked, this method has
no effect.

### Parameters

**instance** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The instance to stop tracking. This should be an instance that you
previously passed to
[RegisterAdOpportunityAsync()](RegisterAdOpportunityAsync%20-%20method.md).

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Monetization"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AdService#UnregisterAdOpportunity) · [Exact member record](../../../Records/Members/249cb9baa07a876de6d4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
