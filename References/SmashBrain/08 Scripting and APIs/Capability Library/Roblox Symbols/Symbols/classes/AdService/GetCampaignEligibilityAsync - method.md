---
title: AdService:GetCampaignEligibilityAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AdService/methods/AdService:GetCampaignEligibilityAsync
owner: AdService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AdService.yaml
source_sha256: eebcb9e2bbd330e58daadfe5e8288cec40b73d8c0520272541c9e740be44da81
member_sha256: 9c56409835288ec8a79b8f238f53ebf8b3fbdf1b90f5712be36451c0260076c2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AdService:GetCampaignEligibilityAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#adservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AdService:GetCampaignEligibilityAsync(campaignId: string, player: Player? = nil) -> GetCampaignEligibilityResult
```

Checks a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)'s eligibility to be shown an
[ad integration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/promotion/ad-integrations.md)
campaign.

[GetCampaignEligibilityAsync](GetCampaignEligibilityAsync%20-%20method.md)
checks whether a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) is eligible to be shown a specific
[ad integration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/promotion/ad-integrations.md)
campaign, returning a dictionary that looks like
`{ IsEligible: boolean }`.

Call this method and confirm that `result.IsEligible` is `true` before you
display any of the campaign's ad integration assets or register their
disclosure buttons with
[RegisterDisclosureButton](RegisterDisclosureButton%20-%20method.md). All
ad integration assets should remain hidden until the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) is
confirmed eligible.

When called from the client, the `player` argument defaults to the
[LocalPlayer](../Players/LocalPlayer%20-%20property.md). When called from the server,
`player` is required. The call raises an error if the supplied
`campaignId` exceeds the maximum allowed length.

### Parameters

**campaignId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the campaign that you want to check a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)'s
eligibility for.

**player** — `Player?` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `"nil"`.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) you want to check eligibility for. If omitted, it
will default to the [LocalPlayer](../Players/LocalPlayer%20-%20property.md). On the
server, `player` argument is required.

### Returns

**Result 1** — `GetCampaignEligibilityResult`

A dictionary that looks like `{ IsEligible: boolean }`.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "AdService-AdIntegrations"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AdService#GetCampaignEligibilityAsync) · [Exact member record](../../../Records/Members/79192a3d7f7264ac6e9a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
