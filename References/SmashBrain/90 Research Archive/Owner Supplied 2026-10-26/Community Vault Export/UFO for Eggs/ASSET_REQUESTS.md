> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: assets
phase: 0
status: draft
updated: 2026-10-15
tags: [asset, ufo-for-eggs]
---
# Asset requests
Rules (MP 2.4, lines 400-408): placeholders named `PLACEHOLDER_<Category>_<Name>`; every ID lives in one assets section (UfoConfig `ASSETS`); sound IDs `0` = silent; never invented IDs; audio from Creator Store or the owner's own uploads (38.5). Check every asset against the Art-Style-Lock (36.14). Nothing below exists yet.

## Models (built in Studio as editable placeholders first)
| Name | What | Budget | Needed by |
|---|---|---|---|
| PLACEHOLDER_Model_UFO_Tier1 | Starter Saucer: silver hull, dome fits R15, 4 lights, beam emitter, Seat | <= 60 parts | Phase 2 |
| PLACEHOLDER_Model_UFO_Tier2-5 | Copper Cruiser, Neon Glider, Plasma Hopper, Star Voyager | <= 60 parts each | Phase 7 |
| PLACEHOLDER_Model_Egg_Farm | tall oval, rarity ring, barn-spot theme | 1 MeshPart + <= 3 decals | Phase 4 |
| PLACEHOLDER_Model_Animal_Wobblechick | chunky chick, idle bob | <= 25 parts | Phase 6 |
| PLACEHOLDER_Model_Guardian_Honkzilla | goofy goose, scarf, big bill | <= 40 parts | Phase 5 |
| PLACEHOLDER_Model_ThrustCradle / HoverRing | local-only trainers | small | Phase 1 / 5 |
| Other 34 animals, 4 guardians, zone eggs | Planet Pip roster (MP 7.8, 39.4) | as above | Phase 7 |

## Images (owner supplies)
| Name | Size | Needed by |
|---|---|---|
| PLACEHOLDER_Icon_ThrustStat, _FlightStat, _Cash, _Upgrades, _Index, _Settings | 256 x 256, transparent | Phase 1-6 |
| PLACEHOLDER_Decal_EggCrack1-3, _GroundCrack1-3 | 512 x 512, transparent | Phase 4 / 6 |
| PLACEHOLDER_Icon_Guardian_<Zone> (threat widget) | 256 x 256 | Phase 5 |
| Zone gate / sign art, Next Zone billboard art | 1024 x 512 | Phase 3 |
| Game icon, thumbnails (UFO beam + emerging egg, 16:9) | 512 x 512, 1920 x 1080 | Phase 8 |

## Animations
| Name | Use | Needed by |
|---|---|---|
| PLACEHOLDER_Anim_TrainSeat | seated/brace pose at the cradle (fallback: Sit) | Phase 1 |
| PLACEHOLDER_Anim_CarryEgg | carry pose (fallback: weld in front) | Phase 6 |

## Sounds (MP 22.2; all one-shot unless "loop")
TrainRumbleLoop (loop), TrainTick, StatMilestone, BoardClunk, DomeClose, MeterChargeLoop (loop), MeterBandTick, ResultWeak / Good / Great, ResultPerfect, IgnitionBoom, LaunchWhooshLoop (loop), ZonePass, AirBrake, ScannerHum, GroundRumble, BeamOn, EggRiseLoop (loop), EggCapture, GuardianScreech_<Zone> x5, GuardianWings (loop, 3D), GuardianTelegraph, ChaseWarningLoop (loop), ShieldHit, UfoEngineLoop (loop), SafeStinger, EggLost, EggCrack1-3, HatchBurst, AnimalCry_<Species> (optional), CashTick, UiClick / UiBuy / UiError.
Music: Safe Area loop 90-110 BPM; escape tension layer (MP 22.3). Phase: training sounds Phase 1, meter/launch Phase 2-3, extraction Phase 4, escape Phase 5, hatch Phase 6. Source + licence column to be filled per sound.

## Asset permission warnings (integration round 2, 2026-10-16)
The 23 "not authorized / share access" ids in the console are NOT game sounds: they are Sounds inside the owner's reference
models `ServerStorage.OwnerReference.Animals.<Zone>.Guard.HumanoidRootPart` (AfterWakeSound, FootstepSound, Hit, SleepSound).
Scanned: 8069 descendants, 0 scripts. Owner: share access in Creator Hub or delete those Sounds (we did not touch them).
Ids: 109513647043767, 89709728610870, 96609292437808, 96595477884583, 129416806869914, 110971572672011, 127853591688222,
95492669493151, 122381958459272, 90880254013088, 70850087419426, 135419634519147, 85892053481113, 134664702637072,
76766635785020, 93143455867850, 137682861871003, 139233593065869, 86923272173832, 84639143672331, 75664314250862,
86392397661742, 95116072506206.
Game sound keys still Id 0 (silent, owner to supply): HubMusic, RunMusic, GuardianWings, GuardianScreech_<Zone>.
