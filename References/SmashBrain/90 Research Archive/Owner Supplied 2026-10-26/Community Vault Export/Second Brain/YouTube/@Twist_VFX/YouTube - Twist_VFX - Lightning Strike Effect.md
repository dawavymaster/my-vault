> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Lightning Strike Effect"
tags: [source/youtube, lesson/video, art-assets]
original_title: "How to Make a Lightning Strike Effect | Roblox Studio"
channel: "@Twist_VFX"
platform: youtube
source: https://www.youtube.com/watch?v=GlDhWYsR05s
date: 2026-05-31
duration: "45:17"
duration_seconds: 2717
video_id: "GlDhWYsR05s"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "layers a full lightning strike (bolt, flare, ground glow, dark smoke, specks, outward wind) and scripts it through a RemoteEvent with cloning, Debris and flung rock debris"
---

# Lightning Strike Effect

From [[@Twist_VFX Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=GlDhWYsR05s) · 2026-05-31 · 45:17

![[Twist_VFX-GlDhWYsR05s-01.jpg|320]]

## Summary

A lightning strike made for a real game. The particle half (about 28 minutes) builds a tall bolt texture placed so it reaches but doesn't clip the ground, a darker bolt for contrast, a glow impact, an elevated flare, ground effects using VelocityPerpendicular orientation, dark smoke (he notes lightning reads better with dark smoke), specks, a flashing glow in shades of blue, and outward wind at SpreadAngle 180. The script half fires a RemoteEvent with the mouse position. The server clones the effect from ReplicatedStorage, lifts it slightly off the ground, emits each emitter by an EmitCount attribute, disables looping ones after an EmitDuration attribute, uses Debris to clean up, and flings randomly rotated SmoothPlastic rock parts for debris.

## Key steps

1. Make the bolt as a ParticleEmitter with a lightning texture, a tall Size and a short Lifetime. Set its ZOffset high enough that it isn't hidden but doesn't clip the floor.
2. For ground layers (scorch, glow, flare), set Orientation to VelocityPerpendicular so they lie flat. Remember that ZOffset can't save flat ground particles from clipping.
3. Add dark smoke and light specks, randomize Size and Lifetime ranges, and use a blue Color sequence on the flash.
4. Put the finished effect in ReplicatedStorage/VFX. A RemoteEvent sends the target position, and the server validates it, clones the effect, positions it slightly above the ground, and calls `Emit(EmitCount)` on each emitter.
5. Spawn a few rock parts with random rotation and size, set Material to SmoothPlastic, give them an outward velocity, and add them to Debris.
6. Clean up the clone with `Debris:AddItem` after the longest Lifetime.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ParticleEmitter:Emit`
- `ParticleEmitter.Orientation (VelocityPerpendicular)`
- `ParticleEmitter.SpreadAngle`
- `ParticleEmitter.ZOffset`
- `ParticleEmitter.Color (ColorSequence)`
- `RemoteEvent:FireServer / OnServerEvent`
- `Debris:AddItem`
- `Instance:GetAttribute`
- `BasePart.AssemblyLinearVelocity`
- `Enum.Material.SmoothPlastic`

## Gotchas

- Paste emitters into a part with Ctrl+Shift+V (paste into) in Studio so they land inside the selection.
- Clamp and sanity-check the client-sent position on the server (distance from the caster) before spawning anything.
- Flat ground particles clip through slopes whatever the ZOffset, so lift the spawn point a little.
- Unanchored debris for every strike adds physics load. Keep the count low and clean up fast.

## Example (original Luau, not the creator's code)

```lua
-- Server: validated lightning strike at a target position
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Debris = game:GetService("Debris")
local remote = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("Lightning") :: RemoteEvent
local template = ReplicatedStorage:WaitForChild("VFX"):WaitForChild("Lightning") :: BasePart
local MAX_RANGE, COOLDOWN = 120, 2
local last: { [Player]: number } = {}

remote.OnServerEvent:Connect(function(player, target)
	if typeof(target) ~= "Vector3" then return end
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not root or (root.Position - target).Magnitude > MAX_RANGE then return end
	if os.clock() - (last[player] or 0) < COOLDOWN then return end
	last[player] = os.clock()

	local fx = template:Clone()
	fx.Anchored, fx.CanCollide = true, false
	fx.Position = target + Vector3.new(0, 0.2, 0) -- avoid ground clipping
	fx.Parent = workspace
	for _, e in fx:GetDescendants() do
		if e:IsA("ParticleEmitter") then e:Emit(e:GetAttribute("EmitCount") or 15) end
	end
	Debris:AddItem(fx, 3)
end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=GlDhWYsR05s&t=0s) Intro
- [0:11](https://www.youtube.com/watch?v=GlDhWYsR05s&t=11s) Particles
- [27:51](https://www.youtube.com/watch?v=GlDhWYsR05s&t=1671s) Scripting
- [45:07](https://www.youtube.com/watch?v=GlDhWYsR05s&t=2707s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:19](https://www.youtube.com/watch?v=GlDhWYsR05s&t=19s)**

![[Twist_VFX-GlDhWYsR05s-01.jpg]]

**[9:26](https://www.youtube.com/watch?v=GlDhWYsR05s&t=566s)**

![[Twist_VFX-GlDhWYsR05s-02.jpg]]

**[20:45](https://www.youtube.com/watch?v=GlDhWYsR05s&t=1245s)**

![[Twist_VFX-GlDhWYsR05s-03.jpg]]

**[27:59](https://www.youtube.com/watch?v=GlDhWYsR05s&t=1679s)**

![[Twist_VFX-GlDhWYsR05s-04.jpg]]

**[39:37](https://www.youtube.com/watch?v=GlDhWYsR05s&t=2377s)**

![[Twist_VFX-GlDhWYsR05s-05.jpg]]

## Related

- Profile: [[@Twist_VFX Profile]]
- [[YouTube - Twist_VFX - Simple Beam Effect]]
- [[YouTube - Twist_VFX - Stylized Explosion VFX]]
- [[YouTube - Twist_VFX - Slash VFX with Beams, Meshes and Debris]]

**Skill hubs:**

- Skill - VFX and Particles
- Skill - Networking and Client-Server

**In the vault:**

- ParticleEmitters
- Particle Emit
- Particle ZOffset
- Debris Service
- Art - VFX and Particle Recipes
- RemoteEvents

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Welcome back everybody. Today I thought I'd show you how to do this lightning effect in Roblox Studio. I actually have to make this for a game, so I thought I might as well record it and knock out two birds with one stone. So, here it is. So, I think the main
>
> **[0:11] Particles**
>
> `[0:12]` look I'm going to go for with this one is like a big lightning bolt and then just some debris and stuff left on the ground. I don't know how to explain it too well, but you'll see what I mean. We're just going to have some lightning that stays on the ground after it already emits. First, I think I'm going to do my lightning bolt just because that's the easy part. I'm not sure how big I want this actually. Let's get a player in here for scale. That's not right. There we go. Yeah, that might be a bit big. We'll go like 10 studs tall maybe. Well, that'll be the radius cuz our attachment's in the center, so it's going to be about four times as tall as a actual player, I think. This video is going to be a lot quicker-paced because I've made a lot of videos by this point. I feel like most of you get the general idea of what I'm doing. So, we're going to find some lightning bolt textures. I'm not
>
> `[1:14]` sure if this one's actually going to be any good. Uh well, first of all, I should probably just emit this as its own particle. We're going to face world up because it's a lightning bolt, so we want it to be always horizontal or always vertical. Size should be about 10-ish. Okay, my repeat's really low. I'll set it to one. I don't like that texture at all. That one's better. I mean, like I always do, I'm going to be using multiple textures, but I want to find some good base ones first and And can just build off of that. So, I'm going to go mostly cartoony textures. Just cuz I think the realistic lightning textures usually look pretty stupid, to be honest. >> [laughter] >> I don't like how thin they are. So, I kind of always do stylized
>
> `[2:14]` lightning. Go like seven, maybe. I don't know how much this should glow. This also isn't hitting the ground. So, we're going to size that up just a smidge. We might use the offset, actually, just to make sure it like it doesn't clip through the ground, but we want it to reach the ground still. And that was not high enough. I don't know if I need all that much for my main lightning. And I feel like this actually is getting kind of short. So, I might bump it up. I don't know if I want it all the way to where I had it before. Okay, yeah, this is better. My actual lightning bolt isn't going to be that crazy. Cuz I don't want to overdo it. For that, we'll go a lot heavier with the impact. Uh that's going to look dumb no matter
>
> `[3:15]` what I do. I also just replaced the texture on accident. All right, let's just leave that for now. We'll work on our impact and our ground stuff, and we'll go back and mess with that later if we really want to. Um I almost put That would have been crazy. .05, maybe. Again, we don't want our impact to be super long. It's going to go really quick. It's just going to be a flash, so we'll try .05. I might bump it up a bit. Um I'm not sure why this isn't showing up. .01, papa. Um maybe it's just cuz it's It's there. I'm just dumb. Eight maybe. That's really high though. Probably just move this out of the ground actually. Probably not that high. But something like that, I guess. Let's
>
> `[4:15]` see. We're going to shrink this over time. Just And I might flip this and shrink another one. It's way too short. Probably just keep adding textures to make that look better. And I think I'm going to find a super sharp one. Maybe not this. I want I want it to be a little 3D. So I'm going to take one of these and go glossy perpendicular. Now I'm going to submit a few of them. 180 Bump this up just so I can see it. I might make these ones go out instead. Like that. A bit longer lifetime. Just as I go, I'm going to try and keep the Z offset a little higher so we don't get clipping. I'm going to darken this one up a bit just so we get some contrast in there. I'm going to make it too dark, but
>
> `[5:19]` you want to be able to notice it. I'm going to get a glow impact in here. So I know I got Yeah. I stole some new textures this morning. Maybe lifetime of one. We don't want it to be too high. We're going to keep the size constant. And we'll just transparency fade the whole thing out. This is a super tiny texture so we might have to keep bumping this up until it works. Like that maybe. I'm not even sure. You won't really be able to notice if the glow works until we add more debris and stuff anyway, so I don't know if it matters all that much right now. We'll add a bit of a rainbow in here. We're going to keep this a lot lower. If you add a rainbow to like a colored elemental effect, you don't really want it to stick out super much. If you're doing like light magic or something, you want it a bit more, but sometimes it's just nice to throw in anyways. I think I'm going to make these flares die a lot quicker.
>
> `[6:21]` I want it to kind of match the lightning here, not the actual debris that we're going to add. So, that flare sticks out way too much. We're going to do like that. I don't even know if I like that one. I might also add a much quicker glow. Just like a flash of light. Yeah, there we go, like that. And I don't know, is that too big? Let's say we up the lifetime just to see. It's probably fine. Maybe a bit more. Oh, no, that's way too much. Unless we fade it out. Yeah, that works. That works pretty well. That's too slow now. I'm going to get rid of this for now, just cuz we don't have specs yet. So, there's really no reason to try and put a glow over it. I'm not really liking this one we have here, the little 3D effect I did. Maybe I'll just speed it
>
> `[7:21]` up. I feel like it's sticking out a lot more than I want it to. There we go, that's better. It was a lagging behind a bit, and it looked really dumb. I think I'll try and find some ground stuff now. Uh, we're going to call that flare. Add another one for our ground since the flare was slightly elevated. Since it's ground effects, we're going to do velocity perpendicular. And I'll just try and find a decent one. This one might work pretty well. I usually like this texture. We do need it to grow over time. I'll probably do this actually and use this instead. Like 15, maybe? It's not lasting long enough. And 10 brightness might not be enough to cover the whole thing. Oh, now it's too slow. There we go. Kind of just want a little ring to fly out. I don't know why it's sometimes not
>
> `[8:22]` showing up. Maybe it's just clipping a bit. I'll move it slightly up. Roblox also just doesn't work sometimes, so could be anything. This texture is weird. I feel like it looks like it grows faster at the end than it does at the start. So, it's like it's giving a little one, two effect. I'll probably make it shorter. That's way too short. Or just make it smaller then. Yeah, like that's fine actually. I kind of like that. We are going to script this later, but I will add it now. I'm going to try and add some of my specs on longer lasting lightning just so we can see how it looks. Okay, so if you have VFX forgers and we're plugging you can do what I'm going to do. If not, don't worry about it cuz like I said, we'll be scripting it. So, at the end it won't matter. We'll probably emit it for like, I don't even know, 2 seconds. We're going to want our lifetime to be short cuz this is going to be a lightning.
>
> `[9:24]` The main thing with the lightning is you want some slow ones and then you want some that go still like super quick and flash around. So, that's fine. Uh five. Want this to stick out a bit, I guess. And now that I have a duration, I'll need my repeat time to be higher than that. Like this might be nice. We want more circular textures for the ground, and I feel like 2 seconds is way too long. We might also just script it so the rate fades down to zero over time. That might work a little bit better. We're going to change this to disk, so it's actually a circle. I see offset is not high enough at all. I don't want to crank it too much, but like it looks weird clipping through ground like that. Probably just find a different texture, actually. Or we could just lower that >> [laughter] >> and add more. I don't know why I left it at 20. That was probably the issue. Probably randomize this just slightly, not too much.
>
> `[10:24]` But I'm going to go in now and add a much quicker one. And then probably another one that's a lot slower. So I'll make my lifetime like one and crank my rate up. And I don't know if this texture is very great. I'll probably set the rate slightly down as well. This texture might work. No. Like I said, these realistic textures aren't very good. Maybe this? Let's get rid of or I'm going to flip it so it's like arcing this way on the ground. And I think that's upside down. Let's see. I can barely even see it cuz it's so quick. Oh, yeah, that's So see, it looks like it arcs across the ground now, which is a lot better. I like the world up. Which it's not a huge deal, actually, but it does look slightly better. And I'm realizing 1 second is still pretty long. So I'll bump it down just slightly.
>
> `[11:25]` 0.5, maybe. I'll probably add some dust and longer lasting specs now cuz we got the lightning on the ground, which is the main thing I wanted, but now it's looking a bit empty. So, let's see. I always like realistic smoke textures. Just works a bit better. Uh that lifetime is horrible. We're going to turn off our duration. Zero. I don't know why that wasn't working. Count, uh like five maybe. I don't even know. Why is it Oh, yeah, cuz my thing was off. I don't remember what I wanted at now. Do like 0.5 to 1. Just try that. Oh, that's all right. This texture is not good though, so we're going to get rid of it. It's also really bright, which is probably most of the problem. We'll do face camera. Set the Z offset to a four maybe. I don't even know. Doesn't have to be that high, but we want it a bit higher than we have it. Probably make it grow
>
> `[12:27]` like that. I don't know, that looks dumb. We'll start it off lower, I guess. Like that works. There we go. Doesn't stick out that much, but you can see it pretty well. We'll make some darker ones in there. With lightning, it's usually nice to have dark smoke for the most part. Probably bump this up slightly and make it a little bit bigger as well. And I changed my mind. I don't like that. I might just make this one black, too. And then make it a lot more transparent cuz this one is much more opaque. I don't know how much smoke we really need. Could add some more white in there though. We might have to decrease the rate a lot. We'll set light emission up so you can actually see it. Put our mid count down. And then turn that way down. I I feel like these are lagging behind.
>
> `[13:28]` So, I might go and give it some more initial size. There we go. I just want it to be a bit bigger at the start. It always adds a little bit of impact to your effect if you just make stuff flash in out of nowhere. If you're doing like an aura or something where it's constantly stationary and it's always on, you want fades on everything. But, a lot of normal VFX you really don't have to fade in cuz it gives impact and it's really easy. I'll make our glow stay for a little bit longer, as well. Cuz I feel like it's hard to see now. I might speed this up, too. Where is it? Like 0.3. It might be a bit Hey. It's fine. 0.15 might be overdoing it. Yeah. We'll stick with 0.3 for now.
>
> `[14:30]` Uh no, that's too slow, actually. 0.4 is good. We'll stay with that. And I'll probably add some like ground cracks. Now that I think about it, I don't know why I didn't do it in the first place. We're going to make it last a lot longer. Like that. I'll make it stop growing at the end-ish. Like that's good. You don't really want ground to grow over time, but you definitely want it to start growing. You can't really do Z offset with things that are flat on the ground cuz that'll start clipping through the ground, no matter how small the Z offset is. Which makes it a little bit annoying to try and make stuff, but just one of the fun things we get to deal with. Make it a lot more transparent, like that. I'll probably to make it darker. And that's a bit too dark. I'm trying not to go too crazy with this like I normally do cuz this is actually for a
>
> `[15:31]` game this time. In In fact, this video can't even be posted until the update's out. So, I'm recording this like late April. I'm not sure when this will be released. But, we are [snorts] going to script some stuff in later to add some more effects. I might make my impact slightly bigger. I feel like it's getting covered up now. Oh, that's a bit too big. This might look stupid. Sometimes it looks nice on effects to add a little sun ray that like rotates around. I'm going to do negative Z offset. I don't want to see it in the center. I want to see the edges. As I think about it, it looks a bit weird. 0.4 maybe? That might be really long. Maybe it will just face camera. Uh that's randomized. We'll rotate it a bit. We're going to squash it cuz it's real wide. There we go. I'm going to change my rotation window because I don't want any to show through the ground or to spawn under there. So, we could do like Oh, brother. I don't even know.
>
> `[16:33]` Negative 120 to 45 maybe? This will hopefully spawn it above the ground. 90? Yeah, like that. It's too bright now, though. But, we might speed it up just slightly. Oh, brother. It's not that noticeable, but it looks kind of nice. This texture's kind of cool. We might throw this in here. Where's That's not That's my ground impact. Let's see. We're definitely going to have to fade it. That brightness is ruining our texture. Okay, let's do transparency fade. We'll probably speed this one up. I might just make this an impact. Yeah, like that. Maybe I'll ch- get rid of the little sharp grow in the center. We'll just do this. I sped too quick now. 0.2 too slow. 1 too quick. Okay, wide. We are going to make it
>
> `[17:34]` grow more at the start. I'll probably start a bit bigger, too. And I'mma add my glow back in now. Actually, I'll add tiny bit more specs first. Just because. I don't know if I want the like super fine spec textures or if I'm just going to do like dots. We'll play with it and see, though. This should last a lot longer. Probably grow it. Oh, brother. That's like that. Lower the count. I don't really need five. It's kind of overdoing it. Now it's too small, I feel like. Eighteen's probably way too high. Yeah. It's actually not that horrible. I feel like it's lagging behind, though. I'll just speed it up. And we could always
>
> `[18:35]` mess with this. Make it start a bit bigger. Now we're going to add some like real long-lasting ones. We want these ones to be like tiny. Tiny tiny. No transparency, no light emission. It should slightly glow, but we want it to stay like a darker blue. If it glows too much, that color starts to get messed up. 15? 15 might be really high. Oh, that's not high enough. 60 100, maybe? Throw a dragon there. We'll make them fly out. We'll mess with the size first so it doesn't look dumb actually. Pop like that. Maybe. This texture is not going to work for that kind of size graph. We'll size this up. Maybe just a little bit.
>
> `[19:36]` Oh, that's another issue. They were all ending at the same time so it looked weird. Probably up the count. We'll add another one. Maybe you don't even need stars. We can find like a uh That one's pretty nice. I'll make this one last a lot longer. Just to make a couple of these. I might make this flash a lot more too. Pop pop pop. Might be too quick. I might do blue to black color gradient. That might look stupid though. That definitely looks stupid. Could do different shades of blue though. Like this. I don't know if I want it to get lighter though. I might go darker. Let's try this. I'm going to mess with this a bit. Probably won't work on the
>
> `[20:36]` lightning just cuz of how quick it is. Maybe we'll just throw it at the end here. It's not really doing much. I don't use color gradients all that often. This is lasting way too long. 27 maybe. I'll probably also go back and make this change quick the whole time. Cuz it's a lot slower at the start than it is at the end which doesn't make sense. So we'll just add another bump in there. We use size envelope, too. Bop bop bop. Let's see if we have any good lightning specs. The answer is no pretty much 99% of the time, but let's see. We could add these. Uh we're not going to do a size
>
> `[21:36]` fade there. This is a way too small. 1.3.6 maybe? It's lasting a bit too long and I probably want more of them. Nope. The glow might also be a bit much. I don't like this. Can we add some of this back? Nah. I might add this on the ground, though. Where was it? Where was it? This. No, I don't like that there, either. It's just not a great texture. Okay, we're going to add our glow back in. So, we'll make this last like 0.8 cuz our longest specs are like 1 1.2. 25 maybe? We're going to pull it forward a lot. Just like you don't want to pull it too forward cuz then when somebody's actually in it, you don't really see it. It's looking a little like rainbowy in
>
> `[22:36]` the center. I'm not sure if that's the texture I'm using or if um my brightness is really high. We're going to change this instead for transparency. Make it last a bit longer. That's a bit too long. All right, I think I liked it where it was. I might try and find a like ground crack. Not like a whole ring, but like some like this. And we're going to zero that out and make it last. >> [snorts] >> Uh, actually I don't know if it needs to last longer. I feel like these are also lagging behind now. So, I might just make them less visible and maybe slightly faster. That's better. They were sticking out like crazy. Probably also add some slower lightning now. This might look dumb when it's slowed down. We're going to set our rate like
>
> `[23:36]` way low. Like probably just one .5. Maybe that has to be a bit higher. You're running into a If your rate's lower than your like emit duration, it just won't play at all. So, that's something we got to keep in mind. Uh, I might up the rate more actually. I'll probably not make these stick out of ground. They're just some slower lightning. Which I kind of want. That might be too slow though. .4? Did I Oh, I meant to do face world up. And we'll get rid of the rotation. It's sticking out a bit too much now. I might just have to make it smaller. I might add a slower impact.
>
> `[24:36]` Cuz I feel like our impact's much quicker compared to the effect. This maybe. We'll do .2 and now we're going to fade down instead. It's already on down. That's good. That's good. We want it to rotate as it falls inward. Uh, we don't want it to clip through the ground. Size it up. Just a smidge. I'll make it less visible. Think that might be fine for now. We could do a bit more smoke, I think, cuz it's kind of getting covered up now. Like this, we could make less transparent now cuz we have more stuff. Yeah. And then I think we're going to emit some outward. So, we're going to go perpendicular 180 here. Set it to right, I think. Is that out?
>
> `[25:38]` Up. We'll put this under our ground. Just so it's there. We're going to need to emit this quick. Okay. Like 150 probably. We'll drag it up. That's too low. Or too high. Like that. Then we're going to drag this transparency way up. It's still a bit too slow, I feel like. So, we might up the drag instead. Like that. Let's see. I'm now going to make, I think, a little rock model. So, we can like emit these out as like debris. So, we're going to add, I think I'll just do like a simple trail and then some lightning on it. We don't want this to be too big. Which one for radius might be way too big. That's not what I want.
>
> `[26:41]` We add this back like two. Zero that. Face camera. Blah, blah, attachments. Go down at the end. Now we'll have to find a texture. Lightning texture might end up looking dumb. We could just thin it out though. Oh, we'll scale these inward with control. That's fine. Okay, lifetime we want that to be way down. Yep. Now we'll just add some lightning which I might just copy from this. Cuz it's going to end up doing the same thing. I guess we didn't add that many. Oops. Paste it into it with control shift V. Not control V. Uh, it's real big.
>
> `[27:43]` Bang like that. We don't need the Z offset that high. Yeah, that's probably good. We don't need anything crazy. All right, let's
>
> **[27:51] Scripting**
>
> `[27:51]` code this now. This will end up playing for everybody so we'll probably set up with the remote event instead of one of that. So I'll talk about that a bit later, but just going to throw a remote event in replicated storage and then a script in server script service. Now we want to This isn't actually how it's going to work in the game I'm making this for, but we're just going to code it so that when I left click it'll play where I click. So we'll go and we'll get these user input service. We're going to get the player. Which they I actually does most of this for us. Module I'm not doing a module script. I'm not entirely sure if the user input service does much with the mouse. Enum.mouse
>
> `[28:53]` quick I'm not even sure. It might just be Hold up. Oh, yeah. It's that. So, mouse. up button one I think button one's left click. Yeah. We're doing button one up and not button one down. It doesn't really matter. Button one up is if you release the mouse, it'll go. Button one down is just the second you click it, it'll go. So, this is mostly for like UI, I think. You want it to delay until they actually release the mouse and not click it just cuz it works a bit better. But, that'll work. Um Wait, why did I do that? That doesn't need to be in the function. I'm not even sure we need this. And now we're going to do Actually, I'm
>
> `[29:54]` going to First of all, we need these in here. All right, in our scripts. Or I'll just put them in replicated storage, actually. Geez, I'm losing it today. I'll call that VFX, actually. Doesn't matter. equals replicated storage Nope. We're close. effects.lightning See, this is already doing most of the work for us. Actually, I think this is I think I want this in my
>
> `[30:55]` event cuz we want it to run in this Where the hell did it go? We want to run in this cuz then it'll run on the server. If we run VFX in a local script, it's just going to end up Oh my god, I've been writing in the If we put it in the local script, it's only going to show for the player that does it, which we don't want. So, actually, copy this whole thing. We don't really need this, I think. Let's just event fire server. Then we're going to have to pass stuff into it. So, your player's always your first argument. Then yes, your mouse hit position. And I'm not sure if we need anything else, actually. Oh, why did I do that? Oh, oh, oh, okay. That's fine. Now, uh uh I think it's functions. I don't really know how events work that well, to be honest.
>
> `[32:00]` Well, first, let's do what I do know. Okay, the storage dot lightning. event dot Wait, did I fire server? So, yes, we want on server event. Wait, that's wrong. Connect function. Okay, so now we're going to click. It's going to fire this event. It's going to pass these arguments through. This will detect when it gets fired. And we have our argument which is mouse. I think that's the mouse position. That's really all we need. We will do game replicated storage lightning VFX
>
> `[33:00]` lightning clone it, set the parent to the workspace position of the mouse. Uh we want debris service. Oh. Debris. Essentially what debris service does is it deletes the part after a delay. If I put a delay in the script and then delete it, if the script belongs to a player and they leave the game, it won't finish the script. So, it might not get deleted. Debris service is just its entirely own thing. So, we can delete parts without having to worry about players. So, we're going to do Our longest spec was like 1.2. So, I'll probably do like 1.5. Debris add item and then lightning. Lightning is your first argument. That's your part. And your second argument is your time. So, now after that timer, it'll get deleted. I think this is the mouse. Blah blah blah four. Okay. Now, we're going to play everything. For
>
> `[34:00]` do IV and lightning get What's the difference between I pairs and pairs? I don't even know. We're just going to do this one. Lightning get descendants do if I is your index. So, it'll just loop through on the first particle it's a one, the second one's two, so on and so forth. V is your actual particle. So, we'll do if V is a particle emitter then V emit V boop get attribute Emit count. Oh, brother. Actually, no, cuz some of them don't emit. Some of them have zero. So, what we're actually going to do is if the get attribute emit count is greater than one or greater than zero, then we'll play it. Else, we will enable it, then wait until it's done,
>
> `[35:02]` which is our emit duration attribute that we had earlier. Connect the function, turn it off. I'm afraid this is going to put it slightly under the ground, so we're actually going to do vector three. This is just our like world position. So, we're going to set that to like slightly up, not even that high. Just going to bump it up on the Y axis. Okay, so that should play the effect. Let's just test it, actually. Um, nope. Add on instance and vector three. Okay, let's pass the mouse through by itself. Now, we're going to mouse.hit. >> [snorts] >> Maybe that'll work. I don't even know.
>
> `[36:05]` Hit is not a valid member. Yep. >> We have to make a new CFrame and then give it the value we passed through. So, that works. We also need a task weight, I just realized, cuz we're creating it then instantly playing it, which doesn't emit all the particles sometimes. I think. I'm not sure why they aren't playing. Okay, they're getting passed through, they just aren't emitting. We might just need a It's probably not the task weight. Maybe
>
> `[37:05]` it's just upside down. Oh, no, the task weight was too low. Bah! All right, that works. So, now we can script our um debris. So, now let's go and bump. No, we're not going to do any of that. Let's add our debris now. So, we're going to do actually just to keep it consistent. Local debris equals replicated right in .lightning .lightning debris clone No, not clone. We're just going to set to the park cuz we want more than one. So, we're not going to clone it. Not quite yet. Now, we're going to do I might just set up variables just in case any of you were copying with me, it would probably make more sense as well.
>
> `[38:08]` Debris amount equals We'll start with five. Local free lifetime I don't even know if we need Whatever, we'll put the lifetime just so it's easy. First of all, we'll sure this is can collide and anchored. We want it to collide with the ground. We don't want it to stick. So, that's good. We're going to do for I equals equals one comma debris mount. That's going to go from one to your mount. So, technically your mount is Let's see. That'd be one one and two and three and four. Then Yeah, never mind. I thought it wasn't going to get the last one. do debris clone sure Let's see. It's already done most of it. Okay, we're going to get rid of this.
>
> `[39:09]` CFrame equals We'll just set it to the lightning CFrame. And then Let's see. Add debris. Good. Now, we are going to actually make it fly. So, we're going to do debris clone. Oh, brother. Where'd it go? Impulse. Apply impulse. Now, it's going to take a vector three. So, we're going to do vector three new. This will be the mount X Y and Z that we fling it. So, we're going to do for X. We want it to be random. Math Oh, brother. What am I doing? Math random. I'm not sure what I want it to be just quite yet. I'm not even sure these are completely random numbers. I've only done this like once or twice. So, whatever. We'll just do that for now. We're going to have to mess with it later. But, that's just going to fling it. So, that'll do that. All right. V in
>
> `[40:13]` Where is debris Now we're just going to enable all the particles doing the same thing we did earlier. Okay, so that should spawn our debris. Let's just test it before I mess with more stuff. Pop. Uh I mean, they're all spawning, but they're not moving. Maybe we won't make them hit the ground. I'm afraid they're hitting each other and that's messing with it. The impulse could also be way too low. Yeah, the impulse is just too low. All right, I was wrong. It wasn't impulse. We're going to do an assembly linear velocity, which is I think most
>
> `[41:15]` of the same thing. I don't know all that well how they're different. That's just the initial velocity that your part will spawn in with. So we're going to do that. We're going to duplicate it. Set the network owner to the player, just so it doesn't lag behind. And then we'll do the assembly linear velocity. And now hopefully hopefully hopefully hopefully Yep. If we open the workspace, we'll see it all gets deleted. So now I'm going to randomize these a bit cuz it's all the same. So we're going to do clone size equals vector. Okay. Vector 3 new We don't want it [snorts] that big. Our trail's one wide. So we need at least 0.5. So we're going to do math.random
>
> `[42:15]` .75 maybe. It's like 1.5 in all directions. Let's try that. Uh I don't know why that didn't Oh. clone equals And now we're going to set to smooth plastic just because Okay, well. It helps if I actually change the material. We're going to set it to smooth plastic just so it looks a little bit better. Oops. Wasn't sure how to word that. And now [snorts] it should work maybe. Oh, we're also going to randomize the rotation. clone.orientation I think is Yeah. new math.random Okay. Okay, that should randomize the rotation. Hopefully it'll
>
> `[43:15]` >> [sighs] >> look better now. Some of them look like invisible. Are they just way too small? All right, hold up. I also want to lower this to like 20 and make it go further outward. Cuz I feel like it's going really high and not to the side, which we want. So, we're going to change this. Let's do like .5 to 2.5. Let's try that. There we go. That doesn't look as stupid. Ah. And I also want to set the color to our base plate. Yeah, let's go with this. Color or
>
> `[44:16]` Bam. So now it should match the color of our base plate. Yep, they're going really far out. Let's cut all these down. It's better. Our X and Z are good, but now it's going really slow down. Here we go, 50 to 70, that's fine. I think that's going to be it for
>
> **[45:07] Outro**
>
> `[45:07]` today's video. I don't really have anything else to go over. If you have any questions or suggestions for me, make sure to leave a comment, but that's all I have today. So, have a good day.
