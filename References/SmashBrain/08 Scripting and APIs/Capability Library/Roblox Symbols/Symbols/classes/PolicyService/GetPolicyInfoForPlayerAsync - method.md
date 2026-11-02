---
title: PolicyService:GetPolicyInfoForPlayerAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PolicyService/methods/PolicyService:GetPolicyInfoForPlayerAsync
owner: PolicyService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PolicyService.yaml
source_sha256: cf00a64b120e7ee6dc4de4caf1bfce75e696986c52cd3b4e74c5e63057f8e870
member_sha256: d982e441671b1de1797f2a63143bd29156dd383414ab81c5450a37272fd9f586
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PolicyService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PolicyService:GetPolicyInfoForPlayerAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PolicyService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#policyservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PolicyService:GetPolicyInfoForPlayerAsync(player: Instance) -> Dictionary
```

Returns policy information about a player based on geolocation, age group,
and platform.

Returns policy information about a player based on geolocation, age group,
and platform. The structure of the returned dictionary is as follows:

<table>
<thead>
<tr>
<th>Name</th>
<th>Type</th>
<th>Required for</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>AreAdsAllowed</code></td>
<td>Boolean</td>
<td>Any experience that includes <a href="../../../production/monetization/immersive-ads.md">immersive ads</a>.</td>
<td>When <code>true</code>, the player might see immersive ads within an experience.</td>
</tr>
<tr>
<td><code>ArePaidRandomItemsRestricted</code></td>
<td>Boolean</td>
<td>Any experience that has paid random items.</td>
<td>When <code>true</code>, the player can <b>not</b> interact with paid random item generators, either via in‑experience currency bought with Robux or Robux directly.</td>
</tr>
<tr>
<td><code>IsContentSharingAllowed</code></td>
<td>Boolean</td>
<td>Any feature in the experience that enables users to create content (e.g. text, images, video, audio) that other users can see in the experience or allows user to share content within experiences.</td>
<td>When <code>true</code>, the player can use features related to sharing UGC within an experience, such as uploading a screen capture, sharing a video, or posting an image to a content feed that other users can see.</td>
</tr>
<tr>
<td><code>IsEligibleToPurchaseCommerceProduct</code></td>
<td>Boolean</td>
<td>Any experience that wants to sell <a href="../../../production/monetization/commerce-products.md">commerce products</a>.</td>
<td>When <code>true</code>, the player is eligible to purchase commerce products within an experience.</td>
</tr>
<tr>
<td><code>IsEligibleToPurchaseSubscription</code></td>
<td>Boolean</td>
<td>Any experience that wants to sell subscriptions.</td>
<td>When <code>true</code>, the player is eligible to purchase subscriptions within an experience.</td>
</tr>
<tr>
<td><code>IsPaidItemTradingAllowed</code></td>
<td>Boolean</td>
<td>Any experience that allows users to purchase virtual items that they can trade with other players.</td>
<td>When <code>true</code>, the player can trade virtual items that they purchased with in-experience currency or Robux.</td>
</tr>
<tr>
<td><code>IsPhotoToAvatarAllowed</code></td>
<td>Boolean</td>
<td>Any experience that uses the Photo-to-Avatar APIs.</td>
<td>When <code>true</code>, the player is permitted by policy to use the Photo-to-Avatar API [AvatarCreationService:PromptSelectAvatarGenerationImageAsync()](../AvatarCreationService/PromptSelectAvatarGenerationImageAsync%20-%20method.md). This flag reflects age (for example, users under 13) and regional restrictions, which are evaluated server-side. Check it before calling Photo-to-Avatar APIs to avoid policy-related errors. Note that a <code>true</code> value does not by itself guarantee the prompt will succeed: camera and photo-library availability is checked separately on the player's device, so calls can still fail on platforms where camera access is unavailable.</td>
</tr>
<tr>
<td><code>IsSubjectToChinaPolicies</code></td>
<td>Boolean</td>
<td>Any experience that is available in China.</td>
<td>When <code>true</code>, an experience should enforce compliance changes. See <a href="https://devforum.roblox.com/t/new-programs-available-roblox-china-licensed-to-operate/1023361">this forum post</a> for more information.</td>
</tr>
<tr>
<td><code>AllowedExternalLinkReferences</code></td>
<td>Array</td>
<td>Not required.</td>
<td>This is a legacy field. It always returns an empty array.</td>
</tr>
<tr>
<td><code>IsEndlessContentLoadAllowed</code></td>
<td>Boolean</td>
<td>Any experience that includes a feature where content loads automatically and endlessly as the user scrolls, such as a feed, providing an endless flow of media content without requiring the user to engage in any specific interaction such as manual "load more" actions or separate pagination.</td>
<td>When <code>true</code>, the player can use features with endless content loading within an experience.</td>
</tr>
<tr>
<td><code>IsEndlessContentAutoplayAllowed</code></td>
<td>Boolean</td>
<td>Any experience that contains media content (video or audio) that automatically and endlessly plays without requiring user interaction or initiation, for example clicking a play button.</td>
<td>When <code>true</code>, the player can use features within an experience that automatically and endlessly play media content.</td>
</tr>
</tbody>
</table>

##### Exceptions

Like any async call, this method needs to be wrapped in
[LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) and error-handled properly. A full list of
possible error messages and their reasons is:

<table>
<thead>
<tr>
<th>Message</th>
<th>Reason</th>
</tr>
</thead>
<tbody>
<tr>
<td>Instance was not a player</td>
<td>The <code>player</code> parameter is not a <code>Class.Player</code> instance.</td>
</tr>
<tr>
<td>Players not found</td>
<td>Internal error that the <code>Class.Players</code> object is missing.</td>
</tr>
 <tr>
<td>This method cannot be called on the client for a non-local player</td>
<td>This method cannot be called on the client for a non-local <code>Class.Player</code>.</td>
</tr>
<tr>
<td>GetPolicyInfoForPlayerAsync is called too many times</td>
<td>Internal error that <code>GetPolicyInfoForPlayerAsync()</code> is called more than 100 (current setting) times before an HTTP response comes back.</td>
</tr>
</tbody>
</table>

See also [LocalizationService:GetCountryRegionForPlayerAsync()](../LocalizationService/GetCountryRegionForPlayerAsync%20-%20method.md)
which returns a country/region code string according to the player's
client IP geolocation.

### Parameters

**player** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to get policy information for.

### Returns

**Result 1** — `Dictionary`

A dictionary containing information about the policy information of
the requested player; see above for the dictionary structure.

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
  "getting-policy-information-for-a-player",
  "getting-policy-for-a-player-for-commerce-products"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PolicyService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PolicyService#GetPolicyInfoForPlayerAsync) · [Exact member record](../../../Records/Members/5582616f1b6bd27e146e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
