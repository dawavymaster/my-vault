---
title: Tutorial
tags: [game, tutorial, onboarding, u321, u322]
date: 2026-10-22
---
# Tutorial (update 321, Joker rebuild 322t, Batcave spawn 322u)

The owner asked for this on 2026-10-21: "add a tutorial for players. Something that places them in the training grounds, and tells them punch 5 times, use moves, do a combo, parry an attack, dash, and then finally use an ultimate. And then once done, the player is sent back to the lobby, then we have an outlined arrow pointing at PLAY button."

Rebuild request, same day: "improve the tutorial make it really interactive and likeable, like a new player joins for the first time and wants to play. Make the dummy an actual AI that has the Joker character on. dont give it a health bar, make it just ony dummy and make it do all the things contextually".

After the owner's test, 2026-10-22: "spawn the player in the batcave instead of in the hall of justice, and then once done with tut, tell the player to go to the lobby and then add a text above the arrow saying "JUMP RIGHT IN!"".

The [Training Grounds](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Training%20Grounds.md) map is being turned into the Batcave. The tutorial code only reads `workspace.TrainingGrounds.Anchors` by name: `Spawn`, `Joker` (falls back to `Dummy2`, then `Dummy1`) and `ExitPortal`. It also needs the `MapOffset` attribute on `TrainingGrounds`. The `Joker` anchor (added 322t, `KeepOnRebuild=true`) is Joker's home spot, about 16 studs in front of `Spawn`.

## What a new player sees
1. **Start**
   - **First-time players spawn in the Batcave (322u):** UniverseRounds still places the first character at `LobbySpawn`. As soon as it has (`InLobby` set) and the saved profile says `TutorialDone321` is false, `spawnWatch` moves the character to `Anchors.Spawn` and spawns Joker. This happens while LoadingScreen310 still covers the screen and holds the character still until the ground under it is loaded, so the player never sees the Hall of Justice. The lobby menu stays hidden because `Tutorial321` is already true.
   - **The welcome waits** for the client's `Ready` (sent once the loading screen is gone), or `HoldMax` (60 s) at the latest.
   - **Fallback:** if the profile loads later than 12 s, the player starts from the lobby with a teleport after `Ready`, as in 321.
   - **Who counts as done:** any player with `RoundsPlayed` or `TotalEarned` above 0 is treated as done. These players spawn in the lobby as before.
   - **Lobby TrainingPortal arch** (Hall of Legends, trigger `TutorialPortalTrigger321`): a player without `TutorialDone321` gets the tutorial. A player who has finished it gets **FREE TRAINING** (322d, see below).
2. **Welcome:** the player lands at `Spawn` facing Joker. A 3.6 s camera move eases onto Joker's face while he says "Welcome to the Batcave, rookie. Let's see what you've got." and laughs. Any key, click or tap skips it.
3. **Steps:** the objective card sits at the top middle. It has the step title, a short line, big live key chips (`Keybinds310` `K.display`; touch players see ATTACK / BLOCK / DASH / ULT / MOVE 1-4), a progress bar and six progress dots.
   - Every step opens with a Joker line in a small speech bubble over his head.
   - A finished step gets a stinger: tick sound, tick pop, a confetti burst from the tick and a white flash on the card. Joker reacts too.
   - **Stuck for 8 s:** the key chips pulse and Joker heckles ("Tick tock, rookie! The key's right there!").
   - **SKIP TUTORIAL** is always available. **SKIP STEP** appears after 60 s on one step.
4. **Finish (322u: the player walks out):**
   - Joker flourishes, claps twice and says "Bravo! Take a bow, rookie. You've earned it!". `TutorialDone321` is saved.
   - The TUTORIAL COMPLETE banner plays on its own for 4.5 s (confetti and sound, subtitle "HEAD THROUGH THE PORTAL TO THE LOBBY"). Then the card slides back in as **GO TO THE LOBBY**.
   - A sparkly lime-to-cyan trail (a Beam) runs from the player's feet to the exit portal `TrainingGrounds.TutorialExit321`, under a bobbing LOBBY marker.
   - Joker waves them off every 9 s or so with a goodbye line.
   - **Walking through the portal** sends the player to `LobbySpawn`. **TAKE ME THERE** appears on the card after 45 s (`LobbyButtonAfter`). Leaving the zone also sends them. Nobody is stranded.
   - In the lobby, the white diagonal PLAY arrow (`ArrowImage`) points at the PLAY hex in the dock (`UniverseMenu.LobbyHUD171.Navigation.NavPlay`). Above it, **JUMP RIGHT IN!** (`ArrowText`, Montserrat ExtraBold Italic, white with a dark outline) rides the arrow's poke and is pushed up off any `Nav*` dock hex. Both hide when PLAY is pressed or after 20 s.
   - SKIP TUTORIAL also saves the flag, sends the player to the lobby at once and shows the arrow.

## Joker, step by step
| Step | What Joker does | How the step is detected (server only) |
|---|---|---|
| Punch 5 times | Loose stance, faces you, flinches on every hit (combat hit-stun), quips ("Hee hee! You punch like a pillow fight!") and sometimes laughs. Walks back to his spot after knockback. | Joker loses health, his `LastAttacker` is the player, and the player's `Punch191At` is under 0.9 s old (one count per punch) |
| Use your moves | **Colour key (322c, owner: "blue means ranged, red means close up, and green means you press and hold to aim"):** the card shows three chips, BLUE RANGED / RED CLOSE UP / GREEN HOLD TO AIM. The colours are the real cards' (`#3E84EC`, `#E0362B`, `#40B852`, from Blender/UI220/cards221.py; kinds from `AbilityKind192`). A colour the hero doesn't have is dimmed. On phones the legend replaces the MOVE 1-4 chips, so the card doesn't grow; on desktop the card grows by 34 px. The real ability cards get a pulsing outline in their own colour, laid over them as a child frame (the HUD art, fonts and sizes are untouched), when the step opens and when the player is stuck. Joker: "Blue hits far, red up close. Green? Hold to aim!". He also takes each move: a yank (`PulledUntil`) gets "Hey! Who said you could yank me around?", a launch or slam (`KnockdownUntil`) gets "Wheee!...", any other move a generic quip. Walks home after. | `CooldownArachnid` / `CooldownTornado` / `CooldownPull` / `CooldownAerial` (X C V G) rises. Each cooldown is then cut to 1 s, 0.6 s after the cast |
| Do a combo | Squares up and counts out loud ("ONE!" ... "FOUR!"). The finisher knocks him down for 1.1 s: "KA-BOOM! Now that's what I call a punchline!". A dropped chain gets "Too slow!". | `M1ChainCount099` reaches 5, or 5 punch hits each at most 1.2 s apart |
| Parry an attack | **His** attack. He walks up to you, says "Here it comes... steady... steady...", plays a slow crowbar wind-up (his `JokerMelee4` clip slowed so its contact lands on the ring meet), the client plays a sting, tints him red and closes rings on him. Then he swings through `Combat.Hit(joker, player, 4, true, "Melee")`. A parry gives a big gold "?!" bubble, then "Whoa! How did you even DO that?!". A miss deals 4 damage and a retry line (TOO EARLY / TOO LATE / FACE JOKER / DON'T ATTACK / STAY CLOSE). | Only `"Parried"` (or a hero `"Countered"`) passes |
| Dash | Hops 17 studs out of reach ("Too slow! Come and get me, slowpoke!") and lobs a slow (15 studs/s), harmless green gag every 4 s. It pops into sparkles on contact ("Ha ha! You should have dashed out of there!"). Walk up to him and he hops away again. | `Dash191Ready` or `CooldownZip` rises, `Dash191At` changes, or `SwingAnchor310` is set. Spider-Man and Batman (322u, new Swing310) swing from the air ahead and above, held on the dash key: the card says "Hold Q to swing, let go to fly." with the live key, the chip caption is HOLD TO SWING, and Joker says "Swing over here! Hold the key, then let go!" |
| Use your ULTIMATE | Walks home, clears his stun states and dares you. Takes the full cinematic, then "Ow, ow, ow... okay, that was spectacular!" as he gets up. | The server sets `UltimateReady` and `Tutorial321Ult`. The step completes when `UltimateService101`'s scene for the player deals damage or ends. Heroes without an ultimate skip the step ("No ultimate yet? Fine, we'll call it a draw!") |

### The fair parry
- A GUARD press anywhere from `ParryEarly` (0.45 s) before the rings meet to `ParryLate` (0.15 s) after makes Joker swing at that instant. The engine's own 0.18 s window (`Config.ParryWindow`) therefore always sees a fresh guard, and the real `Combat.Hit` path still decides.
- The client shows the window: the target ring turns green and the "!" becomes "NOW!".
- Each miss slows the next wind-up by 0.35 s (2.2 s up to 3.6 s) and widens the early side by 0.08 s (up to 0.75 s). After two misses Joker says "Let me slow it down for you, rookie."
- His swing has super armour: a stray punch can't cancel it (his stun is cleared just before the hit). If a move knocks him away mid wind-up, he restarts ("Hey, no fair!").
- Facing still matters (`Combat.Hit` only parries a guard that faces the swing). He walks up to you on the line between you, and the feedback says FACE JOKER WHEN YOU GUARD when that was the miss.

### Joker himself
- One Joker per trainee, built the way the arena bots are: `StarterCharacter` clone, `Combat.Register`, `AdminNPC155.Dress(c, "Joker")` (the UniverseRounds costume path), tag `CityTrainingAI` so every client animates him and plays his pose VFX. He lives in `workspace.TutorialJoker322` and is removed 1.5 s after his trainee finishes.
- **No bars or names:** `DisplayDistanceType` None, `HealthDisplayType` AlwaysOff, every BillboardGui stripped after dressing. `Presentation087` health plates only show for players who are `InMatch`, and trainees never are.
- **Never dies:** `MaxHealth` 1,000,000, refilled 1 s after the last hit and re-asserted every frame. If anything still kills him, he respawns at home 1.2 s later with "Ha! You can't get rid of me that easily!".
- **Never anchored** (the ultimate harness treats an anchored target as disabled).
- **Movement:** server-owned, `Humanoid:MoveTo` in a straight line. Short steps and hops keep facing you (back-pedal or strafe); long walks turn and walk. Stuck for 4 s, flung more than 70 studs or fallen 40 studs: he blinks home with a line.
- **Poses** come from his real clips:
  - `Punch4` for the parry swing. It animates as `JokerMelee4`, but it is not in his `m1.poses`, so VFXClient181 adds no slash in the middle of the slow wind-up.
  - `JokerZip089` (hop), `JokerTornado089` (gag throw), `JokerArachnid089` + `SupermanClap` (finale).
  - The goodbye wave: two frozen moments of `WalterHat117` swapped back and forth (a long duration keeps a sample still). There is no wave clip, and that hat-tip clip has no effects attached.
  - Stuns, knockdowns and hit-stun come from the normal combat attributes.
- **Laugh:** the first 1.5 s of his own voice clip `HeroVO_Joker_Hit` (`T.Laugh`), played on his head for the trainee only.
- **Lines:** all original, short and kid-friendly, in `T.Lines` (edit them there). Never the same line twice in a row.

## Free training (322d)
The owner asked on 2026-10-22: "make it so that the training grounds doesnt trigger the tutorial for players who have already done the tutorial. They should not see the joker, and new players should not see other players. The already completed players should have three wooden and bag dummies to attack in the training grounds."

- **The visit:** the lobby portal sends a finished player to `Anchors.Spawn`, facing the middle dummy. There is no tutorial card, no Joker and no steps.
  - A small FREE TRAINING card ("Train on the dummies · Portal back to the LOBBY") drops in at the top middle and leaves after 6 s.
  - Leaving: the exit portal `TutorialExit321` sends them to the lobby. So do leaving the zone, a respawn (it lands in the lobby), and joining a match or duel. There is no PLAY arrow afterwards.
- **Flags:** visitors carry `Training322=true` and also `Tutorial321=true`. To the rest of the game, `Tutorial321` already means "in the Training Grounds": the lobby menu, dock, PLAY and offers hide, and the combat HUD shows. Tutorial code tells a visit apart with `Training322`.
  - Membership `MatchId091="Training322"`: team `Visitor322`; the dummies are team `TrainingDummy322`. Visitors hit dummies, never trainees or each other.
  - `InMatch` stays false. They cannot ultimate (no `Tutorial321Ult`).
- **The dummies (323d, replacing 322d's wooden post-and-bag dummies):** three burlap scarecrow dummies.
  - The owner asked: "instead of these dummies, add a training dummy like this but with makeshift batman mask, one with makeshift joker makeup and hair, make another one with harley quinns hair and blue and red blush makeup. And then make it so that the harley quinn one is always in guard, and then the joker one punches every 2 seconds so that players can practice aprrying, and then the batman one where they can hit. The dummy will move back in the spot after the attack is done."
  - **Look (323e):** the owner called the part-built 323d dummies "TERRIBLE" and asked for real models that match the reference picture (`images-.png`), "super detailed and accurate", without breaking the Terms of Service.
    - Modelled in Blender: `RobloxGames/Blender/Scarecrow323` (`tex_src.py` makes the source textures, `build.py -- all` builds, bakes and exports, `render_more.py` renders close-ups).
    - Seven meshes in one FBX (`out/TrainingScarecrow323.fbx`): `TrainingScarecrow_Base` (round planked base, riveted metal band), `_Post` (round wooden post), `_Body` (A-line burlap tunic, ragged straw hem, seams, red target), `_Arm` (sleeve with straw tufts; the right arm is the same mesh turned), `_HeadClown` (white head, glossy domed black eyes, clean red painted smile, a crown of pointed green yarn tufts), `_HeadCowl` (black cloth cowl with two ears tied with twine, no symbol), `_HeadPigtails` (blonde yarn wig and pigtails, one tipped red and one tipped blue, red and blue blush).
    - Three baked 1024 PBR atlases. **Live ids (what the templates use)** are the copies the owner's Import 3D uploaded from the PNGs beside the FBX: Wood (Color 125027455024032, Normal 117121404154074, Roughness 119007905996041, Metalness 93682542787554), Cloth (138124156617413 / 77505873656310 / 107118202009993), Heads (135369319187609 / 95143221170534 / 72488867733297). The copies uploaded with the MCP `upload_image` tool (listed in `out/texture_ids.json`) load as images but stay white in a SurfaceAppearance, so nothing uses them. Next time, upload each map once only: either let Import 3D upload them (PNGs beside the FBX, no `upload_image`), or keep the PNGs out of the FBX folder. Only the importer's maps are known to render in a SurfaceAppearance.
    - v2 refinement pass (coordinator, same day): `v2/refine.py` runs on the v1 blend and keeps every v1 UV island, so only the Cloth colour map was re-uploaded (approved; v1 id 100472722401869 retired). Changes: one tall round wooden post from the base up into the tunic (no pipe or brackets; its UVs reuse the old post's wood); an A-line tunic with sloped, rounded shoulders and longer straw strands under the hem; the clown's hair is a crown of thick pointed tufts sweeping up and back over a yarn scalp; the target is clean red rings and a red bullseye; all three heads have glossy domed eyes, 1.5x the painted ones, with a white highlight dot. v1 files are kept as `v2/v1_*`.
    - ToS rules for this asset: no text, logos or symbols in any texture, a clean painted smile (no drips), neutral names on every asset and instance (never the hero names).
  - **Templates:** `ServerStorage.ScarecrowDummies323`: `Scarecrow_Cowl` (Batman kind), `Scarecrow_Clown` (Joker kind), `Scarecrow_Pigtails` (Harley kind), parts `Base`, `Post`, `Torso`, `LeftArm`, `RightArm` (each with a `Shoulder323` attachment) and `Head`, each with a SurfaceAppearance. Built by `RobloxGames/StudioBackups322/Build.ScarecrowMesh323.lua` once the FBX is imported (Import 3D, a Model `TrainingScarecrow323` in Workspace). `SSS.TrainingDummies322` maps kind to template (`TPL`) and still finds the old names, so the part-built 323d templates (builder `Build.ScarecrowDummies323.lua`, kept as `UltimateBackups.ScarecrowDummies323_parts`) still work.
  - **Batman** (spot 2, the middle): the cowl head (`Scarecrow_Cowl`). It is the punching dummy: it rocks on every hit and settles.
  - **Joker** (spot 3): the clown head (`Scarecrow_Clown`). It is the M1 / parry dummy (323e). The owner asked: "for the training dummy that you parry, dont add the ring system, make it have the roblox arms and throw regular m1 punches, make them normal speed."
    - White R6 arms (plain 1x2x1 Parts, built by `StudioBackups322/Build.ClownR6Arms323e.lua`; the straw-arm template is `UltimateBackups.Scarecrow_Clown_pre323e`). 323f standard R6 layout: the burlap mesh is `Tunic`; an invisible 2x2x1 `Torso` (character frame) holds `Right Shoulder` / `Left Shoulder` Motor6Ds (Part0 = Torso, standard C0 rotation; the 12-degree outward tilt that clears the A-line hem is in C1). The HumanoidRootPart stands 3 studs over the floor; the Humanoid is R6 with the state machine on (FallingDown, Ragdoll, Freefall, Jumping and the like disabled) and starts in Running, so `FloorMaterial` is real ground. 323g (Play test: still Air): an R6 Humanoid's floor check reaches HipHeight plus its legs below the root, and this rig has no legs, so HipHeight is 2.2 (root held at 3 by the AlignPosition). An invisible anchored `FloorPad323` (2 x 0.2 x 2, top flush with the deck, dummy collision group, outside the model so the floor ray doesn't skip it) sits under the root and is destroyed with the dummy. The model is tagged `CityTrainingAI`, so every client's `CityDirectionalAnimation` poses its arms like any NPC fighter.
    - 323e bug (Play test): shoulders on the root and a Humanoid with `EvaluateStateMachine=false` read as airborne (FloorMaterial Air), so the pipeline held the in-air pose (arms up and back) and never moved them. Also `TrainingBot` has no punch clips (`Motion.Sample` resolves `Punch1` to `TrainingBotMelee1`, which doesn't exist), so after each successful M1 the dummy renames `CombatPose` from `PunchN` to `GreenLanternMeleeN` (the basic jab / cross / overhand set; only the clip name changes, Hero stays `TrainingBot`). Edit check through the live RosterMotion: grounded idle = arms down and slightly forward; punch 1 right arm forward, punch 2 left arm forward.
    - It presses the game's own M1, `Combat.Action(dummy, "Punch")`: Hero `TrainingBot` takes the generic fist chain at the normal 0.37 s cadence. It targets the nearest visitor within 9 studs (`FreeParryRange`), turns to them and steps in up to 2.5 studs. It throws 5 punches, pauses 1.5 s and repeats, sliding back to its exact mark after every chain.
    - No rings, sting, red tint or tutorial PARRIED! / TOO EARLY / TOO LATE text. Block, parry, damage numbers and hit reactions are the game's normal ones; a parry stuns it like a player. Visitors are refilled below 40 HP (free training refills them too), so it can't KO anyone.
    - `FreeParryWindup` / `FreeParryEvery` in the config are no longer used. The tutorial's own Joker parry step keeps its rings.
  - **Harley** (spot 1): the pigtails head (`Scarecrow_Pigtails`). It is always in guard:
    - `Blocking` stays true and stun attributes are cleared the moment they appear.
    - It turns to face the nearest visitor, so hits register as blocked (the game's block FX).
    - Its arms hold a guard on the visitor's client.
  - **Arms:** Motor6Ds (`LeftArm323` / `RightArm323`) at each arm's `Shoulder323` attachment, animated client-side: Harley's guard, Joker's draw-back and punch, a flop on every hit and a slight idle sway. The mesh arms hang down, so they have their own poses (`e.hang` in `TutorialClient321`).
  - **Rig:** a Humanoid model with an invisible `HumanoidRootPart` at the torso, `Combat.Register`ed (Hero `TrainingBot`, `NoKOReward089`), with the state machine off.
  - **Holding position:** an AlignPosition and a soft AlignOrientation keep every dummy on its mark. Hits rock it, knockbacks slide it back, and if it is flung more than 12 studs it snaps home.
  - **Health:** never dies (1,000,000 HP, refilled 1.5 s after the last hit); a broken one is rebuilt. No bars.
  - **Kill switch:** attribute `Enabled=false` on `SSS.TrainingDummies322` means no dummies; free training still works.
  - **Spots:** `Anchors.TrainingDummy1..3` (`KeepOnRebuild`) at local (-24,3,32), (0,3,44), (24,3,32), facing the spawn balcony, in the order Harley / Batman / Joker (`T.FreeDummies`). They live in `workspace.TrainingDummies322`, are built when the first visitor arrives and removed 20 s after the last one leaves.

### Who sees and touches whom
Client side, in `SPS.TutorialClient321`, for each viewer:
- another player's character is hidden while the viewer is a trainee, or while that player is one (`Tutorial321` and not `Training322`);
- a Joker or a Joker gag is hidden unless it is the viewer's own;
- the wooden dummies are hidden unless the viewer is in free training.

"Hidden" means:
- `LocalTransparencyModifier` = 1 on every part and decal;
- effects off (trails, particles, beams, highlights, billboards, lights), sounds muted, no nameplate;
- their Swing310 ropes and SpiderWebs316 webs are hidden too.

Everything comes back the moment the rule stops applying (checked 4 times a second and on every attribute change).

Collisions use groups that `SSS.Tutorial321` registers at start:
- `Trainee322_1..8`: one trainee and their Joker touch each other and the map, nothing else.
- `Visitor322` and `TrainDummy322` touch each other and the map, never a trainee.
- `Ghost189` touches none of them.
- A ninth trainee at the same time shares a group (rare).

## Not a match
- **Combat targeting:** each trainee and their Joker share `MatchId091 = "Tutorial321:<UserId>"`, with teams `Trainee321` and `Dummy321`. Through `CombatAssist088.CanTarget`:
  - a trainee hits only their own Joker;
  - trainees never hit each other;
  - real players can never target a trainee.
- **No match systems:** because `InMatch` is false, nothing reaches quests (`QuestProgress`), score (`MatchScore310`), ultimate charge (`UltimateCharge172`), the KO feed, round rewards, arena bots or out-of-bounds checks. Joker also carries `NoKOReward089`.
- **Two trainees at once:** the second pair is set 12 studs to the side (`JokerSlotGap`), the third 12 studs to the other side.
- **Tutorial ultimate:** `UltimateService101` has its own `tutorial321(p)` check, used only by `TryActivate`. `playing()` and every real-match rule are unchanged.
  - A real-match ultimate pre-empts a running tutorial ultimate, so it never waits.
  - A tutorial scene ignores arena map changes.
- **Restored at the end:** the player's previous `UltimateReady` and `UltimateCharge172` values.
- **Robustness:**
  - **Death, reset or hero change:** the player respawns at Spawn with their progress kept.
  - **Leaving the game:** clean-up only.
  - **Joining a match or duel:** the tutorial ends without a teleport.
  - **Out of the zone for 2 s** (and not in a cinematic): the player is sent to the lobby.
  - **Skip during an ultimate:** it waits for the cinematic to end.
- **Lobby UI:** the lobby menu, dock, PLAY/vote overlay, offers and the round plate or KO feed are hidden while `Tutorial321` is true.
- **Lighting:** the tutorial no longer touches lighting (322t). The map's `BatcaveAmbience322` owns it.

## Files
| Where | What |
|---|---|
| `ServerScriptService.Tutorial321` | Server: start/skip, steps, detection, Joker's step behaviour (parry swing, dash hops and gags, heckles), portal trigger, exit |
| `ServerScriptService.TutorialJoker322` | Joker AI: spawn and dress, never-die, movement, facing, lines, poses, hop, gags, finale |
| `ServerScriptService.TrainingDummies322` | 323d: the three scarecrow dummies for free training (Batman hit, Joker parry punch, Harley guard; hold on mark, never die; kill switch `Enabled`) |
| `ServerStorage.ScarecrowDummies323` | 323e: the mesh dummy templates (built by `StudioBackups322/Build.ScarecrowMesh323.lua`) |
| `StarterPlayerScripts.TutorialClient321` | Client UI (Arcade310 kit, Montserrat only): card, dots, key chips, stingers, speech bubble and laugh, welcome camera, parry rings, complete banner, PLAY arrow, portal animation |
| `ReplicatedStorage.SpiderCombat.Tutorial321` | Shared config: step texts, **Joker lines (`Lines`)**, parry timings, Joker tunables, sounds, arrow image, `BuildPortals()` |
| `ServerStorage.TutorialDone321` (BindableEvent) | Saves the flag through `QuestEconomy` |
| `RS.Tutorial321Remote` | Client to server: `Ready`, `Skip`, `SkipStep`, `GoLobby` (rate-limited and validated; `GoLobby` only after the tutorial and `LobbyButtonAfter`). Server to client: `Started`, `Say`, `Idle`, `Tick`, `Parry`, `Complete`, `Finished`, `Notice` |

### Backups
- 322t: `ServerStorage.UltimateBackups` `Tutorial321_pre322t`, `TutorialClient321_pre322t`, `Tutorial321Module_pre322t` (the config). Full sources of the four 322t scripts: `RobloxGames/StudioBackups322/*.lua`.
- 322u: `Tutorial321_pre322u`, `TutorialClient321_pre322u`, `Tutorial321Module_pre322u`, `TutorialJoker322_pre322u`. The current sources are in the same StudioBackups322 files.
- 322c (colour legend): `Tutorial321_pre322c`, `TutorialClient321_pre322c`, `Tutorial321Module_pre322c`.
- 322d (free training, visibility, collision groups): `Tutorial321_pre322d`, `TutorialClient321_pre322d`, `Tutorial321Module_pre322d`, `TutorialJoker322_pre322d`. New: `ServerScriptService.TrainingDummies322`.
- 323d (scarecrow dummies): `TrainingDummies322_pre323d` (322d's wooden dummies), `TutorialClient321_pre323d`, `Tutorial321Module_pre323d`.
- 323e (mesh scarecrows, M1 clown): `TrainingDummies322_pre323e`, `TrainingDummies322_pre323f`, `TrainingDummies322_pre323g`, `Scarecrow_Clown_pre323e` (straw-arm clown template), `ScarecrowDummies323_parts` (the part-built 323d templates).
- 321 edits of other scripts (`*_pre321`): `UltimateService101`, `QuestEconomy` (profile flag), `CombatStyle172` (`ArenaVisible`), `UniverseMenu`, `MapVote208`, `Monetization310Client`, `InkedHUD220`.

### World objects
- **Lobby:** `UniverseLobby.TrainingPortal.TutorialPortal321` (the energy surface) and `TutorialPortalTrigger321`.
- **Training Grounds exit:** `TrainingGrounds.TutorialExit321` sits at `Anchors.ExitPortal` and has `KeepOnRebuild=true`.
  - During the tutorial it only shows a hint.
  - Otherwise it sends the player to the lobby.
- **Joker anchor:** `TrainingGrounds.Anchors.Joker` (`KeepOnRebuild=true`). The Batcave build should move it onto the training floor, about 16 studs in front of `Spawn`. `Dummy1..3` are no longer used except as fallbacks.
- **Runtime only:** `workspace.TutorialJoker322` (Jokers and gags), `workspace.TrainingDummies322` (the wooden dummies, while someone is in free training).
- **Dummy anchors:** `Anchors.TrainingDummy1..3` (`KeepOnRebuild=true`).

## Attributes
- **Player, replicated from the server:**
  - `Tutorial321`
  - `Tutorial321Step`, `Tutorial321Progress`, `Tutorial321Goal`, `Tutorial321Used`, `Tutorial321StepAt`, `Tutorial321Note`
  - `Tutorial321Ult`, which only the server sets
  - `TutorialDone321`
- **Joker:** `TutorialJoker322` (owner UserId), `ParryFrom321`, `ParryAt321`, `ParryEarly321` (during his wind-up).
- **Profile field:** `TutorialDone321` in `SmashUniverseProfiles_083`.

## Assets
- PLAY arrow: `rbxassetid://135549895563340` (Figma).
- Sounds:
  - tick `71587723216424` "UI reward" and complete `1836860398` APM "Winning Spirit" (free Creator Store audio);
  - sting `rbxasset://sounds/electronicpingshort.wav`, gag throw `swordlunge.wav`, gag pop `splat.wav` (all ship with the Roblox client);
  - laugh: first 1.5 s of `HeroVO_Joker_Hit` `90964377958801`.
- The six golden-hour sky faces from 321 are unused: Bk `82457967652092`, Dn `92990755659919`, Ft `89143144342959`, Lf `117639504891996`, Rt `89637254371354`, Up `87002079118634`.

## Not verified yet
- The 322t rebuild was play-tested end to end by the lead on 2026-10-22.
- 322u is not play-tested yet: the Batcave first spawn (needs a profile with `TutorialDone321` false), the walk-out trail and portal, TAKE ME THERE, the Joker wave, JUMP RIGHT IN! placement, and the swing prompt.
- 323d is not play-tested yet: the scarecrow dummies' behaviours (Joker punch and parry, Harley guard, Batman rock), the client arm animation, and the hold-on-mark physics.
- 323e (2026-10-22): the mesh templates are built and swapped in. Edit screenshots on the deck show all three facing the spawn balcony with faces to the front and arms hanging outward. The preview copies and the imported model were removed. Not checked in Play yet: the arm poses (guard, wind-up, punch), the hold-on-mark physics with the new masses, and Box collisions on the post.
- The owner's Studio profile has played rounds, so it will not auto-start. Test with the lobby portal.

Related: [Training Grounds](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Training%20Grounds.md), [Ultimates and cutscenes system](../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Q dash](Q%20dash.md), [Arena AI](Arena%20AI.md), [Data and persistence](../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md), [Menus and UI](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md)
