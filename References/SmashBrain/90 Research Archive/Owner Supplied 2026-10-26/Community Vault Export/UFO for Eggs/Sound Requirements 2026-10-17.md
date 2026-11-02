> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audio-spec
status: draft for owner
updated: 2026-10-17
---
# Sound Requirements 2026-10-17 (owner overhaul section 16)
The owner finds the assets; the lead dev pastes ids into `C.SFX` in `UfoConfig.luau` (Id 0 = silent placeholder). NO asset ids are listed here. Existing ids in config are Egg VS Egg Sound Kit placeholders (UNVERIFIED in this place); "existing" below means the key exists today and its id can be kept or swapped. Groups: SFX 0.5, UI 0.5, Ambience 0.4, Music 0.45 (SOUND_GROUPS). Prio High/Mid/Low as in `C.SFX`.
Style for all: kid-friendly toy/cartoon (bubbly, bouncy, rubbery, soft synth). No gore, no harsh screams, no horror: roars are silly-big, not frightening. Trim each one-shot to the stated duration with no silence at the head (sound within the first 10 ms so timing feels instant).
Priority: Must = game feels broken/empty without it; Should = clear polish; Nice = extra juice.
Search terms are for the Roblox Creator Store audio tab (Sound Effects / Music). Try 2-3 results and pick the cleanest; avoid anything with spoken words.

## A. UI
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Click (existing) | Any button press | Soft rounded pop-click, bubbly | 0.1 s | No | 0.5 UI / Low | Pitch jitter +-5%; cd 0.04 s | Must | ui click pop, button click cartoon, bubble pop |
| 2 | Hover (existing) | Mouse hover over a button (PC only) | Tiny light tick | 0.05 s | No | 0.3 UI / Low | Cd 0.08 s | Nice | ui hover tick, soft blip |
| 3 | Pop (existing) | Window/tile pops open | Springy boing-pop, rising | 0.25 s | No | 0.4 UI / Low | With window tween start | Must | menu open pop, bouncy open, whoosh pop ui |
| 4 | UiClose (existing) | Window closes / X pressed | Soft reverse-pop, falling | 0.2 s | No | 0.35 UI / Low | Mirror of Pop | Must | menu close swoosh, ui back, cancel pop |
| 5 | UiTabSwitch NEW | Index mutation tab / shop tab changes | Light marimba tick | 0.1 s | No | 0.35 UI / Low | Pitch up 3% per tab | Should | tab switch click, marimba blip, ui select |
| 6 | Error (existing) | Not enough cash, locked, refused act | Gentle low "bonk / uh-oh", not a harsh buzzer | 0.3 s | No | 0.5 UI / Mid | Cd 0.3 s so spam is not painful | Must | error bonk cartoon, uh oh ui, wrong soft |
| 7 | Toast NEW | Toast banner appears | Short friendly ding-ding | 0.35 s | No | 0.35 UI / Low | Skip if a High is playing | Should | notification ding, message pop, soft bell ui |
| 8 | ShopTwitch NEW | HUD Shop/Gift icon twitch-grow animation | Tiny squeaky boing | 0.2 s | No | 0.3 UI / Low | Idle only, mute while a window is open | Nice | cute boing small, squeak toy, rubber squeak |
| 9 | BadgeAppear NEW | Red "!" badge appears on a tile | Small attention blip | 0.15 s | No | 0.3 UI / Low | Once per appearance | Nice | notification blip, alert pop soft |
| 10 | Toggle NEW | Settings toggle / Slow Mode | Switch click, on higher / off lower | 0.1 s | No | 0.4 UI / Low | | Should | toggle switch click, light switch cartoon |
| 11 | PageSlide NEW | Shop scroll snap / carousel | Soft paper swish | 0.15 s | No | 0.25 UI / Low | Cd 0.15 s | Nice | page swish soft, ui swipe |

## B. Hub, training, stands
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 12 | TrainStart NEW | E/tap on trainer, player locks in | Machine power-up whirr-clunk, cheerful | 0.6 s | No | 0.5 SFX / Mid | Starts TrainRumbleLoop 0.3 s later | Must | machine start up cartoon, power up whirr, gym machine start |
| 13 | TrainRumbleLoop (existing) | While training Thrust/Speed | Soft rhythmic motor hum / treadmill chug, quiet | 2-3 s seamless | Yes | 0.08 Ambience / Low | Fade 0.3 s in/out; pitch rises with streak | Must | engine hum loop, treadmill loop, motor idle loop |
| 14 | TrainTick (existing) | Each training rep / stat gain | Small rubbery tok/pip, pitch +5% per streak (cap 1.6) | 0.1 s | No | 0.3 SFX / Low | Max 1 per 0.1 s | Must | small click tick, pip blip, coin tick soft |
| 15 | StatMilestone (existing) | Stat hits a milestone | Bright 3-note stinger + sparkle | 0.8 s | No | 0.5 SFX / High | Ducks music 0.3 for 0.8 s | Must | achievement stinger, level up chime, success jingle short |
| 16 | TrainStop NEW | Exit training by jump or interact again | Machine wind-down pshh-clink | 0.5 s | No | 0.4 SFX / Mid | Fades rumble loop | Should | machine power down, release hiss cartoon |
| 17 | StandEnter NEW | Step into a glowing stand circle (Speed/Thrust) | Magical shimmer whoomp, rising | 0.5 s | No | 0.45 SFX / Mid | With menu Pop | Must | magic circle activate, sparkle whoosh, teleport pad |
| 18 | StandExit NEW | Leave circle / menu closes | Short falling shimmer | 0.3 s | No | 0.3 SFX / Low | | Should | magic fade out, soft shimmer down |
| 19 | CircleHum NEW | Near a glowing circle (3D, 25 stud rolloff) | Faint airy sci-fi hum | 3-4 s seamless | Yes | 0.1 Ambience / Low | Only nearest 2 circles play | Nice | magic hum loop, glow idle loop, soft sci-fi ambient |
| 20 | BoardClunk (existing) | Boarding the UFO | Rubbery metallic bonk-thunk + door slide | 0.5 s | No | 0.5 SFX / Mid | Then DomeClose | Must | hatch close metal cartoon, car door cartoon, ufo enter |
| 21 | DomeClose (existing) | Dome glass closes | Soft pneumatic pshhk | 0.5 s | No | 0.35 SFX / Mid | Delay 0.8 s after clunk | Should | pneumatic hiss close, airlock |
| 22 | Pickup (existing) | Pick up an item / gift in the world | Short sparkly bloop | 0.2 s | No | 0.5 UI / Mid | | Should | pickup item cartoon, bloop collect |

## C. Timing meter and launch
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 23 | MeterChargeLoop (existing) | Meter fills (red, yellow, green) | Rising charging whine, pitch 0.8 to 1.4 with meter | 2 s seamless | Yes | 0.18 SFX / Mid | Cut instantly on tap | Must | charging up loop, energy charge rise, power meter loop |
| 24 | MeterTick / BandTick (existing) | Meter crosses a band border | Small high tick | 0.08 s | No | 0.15 SFX / Low | Pitch up each band | Should | tick blip high, ui counter tick |
| 25 | MeterTap (existing) | Player taps to lock the meter | Crisp kachunk button hit | 0.15 s | No | 0.6 UI / Mid | Stops charge loop | Must | lock in click, button press heavy cartoon, confirm thunk |
| 26 | ResultWeak (existing) | Result RED | Sad small wah-wuh blip | 0.5 s | No | 0.3 SFX / High | | Must | sad trombone short, fail blip cartoon |
| 27 | ResultGood (existing) | Result YELLOW | Friendly 2-note ba-ding | 0.5 s | No | 0.4 SFX / High | | Must | success ding short, positive blip |
| 28 | ResultGreat (existing) | Result GREEN | Bright 3-note rising chime | 0.7 s | No | 0.45 SFX / High | | Must | great chime rising, win sparkle, coin jingle |
| 29 | ResultPerfect + Ding (existing) | PERFECT! pops | Big sparkly fanfare burst + high ding on top | 1.2 s | No | 0.55 + 0.4 SFX / High | Duck music; ding delayed 0.1 s | Must | perfect fanfare, rainbow sparkle burst, cheer cartoon short |
| 30 | CountdownBeep NEW | 3-2-1 before launch (if shown) | Beep, beep, higher beep | 0.2 s each | No | 0.4 SFX / Mid | Last one +4 semitones | Should | countdown beep, race start beeps |
| 31 | LaunchLock NEW | Pad clamps released | Clank-release metal | 0.4 s | No | 0.4 SFX / Mid | 0.2 s before ignition | Should | clamp release metal, latch unlock cartoon |
| 32 | IgnitionBoom (existing) | UFO ignites (volume by band 0.35 to 0.65) | Punchy cartoon FWOOM, no real explosion | 1 s | No | 0.55 SFX / Mid | LaunchWhoosh +0.05 s | Must | rocket ignition cartoon, whoomph boom, launch blast |
| 33 | LaunchWhoosh (existing) | Right after ignition | Big rising swoosh | 1.2 s | No | 0.45 SFX / Mid | | Must | rocket whoosh, fast swoosh up, jet pass |
| 34 | LaunchWhooshLoop (existing) | During flight (follows speed) | Wind/jet rush, steady | 3 s seamless | Yes | 0.1-0.35 SFX / Mid | Fade in 0.2 / out 0.3 | Must | wind loop, jet flight loop, rocket thrust loop |
| 35 | LaunchRiser NEW | Cinematic launch camera sweep | Short rising riser | 1.5 s | No | 0.3 SFX / Mid | Blends into ignition | Nice | riser short, whoosh build |

## D. Flight
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 36 | UfoEngineLoop (existing) | UFO hover/idle and escape flight | Warm wobbly saucer hum | 3 s seamless | Yes | 0.12 SFX / Mid | Pitch 0.7-1.2 with speed | Must | ufo hum loop, flying saucer engine, spaceship idle loop |
| 37 | LuckTick NEW | Luck counter ticks up | Tiny coin tink, pitch up with value | 0.08 s | No | 0.2 SFX / Low | Cd 0.15 s | Should | coin tick, tink small, collect blip |
| 38 | LuckMilestone NEW | Luck crosses x2/x5/x10 | Magic sparkle swoop | 0.6 s | No | 0.4 SFX / Mid | Pitch up per tier | Should | magic sparkle swoosh, bonus chime |
| 39 | RingPass NEW | Fly through a ring | Bright pling-whoosh | 0.4 s | No | 0.45 SFX / Mid | +1 semitone per consecutive ring (cap 8) | Must | ring collect, hoop pass sparkle, coin ring |
| 40 | RingMiss NEW | Ring missed, combo drops | Tiny soft deflate | 0.25 s | No | 0.2 SFX / Low | Only if combo >= 3 | Nice | deflate small, combo break soft |
| 41 | ZonePass (existing) | Cross into next biome (8 zones) | Whoosh + 2-note chime, pitch +0.08 per zone | 0.8 s | No | 0.35 SFX / Mid | Crossfades zone ambience | Must | zone transition chime, level gate pass, whoosh chime |
| 42 | AirBrake (existing) | UFO decelerates to land | Descending pshhhh | 1 s | No | 0.35 SFX / Mid | Fades flight loop | Must | air brake release, deceleration hiss, wind down |
| 43 | Land (existing) | UFO touches down | Soft rubbery thud + dust | 0.4 s | No | 0.5 SFX / Mid | After AirBrake | Must | soft landing thud, cartoon land bounce |
| 44 | NewBest (existing) | New personal best distance | Happy short fanfare | 1.2 s | No | 0.5 SFX / High | Duck music; confetti sync | Should | new record fanfare, high score jingle |

## E. Extraction (underground egg, tractor beam)
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 45 | ScannerHum (existing) | Scanner searching for the egg | Soft sonar sweep with beeps | 2 s seamless | Yes | 0.3 SFX / Mid | Stops on beam | Should | sonar ping loop, scanner beep sweep, radar loop |
| 46 | ScannerPing NEW | Egg detected (bubble appears) | Single ping | 0.4 s | No | 0.4 SFX / Mid | Higher pitch for rarer eggs | Should | sonar ping, detect blip, radar ping |
| 47 | BeamOn (existing) | Tractor beam switches on | Rising electric zzzzoom, then hum tail | 1.4 s + tail | Tail loops | 0.35 SFX / Mid | Flicker 6 Hz | Must | tractor beam loop, laser hum sci-fi, energy beam |
| 48 | GroundRumble (existing) | Ground shakes before it opens | Low friendly rumble with mid crunch layer | 1.5 s | No | 0.3 SFX / Mid | Grows with count-up | Must | ground rumble, earth shake low, rolling thunder soft |
| 49 | GroundBreak / GroundCrack (existing) | Ground cracks open | Crunchy dirt crack + pebbles | 0.6 s | No | 0.45 SFX / Mid | | Must | dirt crack, rock break cartoon |
| 50 | EggRise (existing) | Egg rises from the soil (pitch +0.05 per rarity) | Rising magic glide | 1.5 s | No | 0.45 SFX / Mid | Overlaps beam hum | Must | magic rise glide, levitation rise, ascending sparkle |
| 51 | ExtractCountTick NEW | Egg count-up grows (x1 to xN) | Fast ratchet tik-tik-tik, pitch 1.0 to 1.5 | 0.06 s each | No | 0.25 SFX / Low | Every 0.1 s | Must | counter tick fast, slot machine tick, ratchet click |
| 52 | ExtractCountFinal NEW | Count-up reaches final value | Big ka-ching + pop | 0.7 s | No | 0.5 SFX / High | Ends tick stream | Should | cash register ding, win pop, ka-ching cartoon |
| 53 | EggCapture + Pop (existing) | Egg captured into the UFO | Satisfying shlurp-pop sparkle | 0.6 s | No | 0.5 SFX / Mid | Pop pitch 1.3 on tail | Must | capture pop sparkle, collect magic, suction pop |
| 54 | AmbUnderground NEW | During extraction | Muffled low earthy bed, drips | 20 s | Yes | 0.3 Ambience / Low | Replaces zone ambience while beam is on | Should | cave ambience, underground drone, dripping |

## F. Guardians (8), chase, escape
All roars are silly-big, cartoon, never scary. Each of the 8 must be distinct at a glance (different pitch family and timbre). Key `GuardianScreech_<zone>` plays when the guardian bursts out ("RUN!"); the lunge reuses it at pitch +15%.
| # | Key | Zone / guardian | Style (distinct voice) | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 55 | GuardianScreech_Farm | Pip Pasture: Zorblax (alien) | Goofy alien warble-screech, theremin-like wooOOP | 1.4 s | No | 0.6 SFX / High | Duck music 0.3 s | Must | alien screech cartoon, theremin screech, ufo alien shriek |
| 56 | GuardianScreech_Forest | Mossy Hollow: Grumblehoot | Deep grumbly hoot-growl | 1.5 s | No | 0.6 SFX / High | | Must | owl hoot growl, big owl cartoon, forest monster grumble |
| 57 | GuardianScreech_Desert | Sunny Dunes: Sandswoop | Raspy hawk caw with sand hiss | 1.2 s | No | 0.6 SFX / High | | Must | hawk screech cartoon, vulture caw, desert bird shriek |
| 58 | GuardianScreech_Frozen | Frosty Peaks: Blizzbeak | Icy glassy squawk with wind tail | 1.4 s | No | 0.6 SFX / High | | Must | ice bird screech, penguin squawk big, frozen monster roar |
| 59 | GuardianScreech_Dino | Stomp Valley: Screechasaurus | Classic big dino roar, comedic, with a stomp | 1.8 s | No | 0.6 SFX / High | | Must | dinosaur roar cartoon, t rex roar, monster roar kids |
| 60 | GuardianScreech_Lagoon | Splashy Lagoon: Splashneck | Gurgly honk with splash, goose-seal | 1.3 s | No | 0.6 SFX / High | Matches SplashRing telegraph | Must | goose honk water, sea monster gurgle, splash honk |
| 61 | GuardianScreech_Jungle | Tumble Jungle: Tigerfly | Big-cat growl crossed with insect buzz | 1.4 s | No | 0.6 SFX / High | Matches EyeFlash telegraph | Must | tiger roar cartoon, big cat growl, bug buzz roar |
| 62 | GuardianScreech_Candy | Sugarpop Land: Lollibat | High squeaky bat squeal, sugary, rising | 1.1 s | No | 0.6 SFX / High | Matches SprinkleSwirl telegraph | Must | bat squeak cartoon, cute monster squeal, chipmunk screech |
| 63 | GuardianWings (existing; id 0) | Any guardian chasing (3D, follows model) | Rhythmic flappy whoosh-flap, pitch per zone | 1.2 s seamless | Yes | 0.5 SFX / Low | Pitch x1.4 on lunge; rolloff 20-200 | Must | wing flap loop, bird flap whoosh, bat wings flutter |
| 64 | GuardianEmerge NEW | Guardian bursts out of the ground ("RUN!") | Big dirt-burst KRAKOOM + debris | 1.2 s | No | 0.55 SFX / High | 0.1 s before the screech | Must | ground burst explosion cartoon, dirt eruption, rock smash |
| 65 | RunBanner NEW | "RUN!" text slams in | Heavy stamp BAM | 0.4 s | No | 0.5 UI / High | With emerge | Should | stamp slam text, impact hit cartoon |
| 66 | GuardianTelegraph (existing) | Lunge telegraph (0.65-0.7 s before) | Two rising warning blips (0.15 s gap) | 0.4 s | No | 0.5 SFX / High | Zone variants optional | Must | warning blips, alert beeps urgent |
| 67 | GuardianLunge NEW | Guardian lunges (swoop / pounce / spin) | Fast dive whoosh + short roar tail | 0.7 s | No | 0.55 SFX / High | Wings pitch up | Should | fast dive whoosh, swoop attack cartoon |
| 68 | ChaseWarnClose (existing) | Guardian in close range | Soft pulsing thump | 0.3 s | No | 0.2 SFX / Mid | Every 1.0 s | Should | heartbeat soft, thump pulse tension |
| 69 | ChaseWarnDanger (existing) | Guardian in danger range | Faster, higher pulse | 0.25 s | No | 0.35 SFX / High | Every 0.5 s; pitch to 1.4 | Must | heartbeat fast, danger pulse, tension beeps |
| 70 | HoldBoostLoop NEW | Holding forward to escape | Fast wind rush layered on engine | 2 s seamless | Yes | 0.15 SFX / Low | Only while holding | Should | wind rush loop, speed loop |
| 71 | ShieldHit + Ding (existing) | A shield blocks a hit | Bubbly bwonk bounce + ding | 0.5 s | No | 0.35 + 0.3 SFX / High | | Should | bubble shield bounce, energy shield hit cartoon |
| 72 | SafeLineRiser NEW | Safe line almost reached | Rising shimmer | 1 s | No | 0.25 SFX / Mid | | Nice | riser sparkle short |
| 73 | SafeStinger (existing) | Cross the safe line | Triumphant phew! 3-4 notes up | 1.5 s | No | 0.5 SFX / High | Duck music; confetti x60; stop chase loops | Must | victory stinger short, safe success jingle, relief cheer |
| 74 | GuardianGiveUp NEW | Guardian stops at the line | Silly deflated groan | 1 s | No | 0.35 SFX / Mid | 0.3 s after SafeStinger | Nice | cartoon sad groan, monster grumble defeat |
| 75 | CaughtGrab NEW | Guardian grabs the UFO | Quick snap-chomp cartoon | 0.4 s | No | 0.5 SFX / High | 0.1 s before EggLost | Should | chomp cartoon, grab snap, claw catch |
| 76 | EggLost (existing) | Caught: egg lost | Cartoon oops bonk + sad descending glissando | 1 s | No | 0.5 SFX / High | Stops chase pulse | Must | cartoon fail, sad descending, oops bonk |
| 77 | EggLostThud + Tail (existing) | Caught: thud, then tail | Soft thump, sad tail 0.3 s later | 0.4 + 0.8 s | No | 0.4 / 0.35 SFX / High | | Should | soft thud cartoon, sad wah tail |

## G. Carry, place, hatch
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 78 | CarryPickup NEW | Pick up egg to carry home | Soft cute boop | 0.25 s | No | 0.4 SFX / Mid | | Should | pick up boop, cute lift pop |
| 79 | CarryLoop NEW | While carrying the egg | Tiny jingly wobble | 1.5 s seamless | Yes | 0.06 Ambience / Low | | Nice | wobble tinkle loop, toy jingle soft |
| 80 | PlaceThunk (existing) | Egg placed in pen | Soft wooden thunk + dust | 0.4 s | No | 0.4 SFX / Mid | | Must | wood thunk soft, place object cartoon |
| 81 | EggWobble NEW | Hatching egg wobbles (3D, 60 studs) | Light rattly wobble ticks | 1.5 s | No | 0.15 SFX / Low | Per wobble period | Should | egg wobble, rattle toy, jelly wobble |
| 82 | EggCrack1/2/3 (existing) | Hatch crack beats at 0 / 0.25 / 0.5 s | Escalating shell cracks (pitch 1.0/1.05/1.1) | 0.4 s each | No | 0.5 SFX / Mid | Chip particles sync | Must | egg crack, shell crack cartoon, eggshell break |
| 83 | RevealCommon (existing) | Reveal Common / Uncommon | Cheerful pop-poof | 0.7 s | No | 0.7 SFX / High | | Must | pop reveal cartoon, bubble pop poof, small ta-da |
| 84 | RevealRare (existing) | Reveal Rare | Ascending twinkle + pop | 1 s | No | 0.5 SFX / High | | Must | twinkle reveal, magic reveal, shiny sparkle |
| 85 | RevealEpic NEW | Reveal Epic (shout rarity) | Bigger shimmer, brass hit | 1.3 s | No | 0.55 SFX / High | Adds quiet RevealShout for others | Must | epic reveal stinger, magic hit shimmer, power-up reveal |
| 86 | RevealLegendary (existing) | Reveal Legendary | Golden chime cascade, light choir ahh | 1.8 s | No | 0.55 SFX / High | Duck music 0.3 for 2.5 s | Must | legendary reveal, golden chime cascade, treasure fanfare |
| 87 | RevealMythic NEW | Reveal Mythic | Mystic harp gliss + cosmic whoosh | 2.2 s | No | 0.6 SFX / High | Rays 1.5 s sync | Must | mythic reveal, magic harp gliss, cosmic reveal |
| 88 | RevealSecret NEW | Reveal Secret (dark shell, rarest) | Mysterious low dum, glittering lift, big cheer | 2.8 s | No | 0.65 SFX / High | Full duck; confetti x60 | Must | secret reveal mystery, dramatic reveal rare, jackpot win |
| 89 | RevealFanfare (existing) | Epic+ confetti layer | Cheering trumpet burst | 1.5 s | No | 0.5 SFX / High | Layers over 85-88 | Should | fanfare trumpets short, party horn cheer |
| 90 | RevealShout NEW | Another player hatched Epic+ | Distant soft ooh! sparkle | 1 s | No | 0.25 SFX / Low | Skip during own hatch | Nice | distant sparkle ooh, crowd ooh soft |
| 91 | IndexNew (existing) | New animal added to Index | Page-stamp + sparkle | 0.8 s | No | 0.45 UI / Mid | | Must | new item unlocked, collection add chime, sticker stamp |
| 92 | AnimalCry_<species> (existing: Wobblechick; NEW others) | Reveal animal cry (optional; reuse ~6 families: bird, cat, dog, reptile, aqua, fantasy) | Tiny cute noise | 0.5 s | No | 0.4 SFX / Low | 0.2 s after reveal | Should | cute chick peep, baby animal squeak, cartoon animal cry |

## H. Cash, upgrades, progression
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 93 | CashTick / Cash (existing) | "+$N" pop over a pen, income tick | Soft coin tink | 0.15 s | No | 0.35-0.5 UI / Low | Within 40 studs; max 3/s | Must | coin tink, cash tick, coin collect soft |
| 94 | CashBigClaim NEW | Claim offline earnings / Sell / CLAIM ALL | Coin shower cha-chingggg | 1.2 s | No | 0.5 UI / High | Duck music | Must | coin shower, cash register ka-ching, money claim |
| 95 | UpgradeBuy (existing) | Any upgrade / purchase buy | Satisfying ka-chunk + sparkle | 0.6 s | No | 0.5 UI / High | Confetti x20 sync | Must | purchase success, upgrade buy chime, level up short |
| 96 | UpgradeMax NEW | Upgrade reaches max | Bigger power-up flourish | 1 s | No | 0.5 UI / High | | Should | power up big, upgrade complete fanfare |
| 97 | LevelUp (existing) | Level up / unlocked stage | Rising happy arpeggio | 1 s | No | 0.5 SFX / High | | Must | level up arpeggio, achievement unlocked |
| 98 | RebirthStart NEW | Press Rebirth (confirm) | Winding-up swirl | 1.2 s | No | 0.5 SFX / High | Flash max 0.15 s | Must | rebirth magic swirl, power build up, transformation |
| 99 | RebirthBlast NEW | Rebirth completes | Big sparkly WHOOSH-BOOM then shimmer | 2 s | No | 0.6 SFX / High | Full music duck; confetti | Must | transformation burst, big magic explosion cartoon, ascension |
| 100 | RebirthSkip NEW | Skip-rebirth Robux buy | UpgradeBuy family + sparkle | 0.7 s | No | 0.5 UI / High | | Should | premium purchase chime, shiny sparkle |
| 101 | IndexClaim NEW | Index Collect-N reward claimed | Treasure chest pop + sparkle | 1 s | No | 0.5 UI / High | | Must | chest open sparkle, reward claim, treasure |
| 102 | IndexClaimAll NEW | CLAIM ALL | Bigger chest + coins | 1.4 s | No | 0.55 UI / High | | Should | big reward claim, coins and sparkle |
| 103 | ProgressFill NEW | Index progress bar fills | Rising slide tick | 0.5 s | No | 0.25 UI / Low | | Nice | progress fill, loading bar rise |
| 104 | QuestDone NEW | Daily quest completed | Short success ding | 0.5 s | No | 0.45 UI / Mid | | Should | task complete check, quest done ding |
| 105 | DailyClaim NEW | Daily reward claimed | Cheery gift unwrap + chime | 1 s | No | 0.5 UI / High | | Must | gift unwrap, daily reward chime, present open |
| 106 | StreakUp NEW | Daily streak increases | Flame whoosh + ding | 0.7 s | No | 0.4 UI / Mid | | Nice | streak fire ding, combo up |

## I. Wheel, gifts, events, purchases
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 107 | WheelTick NEW | Pointer passes a peg (ticks slow as wheel slows) | Single wooden tick | 0.05 s | No | 0.3 UI / Low | 1 per peg, max 1 per frame | Must | wheel of fortune tick, peg tick, ratchet slow |
| 108 | WheelSpinStart NEW | Spin pressed | Whoosh + wind-up | 0.5 s | No | 0.4 UI / Mid | | Should | wheel spin start whoosh |
| 109 | WheelWin NEW | Wheel lands on a prize | Jackpot-style bell + cheer | 1.5 s | No | 0.55 UI / High | Duck music; confetti | Must | wheel win jingle, prize jackpot bells, slot win |
| 110 | WheelBig NEW | Top prize | Bigger jackpot (cartoon) | 2.5 s | No | 0.6 UI / High | | Should | jackpot win big, party celebration |
| 111 | GiftReady NEW | Playtime gift becomes CLAIM! (glimmer) | Soft twinkle chime | 0.8 s | No | 0.35 UI / Mid | Once per gift | Should | gift ready twinkle, sparkle notification |
| 112 | GiftClaim NEW | Playtime gift claimed | Unwrap + sparkle (DailyClaim family) | 1 s | No | 0.5 UI / High | | Must | present open sparkle, claim reward |
| 113 | EventStart_Gold NEW | Gold event starts | Shimmering golden bell swell | 2 s | No | 0.45 SFX / High | Banner slide sync | Must | gold shimmer swell, treasure bell, magic gold |
| 114 | EventStart_Toxic NEW | Toxic event starts | Bubbling goo glorp + silly synth | 2 s | No | 0.45 SFX / High | | Must | toxic bubbling, slime gloop, poison cartoon |
| 115 | EventStart_2xHatch NEW | 2x hatch event starts | Upbeat ding-ding x2 + power-up | 1.8 s | No | 0.45 SFX / High | | Must | double bonus chime, 2x power up, bonus round |
| 116 | EventEnd NEW | Event ends | Soft descending chime | 1 s | No | 0.3 SFX / Mid | | Should | event over soft chime, power down gentle |
| 117 | EventBedLoop NEW | While an event is active | Subtle shimmer pad | 4 s seamless | Yes | 0.08 Ambience / Low | Optional | Nice | shimmer pad loop, magic ambience |
| 118 | MysteryEggAppear NEW | Mystery egg offered | Sparkly ooh? riser + pop | 1.2 s | No | 0.45 SFX / Mid | | Should | mystery box appear, question mark pop, surprise |
| 119 | MysteryEggOpen NEW | Mystery egg opens | Crack + surprise whoosh | 1 s | No | 0.5 SFX / High | Hands off to the rarity reveal | Should | surprise reveal, mystery open |
| 120 | PurchaseRobux NEW | Robux purchase granted | Premium ka-ching + sparkle + chime | 1.5 s | No | 0.55 UI / High | Duck music | Must | purchase complete sparkle, premium chime, shop success |
| 121 | PurchaseFail NEW | Purchase cancelled / failed | Soft low note | 0.4 s | No | 0.35 UI / Mid | Error family | Should | cancel soft, error blip gentle |
| 122 | OfferPulse NEW | Side offer (Starter Pack, X2 Speed) attention pulse | Small sparkly tinkle | 0.4 s | No | 0.2 UI / Low | Max once per 30 s | Nice | shiny tinkle, shop sparkle small |
| 123 | SkinEquip NEW | Equip a skin / UFO | Magical swish-clink | 0.5 s | No | 0.45 UI / Mid | | Should | equip item, armor equip clink cartoon |

## J. Ambience (hub + 8 zones)
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 124 | AmbHub NEW | In the hub | Cheerful outdoor bed: breeze, birds, little fair chatter | 30-60 s | Yes | 0.4 Ambience / Low | Fades out on board over 1 s | Must | cartoon park ambience, birds and breeze loop, happy farm ambience |
| 125 | AmbHubFx NEW | Random hub one-shots | Sparse birds, small bell (6-10 variants) | 1-2 s | No | 0.2 Ambience / Low | Random every 8-20 s | Nice | single bird chirp, small bell ding |
| 126 | AmbFarm NEW | Pip Pasture | Meadow wind, far cows/chickens | 30 s | Yes | 0.4 Ambience / Low | Crossfade 1 s at ZonePass | Must | farm ambience, meadow wind, barnyard loop |
| 127 | AmbForest NEW | Mossy Hollow | Rustling leaves, crickets, far owl | 30 s | Yes | 0.4 Ambience / Low | | Must | forest ambience, crickets night forest, leaves rustle |
| 128 | AmbDesert NEW | Sunny Dunes | Hot dry wind, sand hiss, soft hawk | 30 s | Yes | 0.4 Ambience / Low | | Must | desert wind ambience, sand dune loop, dry wind |
| 129 | AmbFrozen NEW | Frosty Peaks | Soft icy wind, snow crunch, glassy chimes | 30 s | Yes | 0.4 Ambience / Low | | Must | blizzard wind loop, snow ambience, ice cave chimes |
| 130 | AmbDino NEW | Stomp Valley | Far dino calls, lava bubbles | 30 s | Yes | 0.4 Ambience / Low | | Must | prehistoric ambience, volcano valley loop, jurassic jungle |
| 131 | AmbLagoon NEW | Splashy Lagoon | Water lapping, seagull, bubbles | 30 s | Yes | 0.4 Ambience / Low | | Must | lagoon ambience, ocean waves gentle, seagulls water |
| 132 | AmbJungle NEW | Tumble Jungle | Tropical birds, drips, insects | 30 s | Yes | 0.4 Ambience / Low | | Must | jungle ambience, rainforest birds, tropical loop |
| 133 | AmbCandy NEW | Sugarpop Land | Music-box tinkle bed, bubbly pops | 30 s | Yes | 0.4 Ambience / Low | | Must | candy land ambience, music box loop, whimsical sparkle ambience |

## K. Music
| # | Key | Trigger | Style | Dur | Loop | Vol / Prio | Layering / timing | Priority | Search terms |
|---|---|---|---|---|---|---|---|---|---|
| 134 | HubMusic (existing; id 0) | In the hub | Happy bouncy ukulele/marimba toy-box tune, 100-110 bpm, relaxed | 90-150 s | Yes | 0.45 Music / Low | Fades 1 s on board | Must | happy kids game music loop, marimba ukulele cheerful, casual game theme |
| 135 | RunMusic (existing; id 0) | Flight + extraction | Adventurous upbeat synth + drums, 120-130 bpm | 90-150 s | Yes | 0.45 Music / Low | Crossfade 0.6 s with hub | Must | adventure game music loop, upbeat flying music, cartoon adventure |
| 136 | EscapeMusic (existing; id 0) | Chase (guardian emerges) | Tense but fun, 140-150 bpm drums + bass, silly-urgent, no horror | 60-90 s | Yes | 0.45 Music (+3 dB in danger) / Low | Crossfade 0.6 s; ducks run music | Must | chase music cartoon, fast action loop kids, escape theme upbeat |
| 137 | MusicWin NEW | After safe | Resolving major chord outro | 3 s | No | 0.45 Music / Mid | After SafeStinger | Should | victory music short, resolve outro |
| 138 | MusicLose NEW | After caught | Gentle sad resolve | 2.5 s | No | 0.4 Music / Mid | | Nice | sad outro short, gentle fail music |
| 139 | MusicHatchRoll NEW | Hatch cinematic (optional) | Light drum roll swell | 2 s | No | 0.4 Music / Mid | Match crack beats | Nice | drum roll short, suspense build cartoon |

## Mixing rules
- Max simultaneous one-shots: 8 (`SFX_RULES.MAX_ONESHOTS`). Beyond 8, drop Low first, then Mid; never drop High. Loops (music, ambience, engine, wings) do not count toward the 8 but max 6 loops at once.
- Cooldowns: 0.04 s default; Click/Tick 0.1 s; CashTick max 3 per second; WheelTick max 1 per frame.
- Pitch jitter +-5% on repeatable sounds (clicks, ticks, cash); none on stingers, fanfares, roars.
- Music ducking: when the chase starts, EscapeMusic crossfades in over 0.6 s and RunMusic ducks (0.3 s in); any fanfare (Epic+ reveal, safe, wheel win, rebirth, milestones) ducks music 30% for 2.5 s (`FANFARE_DUCK`). In danger range EscapeMusic +3 dB.
- Chase ambience: drop ambience to 40% during the chase so roars and pulses read; restore over 1 s after safe/caught.
- Roar/screech are High and always audible; chase pulses (Close 0.2, Danger 0.35) stay under the roar.
- Phone volume: design for tiny phone speakers and earbuds. Keep content in 300 Hz to 6 kHz; sub-bass-only sounds (GroundRumble) need a mid "crunch" layer. Normalise SFX peaks near -6 dB and music near -14 LUFS; the player Sounds/Music sliders in Settings are the master. Fix hot assets by lowering Vol in config, not by re-editing the asset.
- Loudness tiers: UI under 0.5, music 0.45, ambience 0.4, hero moments (Legendary+ reveals, rebirth, roars) loudest at 0.6.
- 3D (positional) sounds only: wings, egg wobble, circle hum. Rolloff 20-200 studs. Everything else non-positional.
- Safety: kid-friendly, no pain screams or horror; no spiky loud assets; every chosen asset must be public/usable in this place (check IsLoaded once in Edit); no ids are listed here.
- Accessibility: every important sound has a visual twin (banner, shake, confetti); respect ReducedMotion; never make audio the only guardian warning.

## Counts
Total rows: 139. Must: 80. Should: 41. Nice: 18. Rows with a NEW key: 78 (the rest already exist in C.SFX; existing keys with Id 0 still need an owner asset: 8 GuardianScreech, GuardianWings, Hub/Run/EscapeMusic). Distinct assets needed: Must set is the minimum for a complete game.
