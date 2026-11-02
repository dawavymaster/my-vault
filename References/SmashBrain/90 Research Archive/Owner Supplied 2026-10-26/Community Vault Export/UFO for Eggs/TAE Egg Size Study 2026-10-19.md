> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TAE Egg Size Study 2026-10-19

Owner question: is our egg multiplier / size feel accurate to Throw an Egg (TAE), and why does TAE feel more rewarding?

Method: ffmpeg 1 fps and 0.5 fps contact sheets, then dense 1.5-4 fps frames around landings. Sources are the local TAE videos in `.tools\StackForEggs\ref_video\`.

## Which videos are TAE (checked by frame sheets and subtitles)
| Video | TAE? | Evidence |
|---|---|---|
| 6BCVoVnAsJI | YES (owner-confirmed) | throw, "Common Egg 6.04x", "Divine Egg 1x / 0.61x", tsunami chase |
| RTp20KKQMsM | YES (owner-confirmed) | throw zone, egg multiplier, chase |
| 2j-DaAwy3hc | YES | "Go to the throw zone", "Common Egg 1.86x", "NEW RECORD" |
| UJIj0eVe2Uc | YES | "Throw" button, "Common Egg 6.04x" / "Rare Egg 1.66x" |
| f1Zx_o7UOi8 | YES | "Go to the throw zone", "Common Egg 0.49x", subtitle "we'll do the egg" |
| noxC-QjtvpY | YES | subtitle "Today I'm playing throw an egg"; darker grade, "Upgrades" panel |
| TJhMsIn06VQ | NO | weights / Trails / Rebirth game, no egg throw |

## What TAE shows for size and multiplier (6BCVoVnAsJI, measured)
- **Where:** a billboard over the egg. The egg name sits on top ("Divine Egg", "Common Egg") in the rarity colour, and the multiplier sits under it as "x.xx" with a suffix form ("0.61x", "1x", "6.04x").
- **Colour:** the multiplier is lime green at small values. Big values go gold or cream. Tier names in the name line also show colour.
- **Count-up:** the count is short. In frames at 4 fps the label goes from "1x" pop to the final "0.61x" in about 0.5 s and then holds. No slow count from 1 to 0.61 is visible in the sample. ONE egg only: UNVERIFIED for other sizes.
- **Hold:** the final number holds about 1.5-2 s while the egg is in the air and the guardian chase starts ("Extra Fast" speed word appears under the chase cam).
- **Distance:** a metres counter sits at the bottom centre ("480m", "1,162m", "was 67m" with "NEW RECORD!"). The NEW RECORD banner appears on long throws.
- **Value range seen in the sampled 10 min:** about 0.49x to 6.5x (examples: 0.49x, 0.61x, 1x, 1.49x, 1.66x, 1.86x, 6.04x, 6.50x). Common eggs reached 6x. Sample only; big values (37x etc.) are not seen in the 10 min sampled.
- **Frequency:** big (>=5x) values appeared several times in ~10 min. ASSUMED: roughly 1 in 5-10 landings in TAE show a 5x+ label, from this sample. UNVERIFIED over a long run.
- **Egg physical scale:** the egg visibly grows and lands big on screen as the multiplier rises. The "1x" egg is about the same size as a 0.61x egg in the frame; the size is shown mainly by the label.
- **Feedback chain after landing:** white/gold burst on touchdown, a "NEW RECORD!" banner for long throws, then the guardian chase with a speed word ("Normal", "Fast", "Very Fast", "Extra Fast") and a bright beam at the landing spot. Total from landing to chase cam: about 2 s.
- **Sounds:** not checkable from the frames.

Frames: `C:\Users\<user>\Notes\Roblox\Reference Images\UFO for Eggs\TAE size\`
- ![Divine Egg 1x, NEW RECORD 1,162m](../Reference%20Images/UFO%20for%20Eggs/TAE%20size/TAE_6BCV_t371_3_divine_egg_1x_new_record.jpg)
- ![Count-up sheet, 4 fps crop, Divine Egg 1x to 0.61x then Extra Fast](../Reference%20Images/UFO%20for%20Eggs/TAE%20size/TAE_6BCV_count_369_4fps_crop.jpg)
- ![Run climb with 480m counter](../Reference%20Images/UFO%20for%20Eggs/TAE%20size/TAE_6BCV_t369_3_run_climb.jpg)
- ![Extra Fast chase view](../Reference%20Images/UFO%20for%20Eggs/TAE%20size/TAE_6BCV_t421_3_extra_fast_chase.jpg)
- ![Chase view t430](../Reference%20Images/UFO%20for%20Eggs/TAE%20size/TAE_6BCV_t430_7_chase_view.jpg)
- ![Next throw t441](../Reference%20Images/UFO%20for%20Eggs/TAE%20size/TAE_6BCV_t441_3_next_throw.jpg)
- Contact sheets: `TAE_6BCV_dense_368_1p5fps.jpg`, `TAE_6BCV_sheet_360_420.jpg`

## What we do (code read, 2026-10-19)
- **Size tiers** (`C.EGGS.Sizes`, UfoConfig): Small 20 (0.80-0.95), Normal 64 (0.95-1.15), Large 12 (1.15-1.60), Huge 3.2 (1.60-3.0), Giant 0.65 (3-10), Titan 0.13 (10-30), Colossal 0.02 (30-100). Chance of >=1.6x = 4%; >=3x = 0.8%; >=10x = 0.15%.
- **Mult:** `UfoMath.sizeMult` returns the rolled SizeX (2 decimals) if it is in the tier's range.
- **Count-up** (`C.EMERGE` + `C.extractPlan`): COUNT_AT 1.6 s, count length 1.5 s (mult 0.8) to 4.5 s (mult >=1.8), linear between SIZE_LO / SIZE_HI, COUNT_FROM 0.5, COUNT_EASE 2.2, HOLD 0.8 s, SHOT 1.8 s. First run: COUNT_AT 0.8, HOLD 0.4, COUNT_MAX 2.1.
- **Client label** (UfoRun.luau ~1345-1520): BillboardGui "EggTag" on the egg. Name 44 px, number 56 px, lime -> gold -> cream, UIScale pop at 10 / 25 / 50, tick sound pitch 1 -> 1.5.
- **Escape tag:** `EggRunTag` (UfoEscape.luau:226) keeps "<Rarity> Egg N.NNx" over the UFO for the whole run.
- **Distance counter:** bottom centre; NEW RECORD removed on 2026-10-17 by owner rule.

## Gap table
| Area | TAE (sampled) | Ours | Gap | Fix (numbers) |
|---|---|---|---|---|
| Count-up length | short, ~0.5 s visible climb then hold (1 egg, ASSUMED general) | 1.5-4.5 s count | we are 3-9x slower | COUNT_MIN 1.5 -> 0.5, COUNT_MAX 4.5 -> 1.2 |
| Count start | pops at "1x" | starts 0.5, count to size | minor | keep COUNT_FROM 0.5 but hold label at 1.00x until 0.2 s |
| Hold on final number | ~1.5-2 s | 0.8 s | short | HOLD 0.8 -> 1.5 s |
| Chase start | shot right after hold, speed word shows | COUNT_AT 1.6 + count + hold + SHOT 1.8 = 5-8 s | too long before chase | COUNT_AT 1.6 -> 0.6; SHOT stays 1.8 |
| Value range | common eggs to ~6x, 0.49x low | Normal is 0.95-1.15 (never above 1.15 unless Large+) | our common eggs never feel big | see fix 3 |
| Big-value frequency | 5x+ seen often on common eggs (ASSUMED ~1 in 5-10 landings) | >=3x = 0.8% | far too rare | see fix 3 |
| Label colour ramp | lime -> gold for big values | lime -> gold -> cream over the count | ok | add 10x+ gold name glow |
| Celebration for big sizes | burst, beam, NEW RECORD on long throws | pop at 10/25/50 only | no reward burst for >=5x | add a gold ring + burst at >=5x, SFX on the final number |

## Is our size accurate to TAE?
No, not in the feel. The mechanics (a size tiered label on the egg, count to a final multiplier, guardian chase after) are copied. The value distribution is far too tight for common eggs and the count-up is 3-9x too slow, so the moment lasts longer and feels less rewarding. ASSUMED from one clip: the TAE distribution has a much fatter tail than our 0.8% for >=3x.

## Top 5 changes (proposed; NOT applied, reference study only)
1. Count-up: COUNT_MIN 1.5 -> 0.5, COUNT_MAX 4.5 -> 1.2, COUNT_AT 1.6 -> 0.6 (UfoConfig C.EMERGE). Cuts the extraction timeline from ~5-8 s to ~3-4 s.
2. Hold: HOLD 0.8 -> 1.5 s on the final number before the shot.
3. Size odds: add a "Mega" tier (Min 5, Max 12, Weight 0.6) and move 1.5% of Normal weight so common eggs sometimes show 4-6x. ASSUMED target: >=3x about 3-5% of eggs, >=5x about 1%. Owner to rule on the numbers (TUNING first).
4. Big reward: at mult >=5, gold ring + burst on the final number and a bigger label pop (UIScale 1.5, 0.25 s Back ease).
5. First-run guard: keep COUNT_MAX 2.1 on the first run (already exists) so the new count-up does not feel empty.

Open owner questions (defaults in brackets): big-value odds target [>=3x 3-5%]; NEW RECORD banner back on long throws? [no, keep owner's 2026-10-17 rule].

Honesty labels: frames = VERIFIED (viewed). One-egg timing = UNVERIFIED for general. Frequency and odds = ASSUMED.
