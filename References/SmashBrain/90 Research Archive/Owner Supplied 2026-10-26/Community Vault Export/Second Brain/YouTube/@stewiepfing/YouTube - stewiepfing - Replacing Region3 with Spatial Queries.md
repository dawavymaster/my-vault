> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Replacing Region3 with Spatial Queries"
tags: [source/youtube, lesson/video]
original_title: "Region3 Is Deprecated.. What Do You Use? | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=Zo8CGGPESSc
date: 2025-11-23
duration: "13:47"
duration_seconds: 827
video_id: "Zo8CGGPESSc"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "replaces deprecated Region3 with GetPartBoundsInBox, GetPartBoundsInRadius and GetPartsInPart, with OverlapParams and a visual hitbox demo for each"
---

# Replacing Region3 with Spatial Queries

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=Zo8CGGPESSc) · 2025-11-23 · 13:47

![[stewiepfing-Zo8CGGPESSc-01.jpg|320]]

## Summary

Region3 is deprecated. The replacements on `workspace` are `GetPartBoundsInBox(cframe, size, params)` for fast bounding-box overlap in a rotatable box, `GetPartBoundsInRadius(position, radius, params)` for spheres, and `GetPartsInPart(part, params)`, which does a full geometric check against a part's real shape (slower but accurate). He builds a visible hitbox part and prints what each method catches, using OverlapParams to filter the character out.

## Key steps

1. Create `OverlapParams.new()`, set `FilterType = Enum.RaycastFilterType.Exclude` and `FilterDescendantsInstances = { character }`.
2. Box: `workspace:GetPartBoundsInBox(root.CFrame * CFrame.new(0, 0, -4), Vector3.new(6, 6, 6), params)`.
3. Sphere: `workspace:GetPartBoundsInRadius(position, 10, params)` for AoE blasts.
4. Exact shape: `workspace:GetPartsInPart(hitboxPart, params)` for wedges, meshes and rotated shapes.
5. Collect unique Humanoids from the parts (several limbs per character) before applying damage.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `WorldRoot:GetPartBoundsInBox`
- `WorldRoot:GetPartBoundsInRadius`
- `WorldRoot:GetPartsInPart`
- `OverlapParams.new`
- `OverlapParams.FilterType`
- `OverlapParams.FilterDescendantsInstances`
- `OverlapParams.MaxParts`
- `Region3 (deprecated)`

## Gotchas

- The Bounds methods test bounding boxes, so a thin rotated part's box can report hits it doesn't visually touch.
- `GetPartsInPart` runs a full geometry test, so it costs more CPU than the Bounds methods. Use it only when shape accuracy matters.
- Results include every limb. Deduplicate by character or Humanoid.
- Run combat hit queries on the server (or validate them there) so clients can't fake hits.

## Example (original Luau, not the creator's code)

```lua
-- Server: AoE hit that damages each humanoid once
local function aoeDamage(origin: Vector3, radius: number, damage: number, attacker: Model)
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { attacker }

	local hitHumanoids: { [Humanoid]: true } = {}
	for _, part in workspace:GetPartBoundsInRadius(origin, radius, params) do
		local model = part:FindFirstAncestorOfClass("Model")
		local humanoid = model and model:FindFirstChildOfClass("Humanoid")
		if humanoid and not hitHumanoids[humanoid] then
			hitHumanoids[humanoid] = true
			humanoid:TakeDamage(damage)
		end
	end
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=Zo8CGGPESSc&t=0s) Intro
- [0:40](https://www.youtube.com/watch?v=Zo8CGGPESSc&t=40s) GetPartsBoundsInBox (Box)
- [4:38](https://www.youtube.com/watch?v=Zo8CGGPESSc&t=278s) GetPartsBoundsInRadius (Sphere)
- [9:04](https://www.youtube.com/watch?v=Zo8CGGPESSc&t=544s) GetPartsInPart (Accurate)
- [13:31](https://www.youtube.com/watch?v=Zo8CGGPESSc&t=811s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:48](https://www.youtube.com/watch?v=Zo8CGGPESSc&t=48s)**

![[stewiepfing-Zo8CGGPESSc-01.jpg]]

**[4:46](https://www.youtube.com/watch?v=Zo8CGGPESSc&t=286s)**

![[stewiepfing-Zo8CGGPESSc-02.jpg]]

**[9:12](https://www.youtube.com/watch?v=Zo8CGGPESSc&t=552s)**

![[stewiepfing-Zo8CGGPESSc-03.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Parallel Luau and Actors]]
- [[YouTube - stewiepfing - Trigonometry for Roblox Scripting]]
- [[YouTube - stewiepfing - Code Smells to Avoid]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Security and Anti-Exploit

**In the vault:**

- Spatial Queries GetPartBoundsInBox and Radius
- OverlapParams
- Region3
- Guide - Tools and Combat Hitboxes

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Region 3 is deprecated. So, what do you use to replace it? Today, I'm going to show you the methods that replace region 3 and make finding parts in an area so much easier. But before I show you them, if this video does help you guys in any way, please leave a like and subscribe. It helps the channel out a lot and I greatly appreciate it. But let's get on with the first method. Now, I'd like to note something also before I get started. Region 3 was not entirely deprecated, but its associated functions like find parts in region 3 were deprecated in favor of the new spatial query API. So that's why I'm making this video. But there are three
>
> **[0:40] GetPartsBoundsInBox (Box)**
>
> `[0:41]` main methods you can use to find parts [music] in an area. And the first one being get parts bound in box, which returns an array of parts whose bounding boxes overlap a box that we can control. And so with the box we can control the position [music] where it's placed and the size of it. So we are going to insert a local script in our starter player scripts. And the first thing we are going to do is look at the function. So workspace get parts bound in [music] box. And as you can see it takes a C frame which is the location of the center of the box. [music] And the size is a vector 3. That's just the size of the box. And then we have a thing called overlap params. So let's go ahead and make some variables for these. So we're going to say the position will be equal to a C frame new. Actually, it's kind of hard to understand. We're going to say center
>
> `[1:43]` and we're going to set that to be 050. And then we're going to get the size of the box. So size is equal to vector.create. And we're going to make that 12x 6x 12. And then we're going to send that in here. So center size. [music] And now let's take a look at overlap params. This just basically allows us to whitelist or blacklist items from being able to be shown up from the array. So how we do this is we say overlap or we're just going to say params is equal to overlap params and create a new one just like this. And then we're going to say the filter type will be enamcast filter type. So it uses the same as raycasting. [music] And we're going to say exclude. So the parts that we send in for this next table will be excluded from the result. And so when we put our box at the center of the world, it's
>
> `[2:43]` going to pick up the base plate and also the spawn location. So that's what we want to exclude from the result. So how we do that is we say params dot filter descendant instances will be equal to a new table and in this table we can also say game.workspace wait for child base plate and game workspace wait for child spawn location. So these two parts will not show up in our results and so that is the third thing we can pass here. So, params and like I said before, this returns an array. So, we're going to say local parts is equal to this and it gets all those parts. And then I'm going to print the parts to start out. And so, heading into your game, you can see that it printed out all of these parts. And all of these parts are just all a part of my character model. So, if we go in here, you can see there's all
>
> `[3:43]` these parts [music] and it picked up all of those. So now what we're going to do is put this in a while true do loop just so it keeps giving us a result. So parts [music] and then we're going to print the parts and then add a [music] task. Here just like that and then we'll see what this gives us. So, when we head into our game, you can see that it's printing over and over again the parts that it's found, which will be my character every time because I am currently in the area. But if I leave the area, and you can see that there are no longer any items in the table. And if I walk back in, then it detects that my character is in the area. So, pretty cool. Very simple. Just like that. >> [music]
>
> **[4:38] GetPartsBoundsInRadius (Sphere)**
>
> `[4:38]` >> So now this next one is called get parts bound in radius and it's basically the same thing as get parts bound in box except it checks parts in an area of a sphere instead of a box. So let's go ahead and switch up our script. If we type in workspace get parts [music] bound in radius the first thing now is a position which is a vector 3. So this will be again the center of the sphere and then the radius is the how big or the radius of the sphere. So get [music] parts bound in radius. We can send in a position like before. So we're going to say position vector create. This will be we're going to say 050 and then we are going to get the radius which we will set as [music] 10 just like that. So then from here it's
>
> `[5:41]` basically doing the same thing as we did last time. So I'm just going to go ahead and type all this out again. [music] >> [music] >> All right. So, here is the similar layout to the function we had before with get parts bound in box. And I think I forgot to mention that [music] get part bound in radius also takes overlap params. So, we're going to send in position then our radius and then we can see there is our overlap params or parameters and we're going to send in the variable we have up here. So, there we go. So then, as you can see, when we head into our game, it prints like it did before. And as you can see, it finds all of our character parts in there. And if I were to leave the circle or radius, then as you can see, it stops printing. [music] Now, to actually look at this a little
>
> `[6:42]` bit better, we're going to visualize it. So, we are going to make a sphere part to just have a better understanding of the radius. So we are going to head back in our script [music] and up here I am going to make a new sphere part. So instance new parts and then I'll just type out all of the properties from here. [music] All right. So here is our spheres properties and it's pretty basic but something that might catch your guys's eye is in the size we are setting the radius to be x* 2 on the x y and z axis. So why are we doing this? Well in Roblox when you set a part size property you're setting the diameter and not the radius. And so remember the diameter is the full
>
> `[7:44]` width across the entire sphere. So if you want a sphere with a radius of 10 studs, you need to multiply it by two to get the diameter of 20. So that's why we take it times two. We're just converting from radius to diameter. And so the visual sphere matches the detection area [music] from get parts bound in radius. So then if you head into your game, you guys can see that we have our sphere. And if we walk out. Oh, I think I forgot something. Oh, yep. [laughter] All right. So, I had forgot to add the sphere to the exclude list. So, let's do that real quick. Add sphere. And so, now, as we can see, it gets all of our character parts. But then, if we walk out, there we go. Now, it works. So walk in finds our character parts walk out and then we have an empty table. So that is the visual for get parts bound and
>
> `[8:46]` radius. And if we were to switch up the radius 20 then it will stay the same just like that.
>
> **[9:04] GetPartsInPart (Accurate)**
>
> `[9:04]` So, the last method I want to go over is [music] get parts in part. And so this does the same thing as the previous methods, but this one is more specific and accurate because it checks to see what parts are in another part, but it uses a full geometric collision check and uses the parts exact volume, making it more precise. And so as it says in the documentation, if you are just using simpler volumes, then use the two previous methods I've covered in the video as they are less accurate but perform more efficiently. So this method doesn't perform as efficiently because it gets the exact volume of the part you are checking. So that is why. And so if you were using it, you would say workspace get parts in part and then you would send in the part that you want to check for other parts [music] in. And
>
> `[10:04]` then again there is the overlap parameters. So as an example here I have this cone mesh we are going to use to test this method. So let's go ahead and do that. We are going to get the part. So local cone is equal to game workspace cone and then same thing as before while true do throw in our cone. I'm not going to send in overlap params cuz I don't think it'll pick up the base plate and spawn location. So we're going to get the parts and then print parts task.weight so this doesn't crash the studio. And then let's go ahead open up our output. Test the game. Doesn't detect the uh base plate. But if we go into it, then there we go. It detects our character. And even if we jump out because it is so precise like that, it stops printing for a
>
> `[11:05]` second when we are no longer in the part. And so that shows that this method is very accurate and takes in the object very precisely. And so just as another example of using these methods here, I have a crate mining system where I have our pickaxe and I can [music] break this crate as you can see here. And so how I'm detecting the hit is by using get parts [music] in part. And so you guys might be thinking that's kind of weird because the pickaxe is kind of small and might not work a lot of the time. So that is why in the part in the pickaxe I actually use a hit box around it. And so here if I open the pickaxe up here is
>
> `[12:08]` the hit box that covers [music] the tool that looks like that. And so then you guys also might be wondering why am I using get [music] part in part if I only have a basic shape like a hitbox that I'm uh detecting for. And so I'm using get part in part just because if I were to use uh get part bound in [music] box I would have to update that parts position all the time. So, wherever the character is with the tool, I would have to update that as well. So, just having the hitbox and it automatically detecting where the hitbox is and sending the hitbox into the method, then it just makes my life a little bit easier cuz I don't have to keep updating the position of a box that I send in to get parts bound in box. And as you can
>
> `[13:10]` see, it works very well. And you don't even have to be 100% hitting the crate fully for it to be working. So, it's just easier for me to work with. And it's also just very nice. So, there we go.
>
> **[13:31] Outro**
>
> `[13:31]` And so, yeah, guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and the subscribe button. I'll see you guys in the next video. Peace.
