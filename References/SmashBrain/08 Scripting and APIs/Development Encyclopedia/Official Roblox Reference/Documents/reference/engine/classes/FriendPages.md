---
title: FriendPages — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/FriendPages.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FriendPages.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FriendPages

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FriendPages.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A special version of [Pages](Pages.md) that contains information about a player's
friends.


FriendPages is a special version of [Pages](Pages.md) returned by
[Players:GetFriendsAsync()](Players.md). The items contained within include
information about a player's friends and have the following structure:

<table>
<tr>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
<tr>
<td><code>DisplayName</code></td>
<td>string</td>
<td>The current display name of the friend.</td>
</tr>
<tr>
<td><code>Id</code></td>
<td>int64</td>
<td>The user ID of the friend.</td>
</tr>
<tr>
<td><code>Username</code></td>
<td>string</td>
<td>The username of the friend.</td>
</tr>
</table>

See the code samples for how to iterate over a player's friends.


**Inherits:** [Pages](Pages.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["print-roblox-friends"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
