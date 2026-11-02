---
title: "Track J: cinematography, trailers and cutscene shot design"
tags: [index, research, cinematography, trailer, cutscene, camera, claude-campaign, track-j]
date: 2026-10-25
---

# Track J: cinematography, trailers and cutscene shot design

Wave 2 of the [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md). This track turns film grammar, anime camera language, fighting-game super cameras, trailer editing and Roblox camera scripting into SMASH-specific rules with numbers. It ends with three 40-second shot lists, a trailer template, a pattern library, a review rubric and a prompt pack.

**What's new compared with the earlier vault notes:**
- Measured shot timing and shot-by-shot breakdowns from official Injustice 2, Tekken 8 and Marvel Rivals media, plus Roblox showcases already in the vault (sheets in [Media](Media)).
- Official Roblox camera and thumbnail facts, including the video-thumbnail policy.
- Derek Lieu's trailer practice.
- Working Luau sketches for camera tracks, splines, shake, handback and cleanup.

**Evidence scope:**
- Media evidence is sampled frames plus automated cut detection. Nothing was watched continuously and no audio was reviewed.
- Every Roblox recipe is untested, because this track doesn't touch Studio.
- Current dated [owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) override anything here.
- See the [sources ledger](68%20Sources%20and%20evidence%20ledger.md).

## Start here
- [Shot pattern library quick reference](60%20Shot%20pattern%20library%20quick%20reference.md): when writing or reviewing any cutscene; 32 named patterns with numbers and budgets.
- [Claude cinematography prompt pack](64%20Claude%20cinematography%20prompt%20pack.md): when starting camera, trailer or thumbnail work; ready prompts with the evidence rules.
- [Anatomy of a fighting-game super camera](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md): when structuring any G ultimate.

## Film grammar (Roblox terms)
- [Shot sizes for R6 bodies in studs](01%20Shot%20sizes%20for%20R6%20bodies%20in%20studs.md): when placing a camera for a named shot size.
- [Roblox FOV as a lens kit](02%20Roblox%20FOV%20as%20a%20lens%20kit.md): when choosing a lens, or converting mm to FOV.
- [The axis and screen direction in a 1v1 arena fight](03%20The%20axis%20and%20screen%20direction%20in%20a%201v1%20arena%20fight.md): when cuts confuse who is where.
- [Coverage for a runtime cutscene](04%20Coverage%20for%20a%20runtime%20cutscene.md): when planning which setups a beat needs.
- [Camera angles for status and scale](05%20Camera%20angles%20for%20status%20and%20scale.md): when choosing camera height and tilt.
- [Camera moves vocabulary in Roblox terms](06%20Camera%20moves%20vocabulary%20in%20Roblox%20terms.md): when naming or implementing a move.
- [Cutting on action with an overlap rule](07%20Cutting%20on%20action%20with%20an%20overlap%20rule.md): when placing cuts inside a fight.
- [Match cuts and graphic transitions](08%20Match%20cuts%20and%20graphic%20transitions.md): when jumping place, scale or time.
- [Speed ramps and time remapping at runtime](09%20Speed%20ramps%20and%20time%20remapping%20at%20runtime.md): when considering slow motion.
- [Whip pans and smash zooms as transitions](10%20Whip%20pans%20and%20smash%20zooms%20as%20transitions.md): when hiding a cut or adding energy.
- [Dolly zoom recipe for Roblox](11%20Dolly%20zoom%20recipe%20for%20Roblox.md): when you want a vertigo or realisation moment.
- [Dutch angles and how much roll](12%20Dutch%20angles%20and%20how%20much%20roll.md): when tilting the horizon.
- [Murch rule of six for cutscene edits](13%20Murch%20rule%20of%20six%20for%20cutscene%20edits.md): when justifying a cut.
- [Measured shot lengths across reference cutscenes](14%20Measured%20shot%20lengths%20across%20reference%20cutscenes.md): when deciding how fast to cut.

## Anime camera language
- [Impact frames measured and translated](15%20Impact%20frames%20measured%20and%20translated.md): when adding impact frames safely.
- [RbxCameraShaker presets and a cutscene shake budget](16%20RbxCameraShaker%20presets%20and%20a%20cutscene%20shake%20budget.md): when tuning shake.
- [Smash zoom and FOV punch](17%20Smash%20zoom%20and%20FOV%20punch.md): when emphasising an activation or impact.
- [Stage dim and abstract space during supers](18%20Stage%20dim%20and%20abstract%20space%20during%20supers.md): when isolating the hero mid-ultimate.
- [Hitstop freeze and held camera frames](19%20Hitstop%20freeze%20and%20held%20camera%20frames.md): when deciding what the camera does during a freeze.
- [Foreshortened fist-to-lens perspective](20%20Foreshortened%20fist-to-lens%20perspective.md): when building a point-blank strike shot.
- [Flash frames and whiteouts on a budget](21%20Flash%20frames%20and%20whiteouts%20on%20a%20budget.md): when using flashes as gates.

## Fighting-game super cameras
- [Anatomy of a fighting-game super camera](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md): the seven-phase structure.
- [Injustice 2 Flash super shot by shot](23%20Injustice%202%20Flash%20super%20shot%20by%20shot.md): for speedster or location-hopping supers.
- [Injustice 2 Doctor Fate super shot by shot](24%20Injustice%202%20Doctor%20Fate%20super%20shot%20by%20shot.md): for caster, portal or pocket-dimension supers.
- [Tekken 8 Steve Rage Art shot by shot](25%20Tekken%208%20Steve%20Rage%20Art%20shot%20by%20shot.md): for grounded melee supers.
- [MK11 Fatal Blow gating length and camera edits](26%20MK11%20Fatal%20Blow%20gating%20length%20and%20camera%20edits.md): when weighing cinematic length and hidden staging.
- [Guilty Gear superflash and slowdown as presentation](27%20Guilty%20Gear%20superflash%20and%20slowdown%20as%20presentation.md): for activation freezes and one-sided slow motion.
- [Roblox showcase ultimates measured](28%20Roblox%20showcase%20ultimates%20measured.md): when comparing with genre peers (and avoiding their anti-patterns).
- [Cheating to camera teleports and scale cheats](29%20Cheating%20to%20camera%20teleports%20and%20scale%20cheats.md): when per-shot positions don't match.
- [Landing the super back on the fight line](30%20Landing%20the%20super%20back%20on%20the%20fight%20line.md): when designing the last shot.
- [What bystanders see during a cinematic ultimate](66%20What%20bystanders%20see%20during%20a%20cinematic%20ultimate.md): for free-for-all presentation of ultimates.

## Trailers, thumbnails and icons
- [Trailer structure hook promise proof close](31%20Trailer%20structure%20hook%20promise%20proof%20close.md): when shaping any trailer.
- [Creative brief for a SMASH trailer](32%20Creative%20brief%20for%20a%20SMASH%20trailer.md): before any trailer work.
- [Mapping music before cutting a trailer](33%20Mapping%20music%20before%20cutting%20a%20trailer.md): when choosing and structuring music.
- [Capturing trailer footage in Roblox](34%20Capturing%20trailer%20footage%20in%20Roblox.md): when setting up a capture session.
- [Roblox video thumbnail rules](35%20Roblox%20video%20thumbnail%20rules.md): before uploading a video to the experience page.
- [Roblox image thumbnails and icons](36%20Roblox%20image%20thumbnails%20and%20icons.md): when making or A/B testing thumbnails and icons.
- [Roster roll-call montage pattern](37%20Roster%20roll-call%20montage%20pattern.md): when showing many heroes quickly.
- [Character reveal trailer pattern](38%20Character%20reveal%20trailer%20pattern.md): when shipping a new hero or ultimate video.
- [Trailer mistakes from makeover reviews](39%20Trailer%20mistakes%20from%20makeover%20reviews.md): when reviewing a cut.
- [SMASH trailer template](40%20SMASH%20trailer%20template.md): deliverable, 60 s, 30 s Roblox and 20 s vertical cuts.
- [Thumbnail and icon staging recipes in Studio](41%20Thumbnail%20and%20icon%20staging%20recipes%20in%20Studio.md): when staging key art.

## Storyboards, shot lists and animatics
- [Storyboard rules for R6 cutscenes](42%20Storyboard%20rules%20for%20R6%20cutscenes.md): when boarding without drawing.
- [Shot list format for SMASH cutscenes](43%20Shot%20list%20format%20for%20SMASH%20cutscenes.md): the standard format.
- [Animatics and greybox previs in Studio](44%20Animatics%20and%20greybox%20previs%20in%20Studio.md): the timing contract before animation.
- [Fight choreography beats into shots](45%20Fight%20choreography%20beats%20into%20shots.md): when giving an ultimate a story shape.
- [Animatic review questions](46%20Animatic%20review%20questions.md): when reviewing previs.

## Roblox camera scripting
- [Roblox camera control fundamentals](47%20Roblox%20camera%20control%20fundamentals.md): verified API facts.
- [Animated camera rig pattern and its gaps](48%20Animated%20camera%20rig%20pattern%20and%20its%20gaps.md): when using or auditing a camera rig.
- [Time-sampled camera tracks with Lerp and easing](49%20Time-sampled%20camera%20tracks%20with%20Lerp%20and%20easing.md): the core playback sketch.
- [TweenService shots and their limits](50%20TweenService%20shots%20and%20their%20limits.md): when tweens are and aren't OK.
- [SmoothDamp and springs for follow and settle](51%20SmoothDamp%20and%20springs%20for%20follow%20and%20settle.md): for reactive tracking and blends.
- [FOV curves punch breathe and ramp](52%20FOV%20curves%20punch%20breathe%20and%20ramp.md): when animating FOV.
- [Spline camera paths through many keys](53%20Spline%20camera%20paths%20through%20many%20keys.md): for continuous glides and orbits.
- [Render-step priority and camera conflicts](54%20Render-step%20priority%20and%20camera%20conflicts.md): when two scripts fight over the camera.
- [Handing the camera back to gameplay](55%20Handing%20the%20camera%20back%20to%20gameplay.md): the restore-and-blend procedure.
- [Interruption and cleanup contract](56%20Interruption%20and%20cleanup%20contract.md): when handling every early exit.
- [Letterbox subtitles and UI during cutscenes](57%20Letterbox%20subtitles%20and%20UI%20during%20cutscenes.md): bars, subtitles and HUD.
- [Aspect ratio and phone framing safety](58%20Aspect%20ratio%20and%20phone%20framing%20safety.md): framing across devices.
- [Focus streaming and remote sets](59%20Focus%20streaming%20and%20remote%20sets.md): remote CineSets and lighting detail.
- [Roblox camera system showcases measured](67%20Roblox%20camera%20system%20showcases%20measured.md): gameplay-camera features and handback.

## Deliverables
- [Shot pattern library quick reference](60%20Shot%20pattern%20library%20quick%20reference.md)
- [40-second shot list: Black Panther, Panther's Hunt](61%2040-second%20shot%20list%20Black%20Panther%20Panthers%20Hunt.md): example grounded melee.
- [40-second shot list: Doctor Strange, Eye of Agamotto](62%2040-second%20shot%20list%20Doctor%20Strange%20Eye%20of%20Agamotto.md): example time-control caster.
- [40-second shot list: Hulk, Meteor Crash](63%2040-second%20shot%20list%20Hulk%20Meteor%20Crash.md): example heavy, scale-driven.
- [SMASH trailer template](40%20SMASH%20trailer%20template.md)
- [Claude cinematography prompt pack](64%20Claude%20cinematography%20prompt%20pack.md)
- [Cutscene camera review rubric](65%20Cutscene%20camera%20review%20rubric.md): scored acceptance for camera and editing.
- [Track J sources and evidence ledger](68%20Sources%20and%20evidence%20ledger.md): what was read and inspected, plus the gaps.

Related: [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Cinematics and R6 combat studies](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/INDEX.md) · [Directed production expansion](../../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md) · [Cinematography knowledge](../../Development%20Studies/Cinematography/INDEX.md) · [Track B](../../../02%20R6%20Animation/Claude%20Research/Acting%20Locomotion%20Cinematic%20Motion/INDEX.md)
