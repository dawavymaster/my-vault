---
title: "Track H: Roblox animation community technique harvest"
tags: [index, research, animation, roblox, community, track-h, claude-campaign]
date: 2026-10-25
status: research-complete-implementation-false
---

# Track H: Roblox animation community technique harvest

Wave 2 of the [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md). This track harvested practical technique from the Roblox animation community (about 140 DevForum threads, about 50 YouTube tutorial pages, Moon and Eclipse materials) and checked it against the official Roblox docs and staff announcements. It adds Roblox-specific playback contracts, a 21-pattern critique library, an R6 recipe catalog and a prompt pack. It builds on, and links rather than repeats, Tracks [A](../R6%20Combat%20Animation/INDEX.md) and [B](../Acting%20Locomotion%20Cinematic%20Motion/INDEX.md).

Nothing here changes the live game. All numbers are proposals until keyed, played at runtime and reviewed at normal speed.

**Key findings:**
- The official AnimationPriority page now states the **per-joint, weight-sum** blending rule, which closes Track A's open question ([12](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md)).
- **PoseEasingDirection In/Out are documented as backwards** from TweenService, and legacy **Cubic flips** between editor and runtime ([01](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md), [02](02%20Cubic%20versus%20CubicV2%20and%20the%20editor-runtime%20flip.md)).
- 2026 platform changes matter for an R6 game: the US 18+ DevEx rate requires R15, and AJU Phase 3 forces Motor6D → AnimationConstraint by the end of 2026 ([43](43%20R6%20versus%20R15%20in%202026.md)).
- On rigid R6 legs, root height is fixed by leg angle; runs and walks must follow that geometry or feet sink or float ([C4](C4%20Critique%20pattern%20-%20sliding%20feet%20and%20floating.md), [R4](R4%20Recipe%20-%20R6%20run%20cycle%20check.md)).

**Start here for an authoring task:** [P1 prompt pack](P1%20Claude%20Roblox%20animation%20community%20prompt%20pack.md) → the matching [recipe](R0%20R6%20animation%20recipes%20catalog.md) → [critique library](C1%20Critique%20patterns%20library.md) before showing the owner.

## Keyframes, easing and spacing
- [PoseEasingDirection is not TweenService direction](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md): read before writing any In/Out easing.
- [Cubic versus CubicV2 and the editor-runtime flip](02%20Cubic%20versus%20CubicV2%20and%20the%20editor-runtime%20flip.md): read when a clip differs between editor and game, or for old clips.
- [Constant easing for holds, snaps and low-fps style](03%20Constant%20easing%20for%20holds%20snaps%20and%20low-fps%20style.md): read before using stepped keys or the "low FPS" look.
- [Elastic and Bounce on rigid R6](04%20Elastic%20and%20Bounce%20on%20rigid%20R6.md): read when asked for "elastic" or bouncy motion.
- [Keyframe spacing grids and pose clusters](05%20Keyframe%20spacing%20grids%20and%20pose%20clusters.md): read when placing keys or converting "animate on 3s".
- [Linear keys as hand-made easing](06%20Linear%20keys%20as%20hand-made%20easing.md): read when easing styles can't make the arc you need.
- [Twinning and offset keys per joint](07%20Twinning%20and%20offset%20keys%20per%20joint.md): read when motion looks robotic or symmetric.
- [Missing-track keys and sporadic twitch](08%20Missing-track%20keys%20and%20sporadic%20twitch.md): read first when a limb twitches only in game.
- [Native Animation Editor facts that bite](09%20Native%20Animation%20Editor%20facts%20that%20bite.md): read when using the native editor as a playback witness.
- [Curve Editor conversion and Euler order](10%20Curve%20Editor%20conversion%20and%20Euler%20order.md): read before opening any clip in the Curve Editor.
- [Authoring FPS 30 versus 60 and key density](11%20Authoring%20FPS%2030%20versus%2060%20and%20key%20density.md): read when choosing a frame rate or exporting from Blender.

## Playback, layering and events
- [Per-joint priority and the weight-sum rule](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md): read for any clip that plays over locomotion.
- [Same-priority blending after the 2022 weighted-blend fix](13%20Same-priority%20blending%20after%20the%202022%20weighted-blend%20fix.md): read when old code or tutorials rely on play order.
- [Play, Stop, AdjustWeight, AdjustSpeed exact behaviour](14%20Play%20Stop%20AdjustWeight%20AdjustSpeed%20exact%20behaviour.md): read when writing playback code or choosing fades.
- [Suppress with tiny weight instead of Stop](15%20Suppress%20with%20tiny%20weight%20instead%20of%20Stop.md): read when a rest pose flashes between clips.
- [Markers, parameters and the Moon cosmetic-name trap](16%20Markers%20parameters%20and%20the%20Moon%20cosmetic-name%20trap.md): read when wiring hit, VFX or sound cues.
- [Client-side VFX from AnimationPlayed](17%20Client-side%20VFX%20from%20AnimationPlayed.md): read when syncing cosmetic effects for other players.
- [Editor-versus-game mismatch triage](18%20Editor-versus-game%20mismatch%20triage.md): read when anything looks different in game.
- [Loading tracks once and the Animator contract](19%20Loading%20tracks%20once%20and%20the%20Animator%20contract.md): read when loading animations or fixing replication.
- [Animator LOD throttling for fighters](20%20Animator%20LOD%20throttling%20for%20fighters.md): read when opponents look choppy at range.
- [Animation Graph state machines for combo flow](21%20Animation%20Graph%20state%20machines%20for%20combo%20flow.md): read before considering graphs for M1 strings.

## Loops and locomotion
- [Seamless loops and DidLoop](22%20Seamless%20loops%20and%20DidLoop.md): read for any loop or intro-plus-loop clip.
- [Idle breathing on rigid R6](23%20Idle%20breathing%20on%20rigid%20R6.md): read when making idles or stances.
- [R6 walk cycle critique checklist](24%20R6%20walk%20cycle%20critique%20checklist.md): read when reviewing a cutscene or NPC walk.
- [R6 run cycle lean and speed scaling](25%20R6%20run%20cycle%20lean%20and%20speed%20scaling.md): read when runs don't match speed or blend badly.
- [Default Animate script internals](26%20Default%20Animate%20script%20internals.md): read before touching default animations.
- [Jump, fall and landing timing](27%20Jump%20fall%20and%20landing%20timing.md): read for jumps, falls and landings.
- [Procedural layers on top of clips](28%20Procedural%20layers%20on%20top%20of%20clips.md): read before adding lean, head-look or foot planting in code.

## Combat
- [M1 string community rules](29%20M1%20string%20community%20rules.md): read for any punch string.
- [Chaining hits: end pose becomes next anticipation](30%20Chaining%20hits%20-%20end%20pose%20becomes%20next%20anticipation.md): read when hits in a string blend badly.
- [Weapon and prop rigging with Motor6D](31%20Weapon%20and%20prop%20rigging%20with%20Motor6D.md): read for shields, hammers, sabers and other held props.
- [Paired takedown animations in practice](32%20Paired%20takedown%20animations%20in%20practice.md): read for grabs and two-character moves.
- [Root motion modules and HRP drift](33%20Root%20motion%20modules%20and%20HRP%20drift.md): read for anything that travels.
- [Hit reactions, deaths and ragdoll handoff](34%20Hit%20reactions%20deaths%20and%20ragdoll%20handoff.md): read for victims, deaths and ragdolls.
- [Runtime slow motion and hitstop](35%20Runtime%20slow%20motion%20and%20hitstop.md): read when implementing hitstop or slow-mo.
- [Baking physics into keyframes](36%20Baking%20physics%20into%20keyframes.md): read for repeatable destruction in cutscenes.

## Camera
- [Camera route A: frame export from Moon or Eclipse](37%20Camera%20route%20A%20-%20frame%20export%20from%20Moon%20or%20Eclipse.md): read for G and cutscene cameras.
- [Camera route B: animated camera part](38%20Camera%20route%20B%20-%20animated%20camera%20part.md): read for body-locked camera accents.
- [Camera route C: tweened offset shots](39%20Camera%20route%20C%20-%20tweened%20offset%20shots.md): read for simple intro and victory shots.
- [Camera handback and safety rules](40%20Camera%20handback%20and%20safety%20rules.md): read before taking the camera from a player.
- [FOV choices for staging and punches](41%20FOV%20choices%20for%20staging%20and%20punches.md): read when setting FOV in any shot.
- [Camera weight, lag and breathing](42%20Camera%20weight%20lag%20and%20breathing.md): read before changing gameplay camera feel.

## Rigs, platform and tools
- [R6 versus R15 in 2026](43%20R6%20versus%20R15%20in%202026.md): read when R15, the 18+ DevEx rate or AJU comes up.
- [R6 rig quirks: HipHeight, scaling and floating](44%20R6%20rig%20quirks%20HipHeight%20scaling%20and%20floating.md): read when rigs sink, float or drag.
- [Blender to Roblox animation routes](45%20Blender%20to%20Roblox%20animation%20routes.md): read when a Blender interchange is justified.
- [Moon Animator 2 feature and hotkey map](46%20Moon%20Animator%202%20feature%20and%20hotkey%20map.md): read when a tutorial assumes Moon.
- [Eclipse feature map from the official tutorial](47%20Eclipse%20feature%20map%20from%20the%20official%20tutorial.md): read before any Eclipse session.
- [Translating Moon tutorials into Eclipse](48%20Translating%20Moon%20tutorials%20into%20Eclipse.md): read when converting tutorial steps.

## Critique and practice
- [How veterans critique and how to filter noise](49%20How%20veterans%20critique%20and%20how%20to%20filter%20noise.md): read before writing any self-review.
- [Practice regimen from community veterans](50%20Practice%20regimen%20from%20community%20veterans.md): read when planning practice drills.
- [Critique patterns library](C1%20Critique%20patterns%20library.md): read before showing the owner any animation.
- [Critique pattern: too fast or too slow](C2%20Critique%20pattern%20-%20too%20fast%20or%20too%20slow.md): read when speed feedback arrives.
- [Critique pattern: robotic, linear, stiff](C3%20Critique%20pattern%20-%20robotic%20linear%20stiff.md): read when motion is called stiff.
- [Critique pattern: sliding feet and floating](C4%20Critique%20pattern%20-%20sliding%20feet%20and%20floating.md): read for any footwork complaint.
- [Critique pattern: snap back at the end](C5%20Critique%20pattern%20-%20snap%20back%20at%20the%20end.md): read when actions end abruptly.

## Recipes
- [R6 animation recipes catalog](R0%20R6%20animation%20recipes%20catalog.md): read to find a recipe; includes 12 short recipes.
- [Recipe: combat idle breathing loop](R1%20Recipe%20-%20combat%20idle%20breathing%20loop.md): read for in-fight stances.
- [Recipe: M1 strike over moving locomotion](R2%20Recipe%20-%20M1%20strike%20over%20moving%20locomotion.md): read for strikes while running.
- [Recipe: four-hit string with return to stance](R3%20Recipe%20-%20four-hit%20string%20with%20return%20to%20stance.md): read for M1 strings.
- [Recipe: R6 run cycle check](R4%20Recipe%20-%20R6%20run%20cycle%20check.md): read for cutscene runs and run reviews.
- [Recipe: dash strike with root motion](R5%20Recipe%20-%20dash%20strike%20with%20root%20motion.md): read for lunges and dashes.
- [Recipe: ultimate camera punch-in](R6%20Recipe%20-%20ultimate%20camera%20punch-in.md): read for G camera moves.
- [Recipe: paired grab playback](R7%20Recipe%20-%20paired%20grab%20playback.md): read for X/C/V grabs.
- [Recipe: hit reaction overlay on a moving victim](R8%20Recipe%20-%20hit%20reaction%20overlay%20on%20a%20moving%20victim.md): read for victim flinches.

## Prompts and evidence
- [Claude Roblox animation community prompt pack](P1%20Claude%20Roblox%20animation%20community%20prompt%20pack.md): copy-paste prompts and a report template.
- [Sources ledger and gaps](S1%20Sources%20ledger%20and%20gaps.md): what was read, how, and what could not be reached.

## Evidence summary

66 notes. Official text read: 22 Roblox creator-docs source files and 6 Roblox staff announcements. Community leads: about 140 DevForum threads (first posts and replies) and about 50 YouTube description/chapter pages. Not reached: Reddit (blocked), video content (none watched), the Eclipse Google doc and Discord (sign-in), the eclipse-blender repo tree (API rate limit). Six web searches were used.

Related: [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md) · [R6 animation research 2026-10-17](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md)
