---
title: Ultimates and cutscenes system
tags: [ultimates, cutscenes, cinematics]
---
# Ultimates and cutscenes system

## For players
Each hero charges a personal ultimate; activating it plays a cinematic cutscene and then deals big damage.

## Where
- `ServerScriptService.UltimateService101` (server). `ServerScriptService.UltimateCharge172` grants charge only from confirmed server damage. `UltimateServer101` is an older script.
- `StarterPlayerScripts.UltimateClient101` (client).
- `ReplicatedStorage.SpiderCombat.UltimateConfig101` (shared timing contract).
- Per-hero modules in `ReplicatedStorage.SpiderCombat`: `<Hero>Director<NNN>`, `<Hero>Choreography<NNN>`, `<Hero>FX<NNN>`, `<Hero>Set<NNN>` or `<Hero>Stage<NNN>`, `<Hero>Sound<NNN>`. Examples: Superman104, Thanos106, Lantern110, Flash112, Batman118, Darkseid119, Vader120, Spider121/122, Isagi123, Gojo124, Kratos125, Deathstroke127/138, Naruto128, Arman129, AntMan130, Boba131, ATrain163, Prime184, Aang/Aquaman/Ash/Atrocitus188.
- Shared kits: CinematicMath101, CinematicProjection103, CinematicActors104, CineRig122, CinematicStaging127, CinemaPost132, CineSet132, PrimeActor184.

## How it works
- Server owns charge, targeting and damage. Remote: `SpiderCombat.Ultimate101` (RemoteEvent, created by the service if missing).
- Activation requires `InMatch` (or `TestPlaying`; any player in Studio counts as testing), `MapReady == true`, character not `InLobby`, not in a duel (`Duel158`), and `RoundPhase == "Round"` unless testing.
- The scene aborts ("Arena changed") if `MapGeneration` changes, `MapReady` goes false, or either side enters the lobby.
- At `profile.DamageAt` the server applies damage once to valid enemies (not in lobby, not already in a cinematic via `CinematicUntil`).
- Client runs one "director" per hero. Newer heroes are mapped in the `V132` table; older ones in the legacy if/else chain (Superman is the fallback director).
- Timing: tracks are authored on an 18s clock and mapped to real seconds by `UltimateConfig101.Timing` / `AuthoredToReal`.
- CineSet132 builds remote sets far from the live map and owns lighting while on screen. PrimeActor184 makes stripped, anchored cosmetic doubles of the real character.

## Key tunables (UltimateConfig101)
AwardInterval 120, AuthoredDuration 18, AuthoredDamageAt 17.6, Range 60, Damage 100, SplashDamage 45, SplashRadius 17, DestructionRadius 20, DestructionDamage 145.

## QA
`ServerStorage.QAUlt188` runs any cutscene director headless in Edit mode and reports errors.

## Known issues and history
- v110: Green Lantern rebuilt; legacy Mogo path is the fallback.
- v127: in-arena staging. v132: `V132` director table and remote sets.
- Prime184 cutscene (doubles via PrimeActor184, PrimeFracture185). Aang, Aquaman, Ash, Atrocitus cutscenes in 188 (owner's work queue).

Related: [Match flow](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md), [VFX pipeline](../../03%20VFX/SMASH%20Production/VFX%20pipeline.md), [Code map](../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md), [Admin tools](../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md), [Game overview](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)
