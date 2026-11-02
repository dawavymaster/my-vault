---
title: AdService:RegisterDisclosureButton — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AdService/methods/AdService:RegisterDisclosureButton
owner: AdService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AdService.yaml
source_sha256: eebcb9e2bbd330e58daadfe5e8288cec40b73d8c0520272541c9e740be44da81
member_sha256: 4d0a38840441d58bfe1727c81cf6f0a31914f61e8f865afa145ed537a9fc9109
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AdService:RegisterDisclosureButton — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#adservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AdService:RegisterDisclosureButton(disclosureButton: GuiButton, adIntegrationPlacementId: string) -> ()
```

Registers an ad disclosure button for an
[ad integration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/promotion/ad-integrations.md).

This method may only be called from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with
[RunContext.Client](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md).

[RegisterDisclosureButton](RegisterDisclosureButton%20-%20method.md)
marks a button in your experience as an ad disclosure for an ad
integration. When a user clicks it, they can see who is paying for the ad.
See
[ad integrations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/promotion/ad-integrations.md)
for guidance on what the disclosures should look like and when they should
be visible.

Note: you must verify that the [LocalPlayer](../Players/LocalPlayer%20-%20property.md) is
eligible to see the associated ad integration campaign by calling
[GetCampaignEligibilityAsync](GetCampaignEligibilityAsync%20-%20method.md)
and verifying that `result.IsEligible` is `true` before attempting to
register a disclosure button for it. If you do not wait, or the
[LocalPlayer](../Players/LocalPlayer%20-%20property.md) is not eligible to see the
associated campaign, then
[RegisterDisclosureButton](RegisterDisclosureButton%20-%20method.md) will
raise an error.

### Parameters

**disclosureButton** — `GuiButton` — [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md) you want to mark as an ad integration
disclosure. The [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md) must follow labeling guidelines
outlined
[here](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/promotion/ad-integrations.md).

**adIntegrationPlacementId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the placement that this disclosure is attached to.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AdService#RegisterDisclosureButton) · [Exact member record](../../../Records/Members/cd19c3c216804ad5a8f7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
