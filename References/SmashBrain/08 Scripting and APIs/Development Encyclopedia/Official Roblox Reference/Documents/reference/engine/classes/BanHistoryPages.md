---
title: BanHistoryPages — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BanHistoryPages.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BanHistoryPages.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BanHistoryPages

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BanHistoryPages.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Returned by [Players:GetBanHistoryAsync](Players.md) to view the entire ban and
unban history of any UserId.


[BanHistoryPages](BanHistoryPages.md) is returned by [Players:GetBanHistoryAsync()](Players.md).
This instance allows an experience to view the entire ban and unban history of
any player within the experience's universe.

The items within [BanHistoryPages](BanHistoryPages.md) are tables with the following fields:

<table><thead>
<tr>
  <th>Name</th>
  <th>Type</th>
  <th>Description</th>
</tr></thead>
<tbody>
  <tr>
    <td><code>DisplayReason</code></td>
    <td>string</td>
    <td>The <code>DisplayReason</code> that was shown to the user</td>
  </tr>
  <tr>
    <td><code>PrivateReason</code></td>
    <td>string</td>
    <td>The <code>PrivateReason</code> that was sent with this ban.</td>
  </tr>
  <tr>
    <td><code>StartTime</code></td>
    <td>string</td>
    <td>The time that this ban was applied in ISO 8601 format.</td>
  </tr>
  <tr>
    <td><code>Duration</code></td>
    <td>number</td>
    <td>The length of the ban in seconds. If it is a permanent ban, it will be <code>-1</code>.</td>
  </tr>
  <tr>
    <td><code>Ban</code></td>
    <td>boolean</td>
    <td>If the action was a ban, it will be <code>true</code>. If the action was an unban, it will be <code>false</code>.</td>
  </tr>
  <tr>
    <td><code>PlaceId</code></td>
    <td>number</td>
    <td>The place in which a ban or unban was explicitly updated. This field is <code>-1</code> if the action was applied on the universe level.</td>
  </tr>
</tbody>
</table>


**Inherits:** [Pages](Pages.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
