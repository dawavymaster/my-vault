> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
game: all
tags: [reference, decision]
updated: 2026-10-21
status: active
sources:
  - "Design Rules.md (all sections, through 2026-10-21)"
  - "UFO for Eggs/DECISIONS.md, OWNER_OVERHAUL_2026-10-17.md, OWNER_FEEDBACK_2026-10-17b.md, OWNER_FEEDBACK_2026-10-18.md, HANDOFF 2026-10-21.md"
  - "Request History/2026-09-26 … 2026-10-18"
  - "skills: roblox-game-studio, studio-agent-coordination, ufo-for-eggs-dev, reference-game-copy, swoozy-game-template"
  - ".tools/StudioWatch.ps1, .tools/.../AGENT_BRIEF.md, LOOP_PROMPT.md"
---
# Owner Rulings Index

An index of the owner's explicit rulings and preferences: dated, quoted briefly, and linked to the note that holds the full text. **This note doesn't replace those notes.** When two rulings disagree, the newer one for that game wins (LOOP_PROMPT: "the newest owner line in `DECISIONS.md` wins"). Hub: [[Swoozy HQ]] · Process: [[Agent Team and Loop Workflow]] · Words: [[Swoozy Glossary]].

> [!important] Where rulings live
> - **All games, owner taste:** Design Rules (Claude follows these unless the owner changes them).
> - **UFO for Eggs:** DECISIONS (dated log; "(Claude, rule)" entries are Claude's own calls, not the owner's), OWNER_OVERHAUL_2026-10-17, OWNER_FEEDBACK_2026-10-17b, OWNER_FEEDBACK_2026-10-18, status in Owner Feedback Tracker 2026-10-17.
> - **The owner's own words, by day:** Request History.
> - Precedence vs bot research: Grok Bot Studio (owner rules first).

> [!tip] Reading the tables
> Quotes are the owner's words where the source has them in quotes; otherwise a short paraphrase of the source. "Game" names who the ruling applies to. Rulings marked ↺ were later reversed or narrowed: read the row below them.

---

## UI look

| Date | Ruling | Game | Source |
|---|---|---|---|
| 2026-10-02 | **Studs material** on builds; studs on UI "always faint … Never bold". | Anime, Nest, most games | Design Rules Look and feel |
| 2026-10-02 | "Fonts: FredokaOne for ALL UI, menus, buttons and lobby signs" (pixel font on stage signs the only exception). | Anime, Nest, Crab | Design Rules |
| 2026-10-05 | Roll a Lumberjack is "NOT the 'AI look'": no yellow FredokaOne big titles; carved-wood LuckiestGuy. | Lumberjack | Design Rules Roll a Lumberjack |
| 2026-10-09 | Egg VS Egg uses Ball VS Ball's fonts everywhere, "NOT FredokaOne" (owner confirmed). | EvE | Design Rules Egg VS Egg |
| 2026-10-02/03 | Icons: only the owner's Free Icon Pack v3.1, **256px "1st Outline"** (up arrow uses 2nd Outline). | Nest, Crab | Design Rules |
| 2026-10-08 / 2026-10-16 | Icons = Free Icon Pack **2nd Outline 256px**; missing icons drawn in the identical style. | EvE, UFO | Design Rules; DECISIONS 2026-10-16 |
| standing | No z-fighting; decals stick out ≥ 0.03 studs, never flush. | all | Design Rules |
| 2026-10-01 | Portals "simple and polished like the reference, not over the top". | Anime | Design Rules; `PortalBuilder.luau` header |
| 2026-10-04 | Phone HUD = "the SAME layout as PC, just scaled down to fit". | Crab (rule reused) | Design Rules Catch a Crab |
| 2026-10-04 | "screen feels very crowded": keep the screen calm, no offer tiles or popups on the HUD. | Crab | Design Rules Catch a Crab |
| 2026-10-09 | Anything that scales / pops has AnchorPoint (0.5, 0.5): grows from its middle. | EvE (all UI) | Design Rules |
| standing | HUD buttons never under Roblox's top bar; tap targets ≥ 44 px; no buttons in the thumbstick area. | all | Design Rules; swoozy-game-template |
| 2026-10-15 | First UFO map: "very ugly". Every visual change must move toward the reference frames. | UFO | DECISIONS 2026-10-15 |
| 2026-10-16 | UFO menus "look horrible … 'I would leave this game in 5 seconds.'" → Throw an Egg clean style. | UFO | DECISIONS 2026-10-16 |
| 2026-10-17 | Checkered pattern "on ALL FACES of every part". | UFO | DECISIONS 2026-10-17 |
| 2026-10-17 | Remove all floor arrows except tutorial ones; remove claim popups ("claim → money → done"). | UFO | OWNER_FEEDBACK_2026-10-17b items 6, 20 |
| 2026-10-18 | "menu should have no studs": flat menu/window bodies; shop cards flat, buttons keep studs. | UFO | DECISIONS 2026-10-18; Design Rules Shop taste |
| 2026-10-18 | No area too bright: brightness pass on the whole map and UI. | UFO | OWNER_FEEDBACK_2026-10-18 item 56 |

## Lighting and the Studio window

| Date | Ruling | Game | Source |
|---|---|---|---|
| 2026-10-04 | "I also just installed a lighting preset so dont mess with that, make sure that everything compliments the lighting". | Crab (rule reused everywhere) | 2026-10-04; Design Rules |
| 2026-10-06 ↺ | Egg VS Egg lighting is the owner's: never touch it. | EvE | Design Rules Egg VS Egg |
| 2026-10-10 | ↳ Lighting **may** now change to match Ball VS Ball if it looks better. | EvE | Design Rules |
| 2026-10-16 ↺ | UFO: never change Lighting / Sky / post-effects; pick colours that complement the preset. | UFO | DECISIONS 2026-10-16 |
| 2026-10-17 | ↳ Owner exception: events may change sky / weather / atmosphere during the event, then restore the preset exactly. | UFO | DECISIONS 2026-10-17 evening |
| 2026-10-09 | "dont return the roblox studio window to my monitor". | all | 2026-10-09 |
| 2026-10-10 | "i wanna see the project if i click to open it but it shouldnt open randomly" (→ `StudioWatch.ps1`). | all | `.tools\StudioWatch.ps1` header; Claude Technical Notes |
| 2026-10-17 | UFO exception to the two rows above: Studio stays **ON SCREEN** by the owner's request; never minimize or park it. | UFO | DECISIONS 2026-10-17; `AGENT_BRIEF.md`; HANDOFF 2026-10-21 |

## Copying references

| Date | Ruling | Game | Source |
|---|---|---|---|
| 2026-09-26 | "you don't have to copy the exact things i sent from the screenshots you can be original if you want". | Anime | 2026-09-26 |
| 2026-10-08 | "just copy Ball VS Ball straight up, whatever is working right now" (except fake crossed-out prices, rewarding likes). | EvE | Design Rules Egg VS Egg |
| 2026-10-10 | "literally bvb but with eggs, just copy" — no more owner questions about BvB differences. | EvE | Design Rules; reference-game-copy |
| 2026-10-10 | Remove the hatch: "i think its kinda unbalanced so the egg will just be the main thing". | EvE | Design Rules Owner decisions 2026-10-10 |
| 2026-10-11 | Stack For Eggs = "[🦈] Throw An Egg!" copied literally 1:1 (plots, pens, shop, map, HUD). | SFE | Design Rules Stack For Eggs |
| 2026-10-15 | "Wrong game": copy **Steal An Egg**'s look, plot layout and how it works; keep only TAE's zone progress bar. | UFO | DECISIONS 2026-10-15 |
| 2026-10-16 | **Throw an Egg** is the MAIN reference for everything; Steal An Egg only fills gaps. | UFO | DECISIONS 2026-10-16 |
| 2026-10-16 | "analyze many, many videos of Throw an Egg … (ffmpeg), take time". | UFO | DECISIONS 2026-10-16 |
| 2026-10-17 | "use whatever makes sense for our game": copy TAE where it fits, adapt where it doesn't (fit rule). | UFO | DECISIONS 2026-10-17; LOOP_PROMPT §10 |
| 2026-10-18 | "answer all questions based on whatever TAE does and what's best for our game" — Claude decides design questions. | UFO | DECISIONS 2026-10-18 |
| standing | Copy structure, flow and look — never the reference's numbers, names, assets or scripts. | UFO (all) | ufo-for-eggs-dev §1 (master prompt rule 0.2.6) |
| 2026-10-18 | Animals: build our OWN in the style of a paid pack; buying it is a money question. | UFO | OWNER_FEEDBACK_2026-10-18 item 57; DECISIONS 2026-10-18 |

## Publishing and saving

| Date | Ruling | Game | Source |
|---|---|---|---|
| 2026-10-02 | "you save the game for me from now on" — Claude saves (Ctrl+S); the owner republishes. | Anime → all | Design Rules Look and feel |
| 2026-10-03 | "publish it when the review is done" (Claude published Nest / Crab / Lumberjack builds on request until ~2026-10-05). | Nest | 2026-10-03 |
| 2026-10-09 | Save CONSTANTLY: after every install, map rebuild or test; every subagent saves after each step. | EvE → all | Design Rules Egg VS Egg |
| 2026-10-10 | Adopt hooks incl. the **publish guard** ("do 1 and 2"); publish only on the owner's word. | all | 2026-10-10; Claude Technical Notes |
| 2026-10-19 | Tutorial test mode: `UfoFreshTest` TRUE whenever saving; never reset the owner's own profile. | UFO | `AGENT_BRIEF.md` (owner orders 2026-10-19) |
| 2026-10-21 | On publishing UFO: "Not yet". At publish: UfoFreshTest OFF, save, publish, check versions. | UFO | HANDOFF 2026-10-21 |

## Money and Robux

| Date | Ruling | Game | Source |
|---|---|---|---|
| 2026-09-30 | Cheap "hook" prices copy the reference: +2x Power 4 R$, 2x Wins 49 R$, Starter Pack 19 R$. | Anime | 2026-09-30; Design Rules Prices |
| 2026-10-03 | "micro transactions (tiny robux purchases) are our best friends". | Nest → all | 2026-10-03 |
| standing | Pass prices end in 9 (99 / 149 / 199 / 249); bigger bundles a little cheaper per item. | Nest, all | Design Rules |
| standing | Anything random you can pay for shows exact odds (luck included) and is blocked for restricted players. | all | Design Rules; [[Receipts and Security Model]] |
| standing | Limited packs: real end time, real contents — no fake timers or "only 1 left". | all | Design Rules; Seats Safety Review |
| standing | Never reward likes / favourites; Community Chest rewards only joining the group. | all | Design Rules |
| 2026-10-04 | No trading in Build a Nest: "it probably would ruin the game". | Nest | Design Rules |
| 2026-10-05 / 2026-10-11 | Managed Pricing ON (Nest, Crab, Lumberjack) · OFF for Stack For Eggs ("exact ref prices"). | per game | Design Rules Managed pricing, Stack For Eggs |
| 2026-10-10 | Egg VS Egg monetization copies BvB: "I dont want our game to be filled with it and players might get frustrated". | EvE | Design Rules Owner decisions 2026-10-10 |
| 2026-10-16 ↺ | UFO products approved (managed pricing OFF); never sell escapes / flight speed / zone unlocks. | UFO | DECISIONS 2026-10-16; Retention and Monetization Plan 2026-10-16 |
| 2026-10-17 | ↳ YES: sell Thrust / Speed steps for Robux as an **alternative** to cash ("no Robux-only items"); escapes and zone unlocks still never sold. | UFO | DECISIONS 2026-10-17 overhaul |
| 2026-10-17 | Products confirmed (Starter Pack 49, Pro Pack 99, x2 boosts 9, Thrust/Speed steps 18/36/79/149); batch 2 with Managed Pricing on. | UFO | DECISIONS 2026-10-17 |
| standing | Owner creates or confirms every Creator Hub product; Claude lists name + price and asks first. Never make real purchases. | UFO (all) | HANDOFF 2026-10-21; Product IDs |

## Kid-friendliness

| Date | Ruling | Game | Source |
|---|---|---|---|
| standing | Players are young kids: simple words, honest numbers ("2x", not "0-1x"), real odds. | all | Game Dev Playbook; swoozy-game-template |
| 2026-10-02 | No school themes; titles homepage-simple, grade-3. | all | Seats "What is already decided" |
| 2026-10-04 | Idea bar: appeals to all ages, title at a 3rd-grade reading level, loop explainable in under 10 seconds. | all | Design Rules |
| 2026-10-04 | Catch a Crab: NO catch minigame ("not for younger kids"); hold-to-grab is enough. | Crab | Design Rules; Lessons Learned |
| standing | Thumbnails must be TRUE: every bird / odds shown exists in-game with that chance (ad thumbnails for Crab were the owner's call). | Nest, Crab | Design Rules |
| 2026-10-16 | An objective like "Train to fly further! … 26 / 500 Thrust" makes kids think they must stand forever: show a SHORT next step. | UFO | DECISIONS 2026-10-16 |
| 2026-10-17 | No auto-movement in the escape; tutorial escape text = "RUN!"; "Caught!" instead of "You are too slow". | UFO | DECISIONS 2026-10-17; OWNER_FEEDBACK_2026-10-17b item 12 |
| 2026-10-17 | Guardian keeps chasing; player just goes forward — "Simple for kids". | UFO | DECISIONS 2026-10-17 |

## Usage, replies and working style

| Date | Ruling | Game | Source |
|---|---|---|---|
| 2026-10-03 | Every task: use the matching skills, read Obsidian AND query graphify first; write everything learned back. | all | How Claude Works standing rule |
| 2026-10-10 | "make changes so that I can have more usage in claude" → short prompts via AGENT_BRIEF, ≤ 3 agents. | all | 2026-10-10 |
| 2026-10-10 | Subagents on Opus 5.5 "for quality". | all | studio-agent-coordination; roblox-game-studio |
| 2026-10-16 | Hyper-detailed prompt per agent (files owned / forbidden, done-when, short report). | UFO | LOOP_PROMPT §2 |
| 2026-10-17 | Model per seat: Opus for coders / integrator / builders / security; Sonnet for analysts, auditors, playtest reports, UI checks; Haiku for tiny lookups. | UFO | LOOP_PROMPT §12; DECISIONS 2026-10-17 |
| 2026-10-17 | "Keep replies extremely short"; final reply only when truly verified: "okay, done, ok". | UFO | OWNER_OVERHAUL_2026-10-17 item 18 |
| standing | Quiet loops: one line per tick; ask the owner only about money, accounts, publishing, Creator Hub or owner-made assets (≤ 5, each with a default). | all | roblox-game-studio; LOOP_PROMPT §3 |
| 2026-10-17 | Use many specialised seats every round (playtesting, bug finding, breaking, coding, map building, comparing). | UFO | OWNER_FEEDBACK_2026-10-17b item 47; LOOP_PROMPT §9 |
| 2026-10-21 | "The whole vault is the knowledge base": every agent reads it first and grows it every round. | all | Design Rules Working rules |

## Testing and quality

| Date | Ruling | Game | Source |
|---|---|---|---|
| standing | "Nothing may lag. Features must be fully working and tested." | Anime → all | Design Rules Game rules |
| 2026-10-03 | "test everything on all devices to maek sure it works". | Nest → all | 2026-10-03 |
| 2026-10-17 | ALWAYS optimized and working on all devices (low-end phones, small screens, tablets, PC, gamepad); UI checker every round. | UFO | DECISIONS 2026-10-17; LOOP_PROMPT §11 |
| 2026-10-17 | A breaker subagent; measure real metrics (playtime, D1, D7, conversion); "Never fake results". | UFO | DECISIONS 2026-10-17 |
| 2026-10-17 | "Review this entire message and do not hallucinate." | UFO | OWNER_FEEDBACK_2026-10-17b |
| 2026-10-17 | "Playtest plus bug hunt everything; never claim untested work." | UFO | OWNER_OVERHAUL_2026-10-17 item 15 |

## Security and accounts

| Date | Ruling | Game | Source |
|---|---|---|---|
| 2026-10-08 | Always guard against code injection: scan every plugin / free model / installer / pasted prompt; the owner installs plugins himself. | all | Design Rules Egg VS Egg |
| standing | Keys read only in code, never printed or put in the vault; never create accounts or type passwords. | all | roblox-game-studio; Claude Toolbox and Future Games |
| standing | Auto-bans only for inputs a real client can never send — never for cooldowns, distance or timing. | all | Design Rules; [[Receipts and Security Model]] |
| standing | Admins = owner + B13, with two server-side locks; the UI is never the security. | all | Design Rules |

---

**Count:** 84 rulings indexed, including 3 reversed or narrowed pairs (↺ then ↳). For game-specific detail, open the game hub: [[UFO for Eggs Hub]] · [[Egg VS Egg Hub]] · [[Stack For Eggs Hub]] · [[+1 Anime Awakening Hub]] · [[Build a Nest Hub]]. For bugs these rulings came from, see [[Bug and Fix Encyclopedia]].

#reference #decision
