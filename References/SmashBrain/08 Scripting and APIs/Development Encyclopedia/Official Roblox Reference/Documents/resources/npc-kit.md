---
title: NPC kit — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/npc-kit.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/npc-kit.md
license: CC-BY-4.0 prose; MIT code samples
---

# NPC kit

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/npc-kit.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The content of this project and documentation can be used under Roblox's [Limited Use License](limited-use-license.md).



NPCs (non-player characters) can add a lot of depth to a game. All of the following NPCs can be visually customized, their [behavior modified](#configuration), and the zombie/soldiers can even defend an area by attacking players or other characters using a [tag system](#assign-tags) to set behavior.

To use an NPC in your game:

1. Select one of the following NPC kits:

   <GridContainer numColumns="2">
   

   <a href="https://www.roblox.com/library/3924238625/Drooling-Zombie-Rthro" target="_blank" rel="noopener">[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/npc-kit/Endorsed-NPC-Zombie.jpeg)</a>
   
Drooling Zombie

   

   

   <a href="https://www.roblox.com/library/3924234975/Soldier-Rthro" target="_blank" rel="noopener">[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/npc-kit/Endorsed-NPC-Soldiers.jpeg)</a>
   
Soldiers

   

   

   <a href="https://www.roblox.com/library/3924232032/RO-01-Robot" target="_blank" rel="noopener">[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/npc-kit/Endorsed-NPC-RO-01-Robots.jpeg)</a>
   
RO-01 Robots

   

   

   <a href="https://www.roblox.com/library/3924229481/NP-C-9000-Robot" target="_blank" rel="noopener">[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/npc-kit/Endorsed-NPC-NP-C-9000-Robots.jpeg)</a>
   
NP-C 9000 Robots

   

   </GridContainer>

2. On the NPC's item page, click the green **Get** button and confirm the transaction.
3. In Studio, open the [Toolbox](../projects/assets/toolbox.md).
4. Select your toolbox **Inventory** section.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Inventory-Tab.png)

5. Locate the NPC and click it to add it into the place.

## Character structure

Each NPC model typically contains the following objects:

<table>
<thead>
  <tr>
    <th>Object name or [Type]</th>
    <th>Type</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Animations</td>
    <td>[Folder](../reference/engine/classes/Folder.md)</td>
    <td>Contains [Animations](../reference/engine/classes/Animation.md), such as an `AttackAnimation` or `DeathAnimation`.</td>
  </tr>
  <tr>
    <td>Initial Poses</td>
    <td>[Folder](../reference/engine/classes/Folder.md)</td>
    <td>Contains posing information.</td>
  </tr>
  <tr>
    <td>[Animate](#animate)</td>
    <td>[Script](../reference/engine/classes/Script.md)</td>
    <td>Loads and plays animations on the character rig. See [Animate](#animate) for more details.</td>
  </tr>
  <tr>
    <td>[Accessory]</td>
    <td>[Accessory](../reference/engine/classes/Accessory.md)</td>
    <td>One of possibly multiple [Accessories](../reference/engine/classes/Accessory.md) for the NPC such as hats, weapons, etc. </td>
  </tr>
  <tr>
    <td>Health</td>
    <td>[Script](../reference/engine/classes/Script.md)</td>
    <td>Typically regenerates the [Humanoid](../reference/engine/classes/Humanoid.md) health over time. Disabling this will prevent the character from regenerating health. </td>
  </tr>
  <tr>
    <td>Humanoid</td>
    <td>[Humanoid](../reference/engine/classes/Humanoid.md)</td>
    <td>Manages [Humanoid](../reference/engine/classes/Humanoid.md) related properties, such as [Humanoid.Health](../reference/engine/classes/Humanoid.md), [Humanoid.WalkSpeed](../reference/engine/classes/Humanoid.md), [Humanoid.DisplayDistanceType](../reference/engine/classes/Humanoid.md), etc.</td>
  </tr>
  <tr>
    <td>NPC</td>
    <td>[Script](../reference/engine/classes/Script.md)</td>
<td>
<p>Defines character-specific behaviors such as roaming, attacking, etc. Parents the following objects:</p>
<p>**Maid** ([ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md%29) defines a class useful in releasing resources used.</p>
<p>**Ragdoll** ([ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md%29) defines a function that transforms a character into a loose physics-affected body (parents a RigTypes [ModuleScript](../reference/engine/classes/ModuleScript.md) that defines several helper functions).</p>
</td>
  </tr>
  <tr>
    <td>RbxNpcSounds</td>
    <td>[Script](../reference/engine/classes/Script.md)</td>
    <td>Defines and manages behavior related to character sound effects like running, dying, etc.</td>
  </tr>
  <tr>
    <td>[BodyParts](#bodyparts)</td>
    <td>[BasePart](../reference/engine/classes/BasePart.md)</td>
    <td>Various character body parts attached to the HumanoidRootPart or neighboring body parts through Motor6D or constraint objects. See [BodyParts](#bodyparts) for more details. </td>
  </tr>
  <tr>
    <td>HumanoidRootPart</td>
    <td>[BasePart](../reference/engine/classes/BasePart.md)</td>
    <td>A special invisible part that's considered the root of the rig; this is also the `PrimaryPart` of the character's [Model](../reference/engine/classes/Model.md).</td>
  </tr>
  <tr>
    <td>[Configuration](#configuration)</td>
    <td>[Configuration](../reference/engine/classes/Configuration.md)</td>
    <td>Contains value objects which tune various behaviors. See [Configuration](#configuration) for more details.</td>
  </tr>
</tbody>
</table>



**Square brackets []** refer to the object in general and the name doesn't matter. For example, [Model] refers to the weapon's [Model](../reference/engine/classes/Model.md) and you can rename it to whatever makes sense.



### Design notes

When using the NPC kit, keep in mind the following design notes:

- The visual appearance of an NPC can be customized by adding/modifying various [BodyParts] objects and by adding [Accessory](../reference/engine/classes/Accessory.md) objects.

- The Soldiers, Drooling Zombie, and NP-C 9000 Robots use Rthro as the base of their rig. However, the RO-01 Robots use a modified Rthro base that adds thruster parts connected to the **UpperTorso** using `WeldConstraints`. Using simple joints in this way lets you include extra geometry for your characters without changing the original base rig.

- At a basic level, NPC animations can be customized by modifying the `AnimationId` of existing Animation objects within the **Animate** script poses, or those within the **Animations** folder. Such a change is essentially an asset swap - to change the finer details, you can create custom copies of existing animations, and to play animations under different conditions, you can edit the **Animate** or **NPC** scripts directly. For more information, see [Animation](../animation/index.md).

### Animate

The Animate [Script](../reference/engine/classes/Script.md) in the NPC [Model](../reference/engine/classes/Model.md) handles [animation](../animation/index.md) related configurations and contains the following objects:

<table>
<thead>
  <tr>
    <th>Object name or [Type]</th>
    <th>Type</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>ScaleDampeningPercent</td>
    <td>[NumberValue](../reference/engine/classes/NumberValue.md)</td>
    <td>Defines how animation speeds are modified as the character is scaled (less than 1 implies animation playback scales inversely as a character is scaled).</td>
  </tr>
  <tr>
    <td>PlayEmote</td>
    <td>[BindableFunction](../reference/engine/classes/BindableFunction.md)</td>
    <td>This can be invoked by other scripts in order to force the assumption of a pose.</td>
  </tr>
  <tr>
    <td>[Pose]</td>
    <td>[StringValue](../reference/engine/classes/StringValue.md)</td>
    <td>Reference to a playable animation category such as idle, jump, walk, etc. This object can parent any number of [Animations](../reference/engine/classes/Animation.md). 
 
These [Animations](../reference/engine/classes/Animation.md) parent a **Weight** ([NumberValue](https://create.roblox.com/docs/reference/engine/classes/NumberValue.md%29) that prioritizes one of multiple animations to play while the pose is assumed; typically used to add variety to idle and dance poses.</td>
  </tr>
</tbody>
</table>

### BodyParts

The BodyPart [BasePart](../reference/engine/classes/BasePart.md) in the NPC [Model](../reference/engine/classes/Model.md) represent the various character body parts and contains the following objects:

<table>
<thead>
  <tr>
    <th>Object name or [Type]</th>
    <th>Type</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>AvatarPartScaleType</td>
    <td>[StringValue](../reference/engine/classes/StringValue.md)</td>
    <td> Determines how the part will be scaled; values can be **Classic**, **ProportionsNormal**, or **ProportionsSlender**.</td>
  </tr>
  <tr>
    <td>OriginalSize</td>
    <td>[Vector3Value](../reference/engine/classes/Vector3Value.md)</td>
    <td>Determines the size of the part when the character scaling is 1.</td>
  </tr>
  <tr>
    <td>[Attachment]</td>
    <td>[Attachment](../reference/engine/classes/Attachment.md)</td>
    <td>Defines a point relative to the individual part which scripts, effects, and objects such as a [Tool](../reference/engine/classes/Tool.md) or [Accessory](../reference/engine/classes/Accessory.md) may utilize during positioning.</td>
  </tr>
  <tr>
    <td>[Motor6D]</td>
    <td>[Motor6D](../reference/engine/classes/Motor6D.md)</td>
    <td>An animated joint between two body parts. Note that [Animator](../reference/engine/classes/Animator.md) depends on the name of [Motor6Ds](../reference/engine/classes/Motor6D.md) to be consistent with that of the [Motor6Ds](../reference/engine/classes/Motor6D.md) used when an animation was created, so avoid renaming this object.</td>
  </tr>
  <tr>
    <td>[Joint]</td>
    <td>[WeldConstraint](../reference/engine/classes/WeldConstraint.md), [Constraint](../reference/engine/classes/Constraint.md), [JointInstance](../reference/engine/classes/JointInstance.md)</td>
    <td> A non-animated joint between two body parts.</td>
  </tr>
  <tr>
    <td>[Sound]</td>
    <td>[Sound](../reference/engine/classes/Sound.md)</td>
    <td>Commonly found in the head or `HumanoidRootPart`; plays sounds from within the rig as controlled by the `RbxNpcSounds` script.</td>
  </tr>
</tbody>
</table>

### Configuration

Each NPC includes a [Configuration](../reference/engine/classes/Configuration.md) object within its hierarchy which acts as a container of value objects. These are used by the NPC script to tune various behaviors. Unless otherwise specified, these apply to all of the characters.

<table>
<thead>
  <tr>
    <th>Object name or [Type]</th>
    <th>Type</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>DestroyOnDeath</td>
    <td>[BoolValue](../reference/engine/classes/BoolValue.md)</td>
    <td>Causes the entire NPC to be destroyed shortly after it dies. Disable this for ragdolls to be persistent.</td>
  </tr>
  <tr>
    <td>PatrolEnabled</td>
    <td>[BoolValue](../reference/engine/classes/BoolValue.md)</td>
    <td>Causes the NPC to wander in an area around its starting position.</td>
  </tr>
  <tr>
    <td>PatrolRadius</td>
    <td>[NumberValue](../reference/engine/classes/NumberValue.md)</td>
    <td>Defines the maximum distance an NPC will wander from its starting position, assuming **PatrolEnabled** is true.</td>
  </tr>
  <tr>
    <td>RagdollEnabled</td>
    <td>[BoolValue](../reference/engine/classes/BoolValue.md)</td>
    <td>Causes the NPC to go limp when it dies, instead of breaking apart.</td>
  </tr>
  <tr>
    <td>AttackDamage</td>
    <td>[NumberValue](../reference/engine/classes/NumberValue.md)</td>
    <td>Defines how much health is lost by a victim when attacked by the NPC. This applies for Zombie and Soldier kits only.</td>
  </tr>
  <tr>
    <td>AttackDelay</td>
    <td>[NumberValue](../reference/engine/classes/NumberValue.md)</td>
    <td>Defines the minimum number of seconds between shots. This applies for Soldier kits only.</td>
  </tr>
  <tr>
    <td>AttackMode</td>
    <td>[NumberValue](../reference/engine/classes/NumberValue.md)</td>
    <td>Specifies what the soldier will attack, based on the [tagging system](#assign-tags). This applies for Soldier kits only.</td>
  </tr>
  <tr>
    <td>AttackRadius</td>
    <td>[NumberValue](../reference/engine/classes/NumberValue.md)</td>
    <td>Defines the maximum distance the NPC must be from a potential victim before it attempts to attack. This applies for Zombie and Soldier kits only.</td>
  </tr>
  <tr>
    <td>ClipCapacity</td>
    <td>[NumberValue](../reference/engine/classes/NumberValue.md)</td>
    <td>Defines how many bullets the soldier can fire before needing to reload. This applies for Soldier kits only.</td>
  </tr>
  <tr>
    <td>ReloadDelay</td>
    <td>[NumberValue](../reference/engine/classes/NumberValue.md)</td>
    <td>Defines how many seconds must pass before the soldier's weapon clip is reloaded. This applies for Soldier kits only.</td>
  </tr>
</tbody>
</table>

## Assign tags

The **NPC** script uses [CollectionService](../reference/engine/classes/CollectionService.md) tags to manage aggression toward other characters and players. Various tags from the following table can be assigned as follows:

- To assign tag(s) to another NPC, assign them to the NPC's top-level [Model](../reference/engine/classes/Model.md) using the [Tags](../studio/properties.md#instance-tags) section of its properties.
- To assign a tag to a [Player](../reference/engine/classes/Player.md) character, you can add a [Script](../reference/engine/classes/Script.md) to **StarterCharacterScripts** with a [CollectionService:AddTag()](../reference/engine/classes/CollectionService.md) call. For example:

  ```lua
  local CollectionService = game:GetService("CollectionService")

  CollectionService:AddTag(script.Parent, "SoldierEnemy")
  ```

<table>
<thead>
<tr>
<th>Tag</th>
<th>Purpose</th>
</tr>
</thead>
<tbody>
<tr>
<td>**SoldierEnemy** or **SoldierFriend**</td>
<td>
Determines if a soldier, based on its **AttackMode** configuration value, should attack another character. When the soldier's **AttackMode** is set to `1`, other characters must be tagged with **SoldierEnemy** to be considered attackable. When the soldier's **AttackMode** is set to `2`, all objects without the **SoldierFriend** tag are considered attackable. When the soldier's **AttackMode** is set to `3`, these tags are ignored entirely and the soldier will attack all characters.
</td>
</tr>
<tr>
<td>**ZombieFriend**</td>
<td>This tag is used by the zombie to determine whether it should not attack a character. When applied, the zombie becomes docile toward the tagged character.</td>
</tr>
</tbody>
</table>

Related: [Subject index](../../Indexes/resources.md) · [Reference home](../../INDEX.md)
