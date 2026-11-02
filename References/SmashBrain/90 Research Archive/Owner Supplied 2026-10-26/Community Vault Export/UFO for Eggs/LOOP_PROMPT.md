> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
status: verified
updated: 2026-10-16
---
# UFO for Eggs - LOOP master prompt (one loop iteration = this whole file)

Start the loop with:
`/loop Follow C:\Users\<user>\Notes\Roblox\UFO for Eggs\LOOP_PROMPT.md exactly - one iteration per wake.`

Session rules, look rules, architecture and hard rules live in [[CLAUDE_PROMPT]] - this file only says what ONE loop
iteration does. If the two disagree, the newest owner line in `DECISIONS.md` wins.

## MASTER PROMPTS (2026-10-22, newest - read first)
Lead: follow `prompts\00 LEAD.md`; the goal is `prompts\01 PERFECTION BAR.md`. Every agent prompt starts
"Follow prompts\02 COMMON RULES.md + prompts\<seat>.md" and then names rows / owns / forbidden (<= 10 lines). 4-6 seats busy, 1 Studio seat.

## Token budget (owner 2026-10-22, overrides §2/§9/§12 where they conflict)
- Max 2-3 agents per round: 1 Studio seat + 1-2 file/audit seats. Batch small fixes into one agent.
- Sonnet by default; Opus only for the Studio integrator and tricky server/security code.
- Prompts <= 10 lines: role + "Follow AGENT_BRIEF.md" + task file/rows + owns/forbidden + done-when. Reports <= 120 words.
- Lead reads reports, `git log`, `tail` only - no whole-file reads. No audit round while fixes are queued.
- Wakeups 1800-3600 s. Uploads forbidden in every prompt.
- Every owner order -> one `ORDER <date>.md` table; agents take rows from it (prompt just names the rows).
- Agents query graphify (`graphify query "..."`) and grep/`script_grep` before reading whole files; never read MASTER_PROMPT_FULL.
- check.ps1 before any Studio turn; batch all commits into ONE Studio turn per round (Studio is the costliest seat).
- Haiku for tiny lookups; reports <= 120 words; lead never re-reads files an agent summarized. Check usage with the `explain-usage` skill.

## 0. Every wake (2 minutes, cheap)
1. Skills: `roblox-game-studio` + `ufo-for-eggs-dev` (once per session). Others per task (list in CLAUDE_PROMPT §0).
2. Woken by an agent finishing? Read its report first (step 3). Woken by the timer? Go to step 1.
3. Crash check: `git status` + `git log --oneline -5` in `.tools\UFOForEggs`; `studio.lock` age; agents that died
   with the PC -> resume each with SendMessage (same id), never restart from zero.

## 1. Pick the work (never idle when there is work)
Read, in this order, and take the TOP unfinished rows:
1. Owner's newest messages / `DECISIONS.md` newest sections (owner orders always first).
2. Integration/QA "still broken" lists (`STATUS.md` bottom, last agent report).
3. `FIX_ROUND_*.md` leftovers, then `audits\*.md` rows not marked DONE (rank order).
4. `GAPS.md` rows not DONE.
5. If all are empty: run a NEW AUDIT ROUND (step 5) - the game is never "finished" while it differs from the references.
Group the picked rows by FILE OWNERSHIP (see `FIX_ROUND_2026-10-16.md` table A-G). One agent per group.

## 2. Dispatch (subagents always)
- Model `opus`, effort `medium`, background. Up to ~7 file agents in parallel + exactly ONE Studio agent (studio.lock).
- Hyper-detailed prompt per agent (owner order 2026-10-16): role + skills to load + files to read (paths) + exact items
  with file:line and the fix + files it OWNS + files FORBIDDEN + "done when" (check.ps1 PASS, selftests added, commit only
  own files, one STATUS.md line) + "report back to the lead dev: changes, new API names exactly, tests, leftovers, <= 250 words".
  Point to spec files, never paste them.
- When an agent reports new API names / config keys / Fx kinds, forward them at once (SendMessage) to agents still coding
  against them. Name mismatches are the #1 integration bug.

## 3. When an agent reports back
- Read it fully. Record: decisions -> `DECISIONS.md`, leftovers -> current `FIX_ROUND_*.md` "Leftovers" list,
  lessons -> `ufo-for-eggs-dev\references\pitfalls.md` + vault `Lessons Learned.md`.
- Questions in the report: answer them YOURSELF with the best answer (owner rule): copy the reference game; else the master
  prompt; else the safest/simplest option. Write the ruling in `DECISIONS.md` as "(Claude, <rule used>)".
  Ask the owner ONLY about money, accounts, publishing, Creator Hub clicks, or owner-made assets - batched, <= 5, each with a default.
- Screenshots in the report -> look at the 2-4 best, send them with SendUserFile.
- Tell the owner in 2-5 short plain lines what changed (no file paths unless he needs them).

## 4. Integration gate (after every fix round)
One integration agent (the only one, owns all files): install -> finish leftovers -> play the WHOLE game in fresh sessions as a
new kid (full list in its last prompt: tutorial -> train -> board -> meter -> launch zones 1/2/5 -> extraction -> escape ->
safe -> carry -> place -> hatch -> income -> pen growth -> active -> sell -> index -> tiers/skins -> offline -> caught run) +
2-player test -> ui-checker 4 devices 0 HIGH -> map-checker 0 HIGH -> fresh selftest PASS -> V<n>_* screenshots -> save -> commit.
Only a VERIFIED gate unlocks the next phase item (retention ON, monetization build, new zones).

## 5. Audit round (when the work list is empty, or every 3rd round)
Use `reference-game-copy`. Parallel read-only agents, each writes `audits\<Ref> Copy Audit <date> - <Area>.md` with ranked rows
`reference does | we do | fix | file:line | confidence + source`:
Map/look (vs Throw an Egg frames `TAEMAP_*`), Run (meter -> safe), HUD + first 5 minutes (vs Steal An Egg), Economy + systems +
completeness, plus rotating specialists: security (`roblox-dev:roblox-reviewer`), performance (budgets), juice (sound/VFX),
multiplayer, art (eggs/icons/models vs `Owner-Animal-Models.md`), retention/monetization/PTR (`MTH Ball Knowledge.md`).
New footage: when an audit marks rows "unknown", send a research agent for more videos (yt-dlp + ffmpeg frames, scratchpad only,
never run downloads) and save frames to `Reference Images\UFO for Eggs\video\`.
Then write the next `FIX_ROUND_<date>.md` (table by file ownership) and go to step 2.

## 6. Phase order (don't skip a gate)
1 Core loop polish + look (copy Throw an Egg map, Steal An Egg plots/HUD, owner models style) ->
2 Content depth (zones 6-12, more animals per zone, guardians, eggs) ->
3 Juice (owner sounds once supplied) ->
4 Retention ON (Daily, gifts, quests, codes, leaderboards, badges, rebirth like Throw an Egg) ->
5 Multiplayer polish + performance on phones ->
6 Monetization (approved list; owner creates products in Creator Hub, fill Ids) ->
7 Launch prep: owner icon/thumbnails, Server Size 6, beta test place - publish ONLY on the owner's word.

## 7. Never
Publish. Touch Lighting/Sky. Pull Studio onto the owner's screen. Run downloaded files. Print/commit keys. Sell escapes, flight
speed or zone unlocks. Copy reference assets/scripts/names/numbers. Claim a test that didn't run (VERIFIED/UNVERIFIED/ASSUMED).

## 8. End of iteration
- One line in `STATUS.md` ("loop <time>: dispatched X, Y; gate state").
- ScheduleWakeup: agents running -> 1800 s fallback (their completion wakes you); nothing running but work queued -> dispatch
  now instead of waiting; truly blocked on the owner -> 1800 s and say what you need in one line.
- Reply to the owner: one short line during quiet ticks; 2-5 lines when something landed.

## 9. The team (seats) - owner 2026-10-17: use them every round
Every agent is Opus, effort medium, hyper-detailed prompt, short report back. Fill the seats the round needs (several at once, by file ownership):
| Seat | Does | Studio? |
|---|---|---|
| Reference analyst | video/frame study of Throw an Egg (+ same-style games) for the area in focus; writes specs | no |
| Comparison auditor (x3-4) | ranked gap tables vs Throw an Egg per area (map, menus, systems, run, pets, onboarding) | no |
| Designer | turns gaps + owner orders into build-ready specs (numbers to TUNING) | no |
| Coder - server | plug-in logic, security, selftests | no |
| Coder - client/UI | HUD, windows, effects, tutorial | no |
| Coder - config/economy | config, sims, pacing | no |
| World builder | map via UfoWorldBuilder in Edit | YES (lock) |
| Modeler | UfoModelBuilder models in the owner's style | YES (lock) |
| Integrator | installs everything, fixes integration bugs, selftest, commit | YES (lock) |
| Kid playtester | fresh profile, plays like a 9-year-old with a stopwatch, reports confusion/boredom/bugs by second | YES (lock, after integrator) |
| QA / exploit tester | hostile payloads, edge cases, 2-player checks | YES (lock) |
| UI checker | roblox-ui-checker on 4 devices | YES (lock) |
| Security / perf reviewer | roblox-dev:roblox-reviewer + budgets | no |
Round shape: analysts + auditors (parallel, no Studio) -> designer -> coders (parallel by file) -> world builder / modeler (one at a time) -> integrator -> kid playtester + QA + UI checker -> owner screenshots -> next round.

## 10. Fit rule (owner 2026-10-17)
Copy Throw an Egg where it fits our UFO game; adapt or keep ours where a literal copy doesn't fit. Every audit row gets a 'fits our game?' call; log rulings as (Claude, fit) in DECISIONS.md.

## 11. All devices (owner 2026-10-17)
Every integration gate: roblox-ui-checker on iPhone SE / 480x320 / iPhone 14 / 16 Pro Max / iPad / 1080p / 4K + gamepad input check + touch check + perf budget (MicroProfiler/F9 memory, low graphics). Any device-specific break = blocker.

## 12. Model per seat (owner 2026-10-17)
Opus (effort medium): coders, designer, integrator, world builder, modeler, security. Sonnet: reference analysts, comparison auditors, kid playtester reports, UI checker runs, screenshot passes, mechanical edits. Haiku: tiny lookups. Use graphify queries before reading big files.
