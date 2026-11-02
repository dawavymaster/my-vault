---
title: Defensive design tactics — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: scripting/security/defensive-design.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/scripting/security/defensive-design.md
license: CC-BY-4.0 prose; MIT code samples
---

# Defensive design tactics

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/scripting/security/defensive-design.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The following content covers various concepts and tactics to improve security and mitigate cheating in your Roblox games. It's highly recommended that all developers read through these to ensure that your games are secure and fair for all users. Check the sidebar for additional security topics.



Basic design decisions can serve as "first step" security measures to discourage exploits. The core principle is to design systems where cheating is either impossible or provides no meaningful advantage, rather than trying to detect and prevent cheating after the fact.

Consider a shooter game where players earn points for kills. An exploiter might create bots that teleport to the same location to be repeatedly killed for easy points. This scenario illustrates the difference between reactive and defensive approaches:

<table><thead>
  <tr>
    <th>Approach</th>
    <th>Predictable outcome</th>
  </tr></thead>
<tbody>
  <tr>
    <td>Chase down bots by writing code that attempts to detect them (reactive approach).</td>
    <td>
		
Exploiters seeking quick points will find a way around your complex detection code and use their bots in a different way.

		</td>
  </tr>
  <tr>
    <td>Reduce or outright remove point gains for kills on newly spawned players (defensive approach).</td>
    <td>
		
Extra time and friction is now required for exploiters because they get no points for instantly killing their bots. Additionally, "spawn campers" are discouraged because they no longer get points for killing newly spawned players.

		</td>
  </tr>
</tbody>
</table>

Additional defensive design scenarios:

<table><thead>
  <tr>
    <th>Potential exploit scenario</th>
    <th>Reactive Approach (less effective)</th>
    <th>Defensive approach (more effective)</th>
  </tr></thead>
<tbody>
  <tr>
    <td>(Obby) Exploiter teleports to the end to claim rewards</td>
    <td>Only check the player's final position and try to detect impossible completion times</td>
    <td>Design with mandatory, sequential checkpoints. Server validates each checkpoint was activated in order before granting rewardsYou can add another layer by flagging players who complete stages faster than humanly possible. The design of the game (requiring checkpoints) is what enables the effective server-side validation.</td>
  </tr>
  <tr>
    <td>(Combat) Client reports dealing impossible damage amounts</td>
    <td>Try to detect and filter out impossible damage values</td>
    <td>Server calculates all damage from server-sided weapon stats and validates hits through server-side raycasting</td>
  </tr>
  <tr>
    <td>(Economy) Exploiter duplicates items through rapid requests</td>
    <td>Try to detect duplicate requests or unusual patterns</td>
    <td>Implement server-side cooldowns and validate all transactions against current player inventory state</td>
  </tr>
</tbody></table>


 <AlertTitle>Key principle</AlertTitle> 
 When designing a new feature, ask yourself: "How would an exploiter abuse this, and can I change the design to make that abuse impossible or worthless?" Instead of trying to detect cheating after it happens, design your game so that cheating either cannot occur or provides no meaningful advantage.

Related: [Subject index](../../../Indexes/scripting.md) · [Reference home](../../../INDEX.md)
