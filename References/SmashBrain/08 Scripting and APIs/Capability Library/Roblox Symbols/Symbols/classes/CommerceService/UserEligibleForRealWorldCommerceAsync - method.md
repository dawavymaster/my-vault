---
title: CommerceService:UserEligibleForRealWorldCommerceAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CommerceService/methods/CommerceService:UserEligibleForRealWorldCommerceAsync
owner: CommerceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CommerceService.yaml
source_sha256: fb8a4b8ef0ba6be17a21876bd6a88fbd2b4d0aa4f6869a44e5e7232d474956a3
member_sha256: ba98c3c02e03eee4037544df0277379f1c8932679362685b9f5beb1f8fca7038
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CommerceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CommerceService:UserEligibleForRealWorldCommerceAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CommerceService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#commerceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CommerceService:UserEligibleForRealWorldCommerceAsync() -> boolean
```

Legacy endpoint that returns whether the current user is eligible for
real-world commerce; superseded by [PolicyService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PolicyService.md).

This is a legacy endpoint that is not meant for use. To check if a user is
eligible for real world commerce, see
[PolicyService.IsEligibleToPurchaseCommerceProduct](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PolicyService.md). For more
information, see
[Commerce products](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/commerce-products.md)

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `boolean`

`true` if the current user is eligible for real-world commerce.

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
    "Monetization"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CommerceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CommerceService#UserEligibleForRealWorldCommerceAsync) · [Exact member record](../../../Records/Members/c77c309a274d9d996180.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
