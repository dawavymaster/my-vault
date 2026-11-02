---
title: Use animations — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: animation/using.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/using.md
license: CC-BY-4.0 prose; MIT code samples
---

# Use animations

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/using.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Once you have [created an animation](editor.md), you need to use scripts to include them in your game. You can either [play animations manually](#play-animations-from-scripts) from scripts or [replace default animations](#replace-default-animations) for player characters.

## Play animations from scripts

In some cases, you'll need to play an animation directly from inside a script, such as when a user presses a certain key or picks up a special item.

### Humanoids

To play an animation on a rig containing a [Humanoid](../reference/engine/classes/Humanoid.md)
object, such as typical playable characters, follow this basic pattern:

1. Ensure that the local player's [Humanoid](../reference/engine/classes/Humanoid.md) contains an [Animator](../reference/engine/classes/Animator.md) object.
2. Create a new [Animation](../reference/engine/classes/Animation.md) instance with the proper [AnimationId](../reference/engine/classes/Animation.md).
3. Load the animation via [Animator:LoadAnimation()](../reference/engine/classes/Animator.md) to create an [AnimationTrack](../reference/engine/classes/AnimationTrack.md).
4. Play the track with [AnimationTrack:Play()](../reference/engine/classes/AnimationTrack.md).

For example, the following [LocalScript](../reference/engine/classes/LocalScript.md), when placed in
[StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md), loads a "kick" animation onto the player's character and plays it. The script also utilizes the [GetMarkerReachedSignal()](../reference/engine/classes/AnimationTrack.md) method to detect when a specific [animation event](events.md) occurs.

```lua title="LocalScript - Play Custom Animation on Player Character"
local Players = game:GetService("Players")

local player = Players.LocalPlayer
local character = player.Character or player.CharacterAdded:Wait()

-- Ensure that the character's humanoid contains an "Animator" object
local humanoid = character:WaitForChild("Humanoid")
local animator = humanoid:WaitForChild("Animator")

-- Create a new "Animation" instance and assign an animation asset ID
local kickAnimation = Instance.new("Animation")
kickAnimation.AnimationId = "rbxassetid://2515090838"

-- Load the animation onto the animator
local kickAnimationTrack = animator:LoadAnimation(kickAnimation)

-- If a named event was defined for the animation, connect it to "GetMarkerReachedSignal()"
kickAnimationTrack:GetMarkerReachedSignal("KickEnd"):Connect(function(paramString)
	print(paramString)
end)

task.wait(4)

-- Play the animation track
kickAnimationTrack:Play()
```

### Non-humanoids

To play animations on rigs that do **not** contain a [Humanoid](../reference/engine/classes/Humanoid.md), you must create an [AnimationController](../reference/engine/classes/AnimationController.md) with a child [Animator](../reference/engine/classes/Animator.md). For example, the following [Script](../reference/engine/classes/Script.md) (assumed to be a direct child of the rig) loads a "kick" animation and plays it.

```lua title="Script - Play Custom Animation on Character Rig"
local rig = script.Parent

-- Create a new "Animation" instance and assign an animation asset ID
local kickAnimation = Instance.new("Animation")
kickAnimation.AnimationId = "rbxassetid://2515090838"

-- Create a new "AnimationController" and "Animator"
local animationController = Instance.new("AnimationController")
animationController.Parent = rig

local animator = Instance.new("Animator")
animator.Parent = animationController

-- Load the animation onto the animator
local kickAnimationTrack = animator:LoadAnimation(kickAnimation)

-- If a named event was defined for the animation, connect it to "GetMarkerReachedSignal()"
kickAnimationTrack:GetMarkerReachedSignal("KickEnd"):Connect(function(paramString)
	print(paramString)
end)

task.wait(4)

-- Play the animation track
kickAnimationTrack:Play()
```

## Replace default animations

By default, Roblox player characters include common animations like running,
climbing, swimming, and jumping. You can replace these [default animations](#default-character-animations) with animations from the [catalog](#catalog-animations) or with your own [custom](editor.md) animations.

1. Obtain the **asset ID** of the new animation as follows:

   - For a custom animation built with the [Animation Editor](editor.md), follow the [export](editor.md#exporting-an-animation) instructions.
   - Copy an appropriate ID from the [catalog animation reference](#catalog-animations) below. For example, to replace the default run animation with the <a href="https://www.roblox.com/catalog/658830056/Ninja-Run" target="_blank" rel="noopener">Ninja&nbsp;Run</a> variant, use `656118852`.

2. In the [Explorer](../studio/explorer.md) window, add a new [Script](../reference/engine/classes/Script.md) to **ServerScriptService**.

   1. Hover over **ServerScriptService** and click the &CirclePlus; button.
   2. From the contextual menu, insert a **Script**.

3. In the new script, paste the following code:

   ```lua title="Script - Replace Default Character Animations"
   local Players = game:GetService("Players")

   local function onCharacterAdded(character)
   	-- Get animator on humanoid
   	local humanoid = character:WaitForChild("Humanoid")
   	local animator = humanoid:WaitForChild("Animator")

   	-- Stop all animation tracks
   	for _, playingTrack in animator:GetPlayingAnimationTracks() do
   		playingTrack:Stop(0)
   	end

   	local animateScript = character:WaitForChild("Animate")
   	--animateScript.run.RunAnim.AnimationId = "rbxassetid://"
   	--animateScript.walk.WalkAnim.AnimationId = "rbxassetid://"
   	--animateScript.jump.JumpAnim.AnimationId = "rbxassetid://"
   	--animateScript.idle.Animation1.AnimationId = "rbxassetid://"
   	--animateScript.idle.Animation2.AnimationId = "rbxassetid://"
   	--animateScript.fall.FallAnim.AnimationId = "rbxassetid://"
   	--animateScript.swim.Swim.AnimationId = "rbxassetid://"
   	--animateScript.swimidle.SwimIdle.AnimationId = "rbxassetid://"
   	--animateScript.climb.ClimbAnim.AnimationId = "rbxassetid://"
   end

   local function onPlayerAdded(player)
   	player.CharacterAppearanceLoaded:Connect(onCharacterAdded)
   end

   Players.PlayerAdded:Connect(onPlayerAdded)
   ```

4. For each line that references a [default character animation](#default-character-animations), uncomment it and paste the replacement ID after `rbxassetid://`. For example, to change the default run animation to the <a href="https://www.roblox.com/catalog/658830056/Ninja-Run" target="_blank" rel="noopener">Ninja&nbsp;Run</a> variant:

   ```lua title="Script - Replace Default Character Animations" highlight="14"
   local Players = game:GetService("Players")

   local function onCharacterAdded(character)
   	-- Get animator on humanoid
   	local humanoid = character:WaitForChild("Humanoid")
   	local animator = humanoid:WaitForChild("Animator")

   	-- Stop all animation tracks
   	for _, playingTrack in animator:GetPlayingAnimationTracks() do
   		playingTrack:Stop(0)
   	end

   	local animateScript = character:WaitForChild("Animate")
   	animateScript.run.RunAnim.AnimationId = "rbxassetid://656118852"
   	--animateScript.walk.WalkAnim.AnimationId = "rbxassetid://"
   	--animateScript.jump.JumpAnim.AnimationId = "rbxassetid://"
   	--animateScript.idle.Animation1.AnimationId = "rbxassetid://"
   	--animateScript.idle.Animation2.AnimationId = "rbxassetid://"
   	--animateScript.fall.FallAnim.AnimationId = "rbxassetid://"
   	--animateScript.swim.Swim.AnimationId = "rbxassetid://"
   	--animateScript.swimidle.SwimIdle.AnimationId = "rbxassetid://"
   	--animateScript.climb.ClimbAnim.AnimationId = "rbxassetid://"
   end

   local function onPlayerAdded(player)
   	player.CharacterAppearanceLoaded:Connect(onCharacterAdded)
   end

   Players.PlayerAdded:Connect(onPlayerAdded)
   ```

## Set animation weights

You can use multiple animations for the same action. For example, there
are two `idle` variations in the code sample for [replacing default animations](#replace-default-animations).

When multiple animations exist for a character state, the **Animate** script
randomly chooses which one to play, but you can influence the outcome by
setting the animation's `Weight` value under the following formula:

- **animation weight / total weight of all state animations**

In the following example, `idle.Animation1` will play ⅓ of the time the character is idle, while `idle.Animation2` will play ⅔ of the time.

```lua title="Script - Replace Default Character Animations" highlight="3,4"
	animateScript.idle.Animation1.AnimationId = "rbxassetid://656117400"
	animateScript.idle.Animation2.AnimationId = "rbxassetid://656118341"
	animateScript.idle.Animation1.Weight.Value = 5
	animateScript.idle.Animation2.Weight.Value = 10
```

## Animation references

### Default character animations

The following table contains all of the default character animations that you can [replace](#replace-default-animations) with [catalog](#catalog-animations) animations or your own [custom](editor.md) animations. Note that **Idle** has two variations which you can [weight](#set-animation-weights) to play more or less frequently.

<table>
  <tbody>
    <tr>
      <th>Character action</th>
      <th>Animate script reference</th>
    </tr>
	<tr>
      <td>**Run**</td>
      <td>`animateScript.run.RunAnim.AnimationId`</td>
    </tr>
	<tr>
      <td>**Walk**</td>
      <td>`animateScript.walk.WalkAnim.AnimationId`</td>
    </tr>
	<tr>
      <td>**Jump**</td>
      <td>`animateScript.jump.JumpAnim.AnimationId`</td>
    </tr>
	<tr>
      <td>**Idle**</td>
      <td>
        `animateScript.idle.Animation1.AnimationId`

        `animateScript.idle.Animation2.AnimationId`
      </td>
    </tr>
	<tr>
      <td>**Fall**</td>
      <td>`animateScript.fall.FallAnim.AnimationId`</td>
    </tr>
	<tr>
      <td>**Swim**</td>
      <td>
        `animateScript.swim.Swim.AnimationId`
      </td>
    </tr>
	<tr>
      <td>**Swim (Idle)**</td>
      <td>
        `animateScript.swimidle.SwimIdle.AnimationId`
      </td>
    </tr>
	<tr>
      <td>**Climb**</td>
      <td>`animateScript.climb.ClimbAnim.AnimationId`</td>
    </tr>
  </tbody>
</table>

### Catalog animations

When using avatar animation bundles to [replace default animations](#replace-default-animations), use the following references for the respective asset IDs. For example, if you want to apply the <a href="https://www.roblox.com/catalog/658832070/Ninja-Jump" target="_blank" rel="noopener">Ninja&nbsp;Jump</a> animation, use `656117878`. Note that **Idle** has multiple variations.

<table>
  <tbody>
	<tr>
	  <td>
	  	<a href="https://www.roblox.com/bundles/34/Astronaut-Animation-Pack" target="_blank" rel="noopener">**Astronaut**</a>
	  </td>
	  <td>
		

			
**Run**
891636393

			
**Walk**
891636393

			
**Jump**
891627522

			
**Idle**
891621366, 891633237, 1047759695

			
**Fall**
891617961

			
**Swim**
891639666

			
**Swim (Idle)**
891663592

			
**Climb**
891609353

		

	  </td>
	</tr>
	<tr>
	  <td>
	  	<a href="https://www.roblox.com/bundles/39/Bubbly-Animation-Package" target="_blank" rel="noopener">**Bubbly**</a>
	  </td>
	  <td>
		

			
**Run**
910025107

			
**Walk**
910034870

			
**Jump**
910016857

			
**Idle**
910004836, 910009958, 1018536639

			
**Fall**
910001910

			
**Swim**
910028158

			
**Swim (Idle)**
910030921

			
**Climb**
909997997

		

	  </td>
	</tr>
	<tr>
	  <td>
	    <a href="https://www.roblox.com/bundles/56/Cartoony-Animation-Package" target="_blank" rel="noopener">**Cartoony**</a>
	  </td>
	  <td>
		

			
**Run**
742638842

			
**Walk**
742640026

			
**Jump**
742637942

			
**Idle**
742637544, 742638445, 885477856

			
**Fall**
742637151

			
**Swim**
742639220

			
**Swim (Idle)**
742639812

			
**Climb**
742636889

		

	  </td>
	</tr>
	<tr>
	  <td>
	    <a href="https://www.roblox.com/bundles/48/Elder-Animation-Package" target="_blank" rel="noopener">**Elder**</a>
	  </td>
	  <td>
		

			
**Run**
845386501

			
**Walk**
845403856

			
**Jump**
845398858

			
**Idle**
845397899, 845400520, 901160519

			
**Fall**
845396048

			
**Swim**
845401742

			
**Swim (Idle)**
845403127

			
**Climb**
845392038

		

	  </td>
	</tr>
	<tr>
	  <td>
	    <a href="https://www.roblox.com/bundles/68/Knight-Animation-Package" target="_blank" rel="noopener">**Knight**</a>
	  </td>
	  <td>
		

			
**Run**
657564596

			
**Walk**
657552124

			
**Jump**
658409194

			
**Idle**
657595757, 657568135, 885499184

			
**Fall**
657600338

			
**Swim**
657560551

			
**Swim (Idle)**
657557095

			
**Climb**
658360781

		

	  </td>
	</tr>
	<tr>
	  <td>
	    <a href="https://www.roblox.com/bundles/79/Levitation-Animation-Pack" target="_blank" rel="noopener">**Levitation**</a>
      </td>
	  <td>
		

			
**Run**
616010382

			
**Walk**
616013216

			
**Jump**
616008936

			
**Idle**
616006778, 616008087, 886862142

			
**Fall**
616005863

			
**Swim**
616011509

			
**Swim (Idle)**
616012453

			
**Climb**
616003713

		

	  </td>
	</tr>
	<tr>
	  <td>
	    <a href="https://www.roblox.com/bundles/63/Mage-Animation-Package" target="_blank" rel="noopener">**Mage**</a>
	  </td>
	  <td>
		

			
**Run**
707861613

			
**Walk**
707897309

			
**Jump**
707853694

			
**Idle**
707742142, 707855907, 885508740

			
**Fall**
707829716

			
**Swim**
707876443

			
**Swim (Idle)**
707894699

			
**Climb**
707826056

		

	  </td>
	</tr>
	<tr>
	  <td>
	    <a href="https://www.roblox.com/bundles/75/Ninja-Animation-Package" target="_blank" rel="noopener">**Ninja**</a>
	  </td>
	  <td>
		

			
**Run**
656118852

			
**Walk**
656121766

			
**Jump**
656117878

			
**Idle**
656117400, 656118341, 886742569

			
**Fall**
656115606

			
**Swim**
656119721

			
**Swim (Idle)**
656121397

			
**Climb**
656114359

		

	  </td>
	</tr>
	<tr>
	  <td>
	    <a href="https://www.roblox.com/bundles/55/Pirate-Animation-Package" target="_blank" rel="noopener">**Pirate**</a>
	  </td>
	  <td>
		

			
**Run**
750783738

			
**Walk**
750785693

			
**Jump**
750782230

			
**Idle**
750781874, 750782770, 885515365

			
**Fall**
750780242

			
**Swim**
750784579

			
**Swim (Idle)**
750785176

			
**Climb**
750779899

		

	  </td>
	</tr>
	<tr>
	  <td>
	    <a href="https://www.roblox.com/bundles/82/Robot-Animation-Pack" target="_blank" rel="noopener">**Robot**</a>
	  </td>
	  <td>
		

			
**Run**
616091570

			
**Walk**
616095330

			
**Jump**
616090535

			
**Idle**
616088211, 616089559, 885531463

			
**Fall**
616087089

			
**Swim**
616092998

			
**Swim (Idle)**
616094091

			
**Climb**
616086039

		

	  </td>
	</tr>
	<tr>
      <td>
        <a href="https://www.roblox.com/bundles/356/Rthro-Animation-Package" target="_blank" rel="noopener">**Rthro**</a>
      </td>
	  <td>
		

			
**Run**
2510198475

			
**Walk**
2510202577

			
**Jump**
2510197830

			
**Idle**
2510197257, 2510196951, 3711062489

			
**Fall**
2510195892

			
**Swim**
2510199791

			
**Swim (Idle)**
2510201162

			
**Climb**
2510192778

		

	  </td>
	</tr>
	<tr>
      <td>
        <a href="https://www.roblox.com/bundles/83/Stylish-Animation-Pack" target="_blank" rel="noopener">**Stylish**</a>
      </td>
	  <td>
		

			
**Run**
616140816

			
**Walk**
616146177

			
**Jump**
616139451

			
**Idle**
616136790, 616138447, 886888594

			
**Fall**
616134815

			
**Swim**
616143378

			
**Swim (Idle)**
616144772

			
**Climb**
616133594

		

	  </td>
	</tr>
	<tr>
      <td>
        <a href="https://www.roblox.com/bundles/81/Superhero-Animation-Pack" target="_blank" rel="noopener">**Superhero**</a>
      </td>
	  <td>
		

			
**Run**
616117076

			
**Walk**
616122287

			
**Jump**
616115533

			
**Idle**
616111295, 616113536, 885535855

			
**Fall**
616108001

			
**Swim**
616119360

			
**Swim (Idle)**
616120861

			
**Climb**
616104706

		

	  </td>
	</tr>
	<tr>
      <td>
        <a href="https://www.roblox.com/bundles/43/Toy-Animation-Pack" target="_blank" rel="noopener">**Toy**</a>
      </td>
	  <td>
		

			
**Run**
782842708

			
**Walk**
782843345

			
**Jump**
782847020

			
**Idle**
782841498, 782845736, 980952228

			
**Fall**
782846423

			
**Swim**
782844582

			
**Swim (Idle)**
782845186

			
**Climb**
782843869

		

	  </td>
	</tr>
	<tr>
      <td>
        <a href="https://www.roblox.com/bundles/33/Vampire-Animation-Pack" target="_blank" rel="noopener">**Vampire**</a>
      </td>
	  <td>
		

			
**Run**
1083462077

			
**Walk**
1083473930

			
**Jump**
1083455352

			
**Idle**
1083445855, 1083450166, 1088037547

			
**Fall**
1083443587

			
**Swim**
1083464683

			
**Swim (Idle)**
1083467779

			
**Climb**
1083439238

		

	  </td>
	</tr>
	<tr>
      <td>
        <a href="https://www.roblox.com/bundles/32/Werewolf-Animation-Pack" target="_blank" rel="noopener">**Werewolf**</a>
      </td>
	  <td>
		

			
**Run**
1083216690

			
**Walk**
1083178339

			
**Jump**
1083218792

			
**Idle**
1083195517, 1083214717, 1099492820

			
**Fall**
1083189019

			
**Swim**
1083222527

			
**Swim (Idle)**
1083225406

			
**Climb**
1083182000

		

	  </td>
	</tr>
	<tr>
      <td>
        <a href="https://www.roblox.com/bundles/80/Zombie-Animation-Pack" target="_blank" rel="noopener">**Zombie**</a>
      </td>
	  <td>
		

			
**Run**
616163682

			
**Walk**
616168032

			
**Jump**
616161997

			
**Idle**
616158929, 616160636, 885545458

			
**Fall**
616157476

			
**Swim**
616165109

			
**Swim (Idle)**
616166655

			
**Climb**
616156119

		

	  </td>
	</tr>
  </tbody>
</table>

Related: [Subject index](../../Indexes/animation.md) · [Reference home](../../INDEX.md)
