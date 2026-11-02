> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animation, VFX and Audio

How to animate characters, add effects and play sounds in Roblox so fights feel good without lag. Checked 2026-10-02.

Owner rules: **all fighters are R6**; swoosh on every punch/kick, subtle pop on hits and menu clicks; music is only the owner's track; nothing may lag (Design Rules).

## R6 vs R15
- **R6:** 6 parts (Head, Torso, 2 arms, 2 legs). Blocky, classic, easy to animate, matches anime fighting simulators. Our rule: every fighter is R6.
- **R15:** 15 parts, elbows/knees, smoother, supports layered clothing and most new catalog animations.
- R6 and R15 animations are not interchangeable. An R15 animation on an R6 rig does nothing.
- Force R6 for a game: Game Settings > Avatar > Avatar Type = R6 (or morph players into R6 fighter models, as we do with `Core.Morph`).
- Custom models (Blender, imported) need a proper R6 rig: six separate parts with the standard Motor6Ds. A single static mesh can't be animated - split it first (Blender or Studio's `/segment_mesh`).

## Animator and AnimationController
- Humanoid rigs: `Humanoid > Animator`. Non-humanoid rigs (pets, doors, bosses without Humanoid): `AnimationController > Animator`.
- **Load animations through the Animator**, never `Humanoid:LoadAnimation` (deprecated).
- **Replication:** animations played on the server, or by a player on their own character, replicate to everyone. That needs an `Animator` that exists on the server. Our bug: fighters without a server Animator slid around with no animation for other players. `CharacterPodiumEquip` now adds one.
- NPCs/enemies: play their animations on the server (or on every client locally). Without an Animate script or code playing walk/idle, NPCs "just move forward" stiffly - give them walk and idle animations tied to their movement speed.
- Load each animation once per rig and keep the track; don't call `LoadAnimation` every punch.

```lua
local function getTracks(rig: Model, ids: {[string]: string})
	local hum = rig:FindFirstChildOfClass("Humanoid")
	local animator = (hum or rig:FindFirstChildOfClass("AnimationController")):FindFirstChildOfClass("Animator")
	local tracks = {}
	for name, id in ids do
		local anim = Instance.new("Animation")
		anim.AnimationId = id
		tracks[name] = animator:LoadAnimation(anim)
	end
	return tracks
end

local tracks = getTracks(character, {Punch = "rbxassetid://123", Idle = "rbxassetid://456"})
tracks.Punch.Priority = Enum.AnimationPriority.Action
tracks.Punch:Play(0.05)             -- short fade-in for snappy attacks
tracks.Punch:AdjustSpeed(1.5)       -- match the real attack rate
```

## Priorities, weights, looping
- Priority order (low to high): `Core` < `Idle` < `Movement` < `Action` < `Action2` < `Action3` < `Action4`. Higher priority overrides lower on the same joints.
- Attacks: `Action` or higher, so the player's own avatar walk/idle animations never change how punches look (an owner request).
- `Looped` is saved in the animation asset; set it in the editor (or `track.Looped = true` in code).
- `Play(fadeTime, weight, speed)`; `AdjustWeight` blends two animations of the same priority.
- **Markers / events:** add keyframe markers ("Hit") in the editor and use `track:GetMarkerReachedSignal("Hit")` to deal damage, play the swoosh and spawn VFX at the exact frame.
- **Match animation speed to the attack rate.** Our audio didn't match punching speed until sound and animation were driven by the same timing. Attack rate is capped (about 1 punch/s, faster for fast fighters) so animations never glitch from spam clicking.
- Stop tracks you don't need (`track:Stop(0.1)`) and don't stack dozens of playing tracks.

## Animation ownership (common bug)
- An animation only plays in an experience if it's **owned by the experience's owner** (the same user, or the same group for group games) or by Roblox. Otherwise it silently fails ("failed to load animation" in output, the rig stands still) - in Studio it may even look fine for you but not for players.
- Moving the game to a group: re-upload/publish every animation **to the group**, then update the IDs.
- Free-model animations by other creators won't play in your game. Re-publish your own copy.
- Check Output and F9 after publishing for animation load errors.

## Making animations
- **Animation Editor** (built in): fine for simple punches, idles.
- **Moon Animator 2** (plugin, paid): best for polished fighting moves, camera work, easing curves, animating several rigs and effects together. Export to a KeyframeSequence and publish.
- **Blender:** for complex rigs or custom models. Export FBX with the armature; import with the 3D Importer as a rig, or animate in Blender and import the animation to the rig.
- **Feel:** anticipation (wind-up), fast strike, short hold, ease out. Big readable poses work best at phone size.
- **IK:** `IKControl` makes limbs reach or look at a target (head looking at enemies, feet on slopes). Nice-to-have, not needed for simulators.
- **Emotes:** players' own emotes work on R15; R6 games need custom emote animations.

## VFX building blocks
- **Attachments** are the anchor for almost every effect: put them on the fist, weapon tip or hit point.
- **ParticleEmitter:**
  - Bursts: `Rate = 0` and call `emitter:Emit(n)` on hit (5-20 particles).
  - Ambient: `Rate` 3-6 for decoration; turn off when far from the camera.
  - `FlipbookLayout` (2x2, 4x4, 8x8) plays a sprite sheet for animated sparks/smoke from one texture.
  - `LightEmission = 1` for glow; `LockedToPart` for auras that follow a character.
  - Parent emitters to an Attachment in a plain Part or MeshPart. Emitters in Unions have been unreliable for us; don't rely on them.
- **Beams:** between two Attachments; good for slashes, energy lines, the guide arrow. `TextureSpeed` scrolls the texture.
- **Trails:** follow a moving attachment pair; good for punch/kick and sword swings. Enable only during the swing.
- **Highlight:** outline/fill around a model. **Limit raised from 31 to 255** (Nov 2025), but each one is an extra draw and any visible one adds post-processing. Keep a budget (pets use an outline budget of 24) and use `DepthMode = Occluded` so outlines don't show through walls. Highlights outside Workspace still count.
- **SurfaceGui / BillboardGui:** health bars, name tags, damage numbers. `LightInfluence = 0` so they don't go dark, `MaxDistance` on Billboards, `PixelsPerStud` ~40 on SurfaceGuis. SurfaceGuis can look blank in a screenshot right after creation - capture again before assuming they're broken.

```lua
-- burst + pooled emitter on hit (emitter lives in an Attachment)
local function hitBurst(attachment: Attachment)
	local e = attachment:FindFirstChild("HitSparks") :: ParticleEmitter
	e:Emit(12)
end
```

## Juice (game feel)
- **Hit-stop:** pause both attacker and target animations for 0.04-0.08 s on a strong hit (`track:AdjustSpeed(0)` then back).
- **Camera shake:** small and short (0.1-0.2 s), only for the local player and only on big hits/boss slams. Offer it as a setting.
- **Damage numbers:** BillboardGui that pops (Back easing), floats up and fades in ~0.6 s. Use our number formatter, pool the guis, cap how many show at once.
- **Squash/pop:** UI buttons pop on press; rewards count up instead of jumping.
- **Colour flash** on the hit target (brief white/red highlight or color change).
- Do all of this on the **client**; the server only sends "hit happened".

```lua
-- simple local camera shake
local RunService = game:GetService("RunService")
local function shake(strength: number, duration: number)
	local cam = workspace.CurrentCamera
	local t = 0
	local conn
	conn = RunService.RenderStepped:Connect(function(dt)
		t += dt
		if t >= duration then conn:Disconnect() return end
		local f = strength * (1 - t / duration)
		cam.CFrame *= CFrame.new(math.random(-100, 100) / 100 * f, math.random(-100, 100) / 100 * f, 0)
	end)
end
```

## Audio: Sound vs the new Audio API (2026)
- **Legacy `Sound`** (with `SoundGroup`, `SoundEffect`): still works and is what most games and our current game use. Roblox has said it plans to deprecate it eventually (it may be renamed `LegacySound`); no shutdown date announced as of 2026-10-02.
- **New Audio API** (out of beta since Sept 2024): modular instances joined with `Wire`s:
  - `AudioPlayer` (plays an asset) -> `AudioEmitter` (3D position in the world) -> heard by an `AudioListener` (on the camera/character) -> `AudioDeviceOutput` (speakers).
  - For 2D/UI sound: `AudioPlayer` -> `AudioDeviceOutput` directly.
  - Effects in between: `AudioFader` (volume bus), `AudioEqualizer`, `AudioReverb`, `AudioCompressor`, `AudioPitchShifter`, `AudioEcho`, `AudioAnalyzer`.
  - Also handles voice chat (`AudioDeviceInput`).
  - `SoundService.CharacterSoundsUseNewApi` switches default character sounds to the new API.
- **Which to use:** new games can use the Audio API for buses and effects. Simple simulators are fine with `Sound` + `SoundGroup`. Don't mix both styles for the same job.

```lua
-- new Audio API: 2D UI sound
local player = Instance.new("AudioPlayer")
player.Asset = "rbxassetid://105421357826843"
player.Volume = 0.5
local out = Instance.new("AudioDeviceOutput")
local wire = Instance.new("Wire")
wire.SourceInstance = player
wire.TargetInstance = out
player.Parent, out.Parent, wire.Parent = script, script, script
player:Play()
```

## Mixing and volume
- Put sounds in `SoundGroup`s: Music, SFX, UI, Ambient. Settings menu sliders change the group volume, not each sound.
- Starting volumes: music 0.2-0.3, UI pops 0.3-0.5, hits 0.4-0.6, rewards 0.5-0.7. Test everything playing at once.
- The owner said the post-tutorial sound was "wayyy too loud" and the win sound too loud. Reward sounds should feel good, not hurt - check loudness against the rest.
- No sound on rebirth popup (owner rule).

```lua
local SoundService = game:GetService("SoundService")
local sfx = SoundService:WaitForChild("SFX") :: SoundGroup
local function play(id: string, volume: number?)
	local s = Instance.new("Sound")
	s.SoundId = id
	s.Volume = volume or 0.5
	s.PlaybackSpeed = 0.92 + math.random() * 0.16 -- pitch variation so repeats don't sound robotic
	s.SoundGroup = sfx
	s.Parent = SoundService
	s:Play()
	s.Ended:Once(function() s:Destroy() end)
end
```

## 3D vs 2D sound
- **2D (everywhere at the same volume):** parent the Sound to `SoundService` or a GUI, or play with `SoundService:PlayLocalSound(sound)`. Use for UI, rewards, music.
- **3D (positional):** parent to a Part or Attachment. Set `RollOffMaxDistance` (e.g. 60-100) and `RollOffMode = InverseTapered` so far fights aren't heard across the map.
- Your own punches: play locally for instant feedback; others hear them through the replicated move (our `MoveReplication`).

## Sound pooling
- Hits happen many times per second in a full server. Creating and destroying a Sound per hit is OK at low rates; for rapid sounds keep a few pre-made Sounds per id and rotate through them.
- Cap simultaneous identical sounds (if 10 swooshes play at once, play 3).
- Preload important sounds (`ContentProvider:PreloadAsync`) so the first punch isn't silent.

## Licensing, copyright and permissions
- **Only use audio you own or that's licensed for Roblox:** your own uploads, Roblox's own library (APM/Monstercat distributor tracks, free to use in Roblox), or tracks you have rights to. Never upload copyrighted songs, anime openings or ripped game sounds - takedowns and moderation strikes.
- Our music: **only** the owner's track `70838895186871`. Never pick music.
- **Audio privacy:** audio uploaded by someone else that isn't public won't play in your game. Assets must be owned by the experience owner (user or group) or explicitly shared with the experience in Creator Hub asset permissions. Same "who owns it" problem as animations.
- Moving a game to a group: re-check that every sound and animation is accessible to the group's experience.
- Videos for marketing use original or licensed music too (Thumbnails and Icons).

## Our sound IDs (+1 Anime Awakening)
- Level up `7151570575`, item pickup `90752223133261`, pet pop `105421357826843`, music `70838895186871`. Keep IDs in Asset IDs.

## Checklist
- [ ] All fighters/NPCs use the right rig type (R6 here); every rig has an Animator; NPCs have walk/idle animations.
- [ ] Every animation and sound ID owned by (or shared with) the experience owner; no load errors in F9 after publishing.
- [ ] Attacks are Action priority or higher; animation speed matches the real attack rate; markers sync hit, VFX and sound.
- [ ] Particle bursts use `Emit`; ambient Rate low; emitters off when far.
- [ ] Highlights counted and under budget; BillboardGuis have MaxDistance.
- [ ] All juice runs on the client; server only sends events.
- [ ] Sounds in SoundGroups with settings sliders; music only the owner's track; volumes checked together.
- [ ] 3D sounds have a sensible RollOffMaxDistance.
- [ ] Swoosh on every punch/kick, subtle pop on hits and clicks, pitch variation on repeats.

## Mistakes we've made / common mistakes
- Fighters without a server Animator slid around for other players.
- NPCs moved with no walk animation.
- Punch sound didn't match punch speed; fixed by driving both from the attack timing.
- Post-tutorial sound far too loud; win sound too loud. Mix sounds against each other, not alone.
- Player's own avatar animations changed how attacks looked - attacks need higher priority.
- A character's sword looked broken while walking: check every fighter's abilities, animations and SFX match who the character is.
- A Luffy model came in as one static mesh: couldn't be animated until split into six R6 parts.
- (Common) Animations owned by a different user/group silently fail in the live game; `Humanoid:LoadAnimation` used instead of Animator; loading a new track every punch (memory grows); highlights on every pet (used to vanish past 31); copyrighted music.

Related: [[Performance and Optimization]], [[Building and Lighting]], [[Scripting and Architecture]], [[Security and Anti-Exploit]], Lessons Learned, Claude Technical Notes.

## Sources
- [Using animations (docs)](https://create.roblox.com/docs/animation/using)
- [Lights, Camera, More Highlights! (DevForum, Nov 2025)](https://devforum.roblox.com/t/lights-camera-more-highlights/4061534)
- [Roblox Audio API exits beta (DevForum, Sept 2024)](https://devforum.roblox.com/t/roblox-audio-api-exits-beta-enhanced-sound-controls-now-available/3153454)
- [New Audio API beta announcement (DevForum)](https://devforum.roblox.com/t/new-audio-api-beta-elevate-sound-and-voice-in-your-experiences/2848873)
- [A simple guide to the Audio API (DevForum)](https://devforum.roblox.com/t/a-simple-guide-to-the-audio-api/3132049)
- [Sounds vs Audio (DevForum)](https://devforum.roblox.com/t/sounds-vs-audio/3636872)
- [SoundService API reference](https://robloxapi.github.io/ref/class/SoundService.html)
- [New texture generation tools, Segment Any Mesh (DevForum, Sept 2026)](https://devforum.roblox.com/t/introducing-new-texture-generation-tools-segment-any-mesh-and-image-previews/4890084)
