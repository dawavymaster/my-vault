---
title: Network ownership — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/network-ownership.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/network-ownership.md
license: CC-BY-4.0 prose; MIT code samples
---

# Network ownership

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/network-ownership.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

In order to support complex physical mechanisms while also aiming for a smooth and responsive experience for players, the Roblox [physics](index.md) engine utilizes a **distributed physics** system in which computations are distributed between the server and all connected clients. Within this system, the engine assigns **network ownership** of physically simulated [BaseParts](../reference/engine/classes/BasePart.md) to either a client or server to divide the work of calculating physics.

Clients experience **more responsive** physics interactions with parts that they own, since there's no latency from communication with the server. Network ownership also improves server performance because physics computations can be split up among individual clients, allowing the server to prioritize other tasks.

## BasePart ownership

By default, the server retains ownership of any [BasePart](../reference/engine/classes/BasePart.md). Additionally, the server **always** owns anchored [BaseParts](../reference/engine/classes/BasePart.md) and you cannot manually change their ownership.

Based on a client's hardware capacity and the player's [Player.Character](../reference/engine/classes/Player.md) proximity to an unanchored [BasePart](../reference/engine/classes/BasePart.md), the engine automatically assigns ownership of that part to the client. Thus, parts close to a player's character are more likely to become player-owned.

## Assembly ownership

If a physics-based mechanism has no anchored parts, [setting ownership](#setting-ownership) on an [assembly](assemblies.md) within that mechanism sets the same ownership for **every assembly** in the mechanism.

If you anchor a lone assembly that is **not** part of a broader mechanism, its ownership goes to the server, since the server always owns anchored [BaseParts](../reference/engine/classes/BasePart.md). Upon unanchoring the same assembly, its previous ownership state is lost and it reverts to automatic handling by the engine.

If you anchor one assembly within a broader mechanism of assemblies, its ownership goes to the server, but ownership of the other assemblies remains unchanged. Unanchoring the same assembly reverts its previously set ownership.

## Setting ownership

In games with complex physics interactions or in cases where you need to assign direct control, you can set ownership through a server-side call to [BasePart:SetNetworkOwner()](../reference/engine/classes/BasePart.md).



<p>While you can manually call [SetNetworkOwner(nil)](../reference/engine/classes/BasePart.md) for the server for gameplay-critical objects that the client should not be able to manipulate, you should do so conservatively since it may result in  jittery physics interactions for clients.</p>
Also note that the server **always** owns anchored [BaseParts](../reference/engine/classes/BasePart.md) and you cannot manually change their ownership.



Consider a vehicle that has a [VehicleSeat](../reference/engine/classes/VehicleSeat.md) object for the driver and a [Seat](../reference/engine/classes/Seat.md) object for a passenger, with both included in the vehicle assembly. With the default ownership rules, if a player character sits in the [Seat](../reference/engine/classes/Seat.md) (passenger) and then another player jumps into the [VehicleSeat](../reference/engine/classes/VehicleSeat.md) (driver), the **passenger** gains physical ownership of the entire vehicle because they entered first. The driver will have to wait several network cycles before their input is recognized and the vehicle will feel less responsive.

The following [Script](../reference/engine/classes/Script.md) fixes this by manually assigning network ownership to the driver. In it, the [VehicleSeat](../reference/engine/classes/VehicleSeat.md) sets its [Occupant](../reference/engine/classes/VehicleSeat.md) to the [Humanoid](../reference/engine/classes/Humanoid.md) sitting on it, so the script listens for the seat's [Changed](../reference/engine/classes/Instance.md) event to catch when a player sits in the seat. When the driver leaves the seat, the vehicle's network ownership is reverted to automatic with [BasePart:SetNetworkOwnershipAuto()](../reference/engine/classes/BasePart.md).

```lua
local Players = game:GetService("Players")

local vehicleSeat = script.Parent

vehicleSeat.Changed:Connect(function(prop)
	if prop == "Occupant" then
		local humanoid = vehicleSeat.Occupant
		if humanoid then
			-- Get the player from the character
			local player = Players:GetPlayerFromCharacter(humanoid.Parent)
			if player then
				vehicleSeat:SetNetworkOwner(player)
			end
		else
			-- Reset ownership when seat is unoccupied
			vehicleSeat:SetNetworkOwnershipAuto()
		end
	end
end)
```



For smooth performance and responsive behavior, ensure you also assign ownership of any loose [BaseParts](../reference/engine/classes/BasePart.md) on top of a vehicle to the same client that controls the vehicle.



## Visualizing ownership

To assist with network ownership debugging, Studio can render colored outlines around objects when playtesting.

[Upstream media: Video showing part ownership indicated through colored outlines](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/network-ownership/Visualization-Demo.mp4)


<table>
<thead>
	<tr>
		<th colspan="2">Outline color</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td><ColorSwatch value="rgb(30,100,50)" /></td>
		<td>(green)</td>
		<td>Your client owns the part and is simulating it.</td>
	</tr>
	<tr>
		<td><ColorSwatch value="rgb(160,0,0)" /></td>
		<td>(red)</td>
		<td>The part is within a "buffer zone" where your client is simulating it but it's still owned by something else. Your client might get ownership after this, or it may reject.</td>
	</tr>
	<tr>
		<td><ColorSwatch value="rgb(220,220,220)" />
<ColorSwatch value="rgb(140,140,140)" /></td>
		<td>(white/grey)</td>
		<td>Server or another client owns the part through either automatic network ownership or from explicit assignment through [part:SetNetworkOwner()](../reference/engine/classes/BasePart.md).</td>
	</tr>
	<tr>
		<td><ColorSwatch value="rgb(0,0,0)" /></td>
		<td>(black)</td>
		<td>The part is owned by neither the server nor the client. Physics will not apply to this part.</td>
	</tr>
</tbody>
</table>



Note that in a [multi-client simulation](../studio/testing-modes.md#multi-client-simulation), each client is assigned a unique color to indicate their ownership; this is mirrored in the [Server](../studio/testing-modes.md#toggle-clientserver) view, helping you determine which client owns which part(s) at any given time.



To enable network ownership visualization:

1. Click on the **visualization options** button in the upper-right corner of the 3D viewport.

   [Upstream media: A close up view of the 3D viewport with the Visualization Options button indicated in the upper-right corner.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Visualization-Options.png)

2. In the dropdown menu, toggle on **Network owners**.

## Security concerns

Roblox cannot verify physics calculations when a client has ownership over a [BasePart](../reference/engine/classes/BasePart.md). Clients can exploit this and send bad data to the server, such as teleporting the [BasePart](../reference/engine/classes/BasePart.md), making it go through walls or fly around.

Additionally, [BasePart.Touched](../reference/engine/classes/BasePart.md) events are tied to network ownership, meaning that a client can fire [Touched](../reference/engine/classes/BasePart.md) events on a [BasePart](../reference/engine/classes/BasePart.md) it owns and send it to the server, even if the server doesn't see it touch anything. For example, a client can make a sword deal damage to another player across the map by firing the event through script injections, so it's important to check the validity of such events fired by clients.

See [Security Tactics and Cheat Mitigation](../scripting/security/security-tactics.md) for detailed security tactics and cheat mitigation tactics for Roblox games.

Related: [Subject index](../../Indexes/physics.md) · [Reference home](../../INDEX.md)
