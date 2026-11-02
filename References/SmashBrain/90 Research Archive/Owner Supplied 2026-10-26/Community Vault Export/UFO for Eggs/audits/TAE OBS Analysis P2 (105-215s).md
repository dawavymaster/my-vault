> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
updated: 2026-10-23
source: "C:\Users\<user>\Videos\OBS\2026-10-23 20-15-06.mp4" (part 2 = 105-215 s)
seat: research (read-only, no code edits)
---
# TAE OBS Analysis P2 (105-215 s)

**Method (VERIFIED):** ffmpeg frames at 2 fps (220), scene cuts (`gt(scene,0.25)`: 108.0, 109.2, 120.5, 121.3, 132, 151, 170, 207.1, 209.0 s), 10 fps bursts at 105-109, 117-122, 132-142, 150-151, 169-171, 176.5-182 (hatch), 204-214. Full-res stills for HUD measuring. Frames in scratchpad `tae_obs\p2\`.
**Audio (VERIFIED):** the whole recording's audio track is silent (volumedetect mean = max = -91 dB, silencedetect = 0-110 s silent). OBS did not capture game audio, so **no music / SFX timing can be taken from this video**. Ask the owner to re-record with "Desktop Audio" on if sound timing is needed.
**Ours compared with:** V100_P1_01-80, V98/V99 shots, ORDER 2026-10-23, DECISIONS.md, code grep (UfoHatch, UfoHotbar, UfoPlace, UfoPetsPanel, UfoWheel, UfoStands, UfoUIWindow, UfoConfig).
**Reference frames saved:** `Reference Images\UFO for Eggs\obs\TAE_107s_hud_hotbar_carry_egg.jpg`, `TAE_110s_playtime_window.jpg`, `TAE_118s_rebirth_window.jpg`, `TAE_133s_growing_eggs_panel.jpg`, `TAE_141s_egg_placed_no_ghost.jpg`, `TAE_143s_wheel.jpg`, `TAE_151s_shop_halloween.jpg`, `TAE_177s_e_hatch_prompt.jpg`, `TAE_179s_hatch_glow.jpg`, `TAE_180s_hatch_reveal_common.jpg`.

## Timeline of this part
| s | What happens |
|---|---|
| 105.0-105.5 | "Throw Strength" window (opened by the green pencil next to Power) closes. **Owner removed the pencil - not copied.** |
| 106-107.5 | Walks in own pen holding a Common Egg in both arms (hotbar slot 9 selected). |
| 108-109 | Taps the green "+" by Friend Boost -> Roblox's own Invite Friends sheet. |
| 110-116.5 | Playtime window: claims 3 ready rewards one by one, scrolls the strip, closes. HUD tile "CLAIM!" becomes the countdown "8:39". |
| 117.5-120 | Rebirth window (slides up from the bottom), reads it, closes. |
| 121.5-131.5 | Index: scrolls Normal page, clicks every tab (Gold, Diamond, Ruby, Toxic, Rainbow, Inverted, Shark Event, Halloween). |
| 132.5-139 | Growing Eggs side panel: READY! row, presses the green play button -> "Hatching..." -> 137.5 "You hatched a Gold Owl! (x2 cash)" while he is running across the map -> list empty -> panel slides out right. |
| 140.3-140.4 | Back in pen, holding a Common Egg: one click on the floor -> egg appears at that spot instantly, timer "5s". No ghost, no drop animation. |
| 142.5-150.2 | Spin wheel: slides up, Spin (1), ~5.5 s spin, lands $18k, toast + "+$18k" flies out, wheel slides down by itself. |
| 151-169.5 | Shop: one long vertical scroll through every section, back to the top, closes. |
| 170-177.6 | Walks to the egg ("Egg / Ready!"), holds the "E Hatch" prompt. |
| 177.7-180.0 | Hatch: the egg glows white, the glow swells and pulses (~2.3 s). |
| 180.0-180.4 | White flash, a ground shockwave ring, white cube shell bits scatter, the Cat stands there; "COMMON / Cat" reveal text + toast "You hatched a Common Cat!". |
| 180.5-185 | The Cat wanders in the pen with "+$3" pops. Walks out past the EQUIP BEST ANIMALS pad and Upgrade Pen sign. |
| 186-204 | Hub walk: orange owner name board, Halloween portal ("Hold E to travel!"), Safe Zone, stalls, Fuse Machine, Free Rewards, leaderboards. |
| 205-206.5 | Free Rewards chest ring -> "Fuse Reward" FREE Gift window (Like + Join Group). |
| 207-208.5 | Fuse Machine ring -> Fuse Machine window. |
| 211-214.5 | Sell ring (nothing opens when holding nothing), then Speed Upgrade ring -> "Upgrades" window with one row. |

## Ranked differences
Confidence: H = seen clearly in frames + checked in our code/shots, M = seen but our side not checked in Studio, L = partly guessed.

| # | Timestamp | TAE does (exact detail) | We do | Fix | Likely file | Conf |
|---|---|---|---|---|---|---|
| 1 | 177.6-180.4 | **Hatch is short and the camera never moves.** Prompt done -> egg glows white at once, the glow swells into a soft white ball and pulses for ~2.3 s -> one bright flash + a white **ground shockwave ring** + 6-8 **white cube shell bits** scatter -> pet standing at 180.3. About **2.6 s total**. No FOV change, no camera punch, no full-screen flash, no slow-mo for a Common. | C.HATCH.ANIM = 4 s (clamped 3-5), wobble build-up, FOV creep-in (FOV_IN 2-10), camera punch, screen flash by rarity (UfoHatch L115-131). | Set ANIM to 3 (the owner floor), make Common-Rare a white swell glow then flash + flat ground ring + white cube bits; drop FOV creep / punch / screen flash for Common-Rare (keep the bigger show for Legendary+). | UfoConfig C.HATCH.ANIM; UfoHatch (P.crack, FOV_IN, FLASH) | H |
| 2 | 180.1-182.5 | **Reveal text:** rarity word ("COMMON", light grey, chunky, black stroke) over the pet name ("Cat", ~2x bigger, grey for Common) appears next to the pet, holds ~2 s, fades. Plus a top-centre toast in **green** "You hatched a Common Cat!" (y ~190 px at 1080p, under the offline line). The pet's own tag "Normal / Cat / Common / +3/s" shows at once. | Big name text TEXT_PX 52-88 + rarity ladder; toast exists. UNVERIFIED in Studio after E2. | Match: two lines (rarity small caps on top, name big), rarity colour, ~2 s hold; toast text exactly "You hatched a {Rarity} {Name}!"; add "(x2 cash)" for a mutation (137.5: "You hatched a Gold Owl! (x2 cash)"). | UfoHatch (reveal ladder), UfoPlot toast | M |
| 3 | 133-137.5 | **Growing Eggs panel can hatch remotely:** each row = egg picture tile + wide green **READY!** bar + square green **play button**. Press it -> bar reads "Hatching..." -> ~2.5 s later the egg hatches in the pen even though the player is far away. Empty list text: "No eggs growing -- place one on your plot!". | Rows have "Claim" (green, 160 px) + "Claim All"; owner E2 says walk up + hold E. | Keep E2 (walk up + hold E) as the main way. Owner question only if wanted: TAE also lets you hatch from the panel. Copy the row look (READY! bar + play button) and the empty-list line. | UfoPetsPanel drawEggsPage | H |
| 4 | 133 | **Growing Eggs panel look:** docked right, next to the egg / paw / Spin column, ~33% W x 55% H; header = light beige stud plate, "Growing Eggs" white chunky + black stroke, **orange "Grow All" button in the header right**; body = dark slate stud plate; a red square **">"** tab on the panel's left edge closes it; it slides out to the right (139.0). | "Grow All!" is a separate Robux bar at the bottom of the page; header has Claim All. | Move Grow All into the header (orange, right side); add the red ">" close tab; slide in/out from the right. | UfoPetsPanel (headR, drawGrowAll) | H |
| 5 | 140.3-140.4 | **Placing:** with the egg slot held, ONE click on the pen floor -> the egg is simply there next frame at the clicked spot, the slot leaves the hotbar, hands empty. No ghost, no drop / bounce tween, no toast. The egg shows "Egg" + clock icon + "5s", the egg size "1.12x" small on the egg. | UfoPlace.tap: no preview (matches). DECISIONS line 2026-10-23 still says "shows a ghost" - stale text. | Keep as is; fix the stale DECISIONS line. Check in Studio that no drop tween / toast plays on a good place. | DECISIONS.md, UfoPlace | H |
| 6 | 140.4, 170 | **Grow time + egg label:** Common egg grows **5 s**. Label above the egg is just **"Egg"** (grey, chunky) + a clock icon + timer, then **"Ready!"** (big green, black stroke) and the default "E Hatch" prompt under it. | Common = 8 s (C.HATCH.SECONDS); label "Common Egg" in rarity colour / timer -> "Ready!". | Common 8 -> 5 s (TUNING). Label: "Egg" + clock icon + timer; "Ready!" green. (Rarity can stay as colour.) | UfoConfig C.HATCH.SECONDS; UfoPlot L622-665 | M |
| 7 | 107.5, 133 | **Hotbar:** bottom centre, slot 1 = red X "UNEQUIP", then one square per item (~60 px at 1080p, dark see-through, rounded, number top-left white), egg picture, **size multiplier under it** ("1.57x", "20x", "8.99x"), the held slot gets a **white outline**; grows to 10 slots (numbers 1-9, 0). | UfoHotbar: same idea, no border (owner correction), held = less see-through + bigger, no UNEQUIP slot. Not in any V100 shot. | Keep the owner's no-border rule. Consider the "UNEQUIP" slot 1 (red X) - one tap to empty hands. Take a Studio shot to verify. | UfoHotbar | M |
| 8 | 142.4-150.2 | **Wheel:** slides up from the bottom (~0.1 s), red X top-right of the wheel; under it 3 buttons: blue "R$18 / +3 Spins!", green "Spin (1)" (turns into "23h 59m 59s"), rainbow "MEGA DEAL R$81 / +9 Spins!". Spin ~5.5 s. Result = green toast "You got $18k cash!" + a cash icon "+$18k" flying out of the wheel; **no result card**; the wheel slides down by itself ~0.7 s later. | V100_39: a green "You got $47.5K" card covers the wheel centre; wheel stays open. | Replace the card with the toast + flying "+$X" icon; auto-close the wheel ~0.7 s after the result (slide down). | UfoWheel L191 (card), L245 (toast) | H |
| 9 | 117.5, 142.4, 150.2, 139 | **Window open / close:** centre windows **slide up from the bottom** (one frame low at 117.5, in place at 118.0, ~0.15 s) and slide down to close; the right side panel slides in/out sideways. World behind blurred, HUD stays. | Scale 0.85 -> 1 (Back, 0.18 s), close = scale 0.88 + fade 0.12 s (UfoUIWindow L46-68). Blur matches. | Change open to a quick slide-up from below (0.15 s, Quad Out) + close slide-down; side panel slide sideways. | UfoUIWindow (open / close tweens) | M |
| 10 | 212-214.5 | **Speed stand "Upgrades" window:** ONE row only: shoe icon, "+1 Speed", "0 ▶ 1", green "$50" + yellow "R$18" stacked on the right. Blue title bar "Upgrades", red X. Opened by walking into the cyan ring. | 3 rows (Item 1 of 8 / LOCKED / LOCKED) with "+12 / +44 / +82 Speed". | Show only the next level row: icon, "+N Speed", "level ▶ level+1", Cash button over Robux button. Hide LOCKED rows. | UfoStands (menu draw) | H |
| 11 | 107.5 | **Right column icons have no text:** egg (Growing Eggs) and paw (Pets) are bare ~90 px pictures on dark plates; only the wheel has a label "Spin (1)" / "23h 59m". | "Eggs" and "Pets" labels under the icons (V100 all shots). | Remove the "Eggs" / "Pets" labels (keep the stud plates the owner wanted). Ask the owner only if unsure - it is a TAE-first copy. | UfoHud (right column) | M |
| 12 | 117.5-120 | **Rebirth window:** purple title; "Before" / "After" columns; green row x1.5 -> x2 (money), yellow row x1.25 -> x1.5 (power); **one white ▶ arrow between the columns, centred over both rows**; "Rebirth resets your Money and Strength!"; orange progress bar "Power 205 / 2k"; green "Rebirth" + rainbow "Skip R$117". | Two arrows with tiny "Cash" / "Thrust" labels; text "Resets Cash, Thrust + Speed. Pets stay!" (V100_51). U4 redid it - check. | One centred ▶ arrow, no tiny labels (row colour = what it is); line "Rebirth resets your Money and Thrust!" | UfoRebirth | M |
| 13 | 110-116.5 | **Playtime:** cyan title "Playtime" + green "Skip All" + red X; horizontal strip of cards (header Ready! / Claimed (purple for a pet card) / timer; picture; green Claim / grey Claimed / grey Locked); under the window "A reward is ready to claim!" then "Next reward: 8m 39s". Claimed cards stay in the strip. HUD tile text "CLAIM!" -> countdown. | V100_36 matches closely. | None (keep). | UfoHud | H |
| 14 | 121.5-131.5 | **Index:** left tab column with coloured words (Gold yellow, Diamond cyan, Ruby red, Toxic green, Rainbow, Inverted, Shark Event, Halloween), selected tab = bright green; title "Index: Normal"; 3-col cards, found card = picture + green "$500" chip; "Collect 25 Normal Animals For +25% Money Boost!"; bar "4/25 Collected"; green "CLAIM ALL: $170.5k" UNDER the window. | V99 index matches (Claim chip, bar, CLAIM ALL under). | None. | UfoIndex | H |
| 15 | 151-169.5 | **Shop:** one long vertical scroll, no tabs, section headers with small icons (Halloween, Halloween Boosts, Candy, Exclusives, Gamepasses, Booster Packs, Money); bundle rows show the crossed price + "SAVE R$224". Title bar yellow-green stud gradient, purple "Gift(soon)", red X. | DECISIONS 2026-10-18: one scroll like TAE; S1 (95e88d8) added "tabs/sections". | Make sure S1 kept ONE scroll with headers (tabs only as jump buttons, if at all). | UfoShop | M |
| 16 | 211-212 | **Stalls open by walking into a floor ring** (red "Sell", cyan "Speed Upgrade", yellow "FREE REWARDS", magenta "Fuse Machine 0/3"); no prompt. | UfoStands rings exist (circles + radius). | None; verify each ring opens on touch. | UfoStands | M |
| 17 | 205-208.5 | **Free Rewards** window title "Fuse Reward"(sic) purple: left = pet picture "Llama $70/s" + "+1 WHEELSPIN", right = "Requirements: 1. Like the Game! 2. Join the Group", green "Claim!". **Fuse Machine**: "Bring 3 same Pets to Fuse", "Combines your 3 pets -- sometimes even better!", 3 "Empty" slots with green "+", pipes into a silhouette, green "3 Pet Left"; a small side card shows 3 pets = 1 with "OK!". | UfoFreeRewards / UfoFuse exist; no fresh shot in V99-V100. | Studio shot + side-by-side check. | UfoFreeRewards, UfoFuse | L |
| 18 | 140, 186.5 | "You make $40.8M Offline A Day!" white, top centre (y ~125 px) while inside your pen; gone as soon as you leave (186.5). | U3 done (8bafba6). | None; verify fade on leave. | UfoPlot | M |
| 19 | 180.5-185 | Pets wander in the pen, each income tick pops a small green "+$3" above the pet. Tag stack: mutation (Normal / Gold / Diamond coloured), name, rarity (coloured), "+3/s". | P1/P2 done; tags similar. | None; verify "+$" pop is above the model (P2). | UfoPlot, UfoPetWalk | M |
| 20 | 108 | Friend Boost "+" opens Roblox's Invite Friends sheet. | PromptGameInvite present (UfoHud / UfoSocial). | None. | UfoHud | H |
| 21 | 186-204 | Hub: big orange name board with the owner's name over each pen entrance; portal labels "HALLOWEEN WORLD / Ends in 7d 20h 42m / Hold E to travel!" (pink + white, chunky); "Safe Zone" painted on the ground; yellow event sign "Gold Event in: 42:00". | Our hub has its own map (owner: keep the map style). | None (map is ruled). Note only. | - | L |

## Not copied on purpose (owner rulings)
- **Slow Mode toggle** (left HUD, red knob) - owner 2026-10-19: "dont add that".
- **Power pencil -> Throw Strength window** (105 s) - the pencil is an owner removal.
- **Overhead "1.12x / Common Egg" text while carrying** (107.5) - owner removed overhead egg text.
- **Mailbox "Give Feedback!" prompt at the pen** (140.3) - Mails removed.

## HUD measurements (1920x1080, TAE)
- Left 2x2 tiles ~125 x 125 px at x 18-290, y 415-688 (Shop, Index with red "!" badge, Rebirth, CLAIM! / timer). Label white chunky + black stroke at the tile bottom.
- Stats bottom-left, ~40 px text: "Speed: 25" cyan (shoe), "Power: 205" orange (arm), "Money: $36.5M" green (cash), "Friend Boost +0%" white with a green "+" button. y 860-1065.
- Right column x 1785-1880: egg y 385-475, paw y 490-575, wheel y 595-715 + "Spin (1)" label.
- Rotating offer top-right x 1680-1880, y 130-290 (Starter Pack 3x / Pro Pack 5x / X2 Speed 5 min / event egg), changes every few seconds.
- Toasts top-centre: offline line y ~125 (white), event toast y ~190 (green / yellow).
- Hotbar bottom-centre y 1015-1075, slots ~60 px, gap ~5 px.

## Not checkable here
- Sound: recording is silent (see top).
- Exact hold time of "E Hatch": the prompt was already showing before he walked up; the hold end is 177.6 s but the start is not visible.
- Walk speed: "Speed: 25" in TAE is the stat at upgrade level 0 (stand sells "+1 Speed" steps for $50); no clean straight run to time it.
