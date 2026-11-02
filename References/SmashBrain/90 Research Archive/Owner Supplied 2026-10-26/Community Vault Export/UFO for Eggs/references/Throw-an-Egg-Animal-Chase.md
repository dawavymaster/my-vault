> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
phase: 0
status: blocked-no-video
updated: 2026-10-15
game: "Throw an Egg (animal chase) - place 106842241427357"
tags: [reference, ufo-for-eggs, throw-an-egg]
---
# Throw an Egg (animal chase) - video study

Checklist source: [[CONFLICTS]] section D + A1. Digest: [[MASTER_DIGEST]]. Tsunami version (other game): Throw an Egg Research, Throw an Egg 1to1 Reference.

**Result: NO gameplay video of this version exists that I could find (2026-10-15).** Every "Throw an Egg" Roblox video found is the tsunami game (90796158856427). So there are no timestamped gameplay observations; the video-study gaps in CONFLICTS D stay open. Default A1 (use the tsunami game as the feel/layout reference) still stands.

## Sources
### Roblox APIs (read 2026-10-15) - VERIFIED
- `apis.roblox.com/universes/v1/places/106842241427357/universe` -> universe **10766617538**.
- `games.roblox.com/v1/games`: name **"Throw an Egg"**, creator group **"Ento x Dazzy"** (id 1109330930, verified badge), genre Simulation / Tycoon, **maxPlayers 5**, created 2026-09-15, updated 2026-09-30, visits 46,781, playing 0, avatar MorphToR15, no private servers.
- Votes 198 up / 22 down; favorites 180. One badge "Welcome" (36,787 awarded, 10 in the past day) -> almost every visit is a new player; few return.
- Game passes: "2x Cash", "Perfect Throw", "2x Strength" (prices not copied on purpose, rule 0.2.6).
- Store images: golden crowned egg thrown by a noob (x2 variants) and a cartoon orange T-rex reacting "!!" as an egg flies past it, green baseplate, brown/red block wall behind. Saved for reference only (never use in game): `Reference Images/UFO for Eggs/video/TAEA_store_thumb1_golden_egg.jpg`, `TAEA_store_thumb2_trex_chase.jpg`, `TAEA_store_icon.jpg`.
- Official description (paraphrased, order kept): throw egg into a guarded zone -> hatch it to find your pet -> escape the guarding animals (caught = lose the pet) -> bring the pet back and assign it to your pen -> pen pets earn cash -> lift weights for Strength (throw further) -> buy trails for Speed. Desktop, console, mobile, tablet.
- For contrast, tsunami game 90796158856427: "[🦈] Throw An Egg!", group "1K CCU slop", created 2026-09-16, 2.13M visits, 3,134 playing, maxPlayers 5. Different developer; the two are not the same game.

### Video search - what was checked
yt-dlp keyword searches (relevance, upload-date sort, Shorts filter; ~30 queries incl. "guarded zone", "guarding animals", "Ento x Dazzy", dino/T-rex, the place id, PT/ES/ID phrasings) + web search (no hits for the place id or "Ento x Dazzy") + TikTok (needs login - not done, no account use).
Candidates downloaded low-res and checked with contact sheets; **all rejected as the tsunami game** (HUD "Slow Mode / Speed / Power / Money / Friend Boost", "Escape the Tsunami!" tutorial, King Shark, or the description links 90796158856427):
| id | channel | upload | why rejected |
|---|---|---|---|
| RTp20KKQMsM | BemmyBlox | 2026-10-09 | Slow Mode HUD, same zones as tsunami game |
| V8nWsv18RAU | fynzo | 2026-10-15 | "Escape the Tsunami!" tutorial text |
| kKspx807ur8 | Arabic streamer | 2026-10-15 | Slow Mode HUD, King Shark |
| BRyCiuUyhqM | super bacon | 2026-09-29 | same tsunami HUD/weights/trails |
| U6mp8OiXHqI | G0Dx | 2026-10-13 | "UPD 2", King Shark |
| Vx89ZKiA8ig | LucasGamers | 2026-10-12 | Slow Mode HUD |
| t8NNj9qsa1w | Superlex Plays | 2026-10-14 | description links 90796158856427 |
| ZCsY-VN683Q | ShadowKnight | 2026-10-11 | thumbnail = tsunami HUD |
| gZjTT48W_cU | Sheline Gamers | 2026-10-02 | different game (sneak-past-guards obby, no throw) |
Already-covered tsunami ids (6BCVoVnAsJI, UJIj0eVe2Uc, f1Zx_o7UOi8, 2j-DaAwy3hc, Ob2eeLAKJXo) were not re-studied. Script/exploit videos (P7ZTMj64zk8, EMOZjMEMaow) skipped, nothing from them run.

## VERIFIED observations
No gameplay frames -> none of the requested video items (first 2 minutes, strength training, plot/pen vs throw line, meter, flight/zone UI, landing/egg grab, chasers, caught, safety, pens, income, upgrades, HUD %) can be verified. Only the API facts above are verified.

## UNVERIFIED (inferred from page text / pass names / store art - not seen in play)
- A throw **meter with a "perfect" result exists** (a pass is named "Perfect Throw"; probably auto-perfect). Meter shape/speed unknown.
- Strength comes from **lifting weights** (description); "2x Strength" pass doubles it.
- **Egg hatches inside the guarded zone, before the run home** (description order), so you carry a pet, not an egg, while chased. Caught = pet lost.
- **Speed is bought as trails** (description), not trained.
- At least one guardian is a **dinosaur/T-rex** (store thumbnail). Other animals unknown.
- 5-player servers -> probably 5 plots/pens.
- Low retention: badge count ~= visits, 0 CCU two weeks after its last update -> this version is not a proven hit; the tsunami game (2.1M visits) is the stronger reference.

## BUILD NOTES (for us)
- No new numbers from this game. Keep MP numbers ([[TUNING]]): meter 1.60 s STANDARD / 2.40 s ASSIST, guardian pursuit 63 st/s Farm at 70 % of player speed 90, catch 0.20 s.
- Confirms our loop shape is the same genre grammar: throw -> guarded zone -> chase home -> pen -> cash -> strength/speed upgrades. Our differences stay: UFO launch + timing, underground extraction, **egg carried and hatched at the plot** (locked sequence), flight escape.
- A "Perfect Throw" style pass is a known genre offer; if ever used (Phase 8 only, Part 29) it must not trivialise the meter - park in [[IDEAS_BACKLOG]], not built.
- Speed-as-trails (cosmetic + stat) is a genre pattern; ours is Flight Training. No change.
- Use the tsunami game frames (Throw an Egg 1to1 Reference) for HUD positions and first-minute pacing; nothing here contradicts them.

## Questions for a human playtest (owner or a friend, ~10 min in place 106842241427357)
1. Seconds from spawn to first Strength gain; is there a tutorial arrow/text?
2. Where are pens vs the throw line (distance in seconds of walking)?
3. Meter: shape (bar/arc), cycle time (count 5 cycles with a stopwatch), what counts as "perfect"?
4. Flight: camera follows egg? Zone names/UI shown? How long is the flight?
5. Landing: does the egg hatch on landing or need a click? How long?
6. Which animals guard each zone, how fast vs you (do they catch you at base speed?), any warning before the chase, camera during the chase?
7. Getting caught: what happens (ragdoll, teleport home, text)? Is the pet always lost?
8. What counts as "safe" (line, gate, pen)? How far is the run back?
9. Placing pets: walk to pen or auto? Income display (per second text above pet? HUD total?).
10. Upgrade/trail shop: where (world stall or HUD button), first price vs first income, HUD corner layout (screenshot please).
