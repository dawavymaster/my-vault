> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BvB Copy Audit 2026-10-11 round 13

Two jobs this round. First, check whether BvB has released anything new since 2026-10-05. Second, look on screen at the round 12 fixes that had only been checked in code. All checks were played in Studio Play mode with a throwaway `fresh` profile, using real mouse clicks.

End checks: local check PASS, full install, selftest PASS 261, console clean, saved. Not published.

## (A) BvB news since 2026-10-05: no new update
| source | result |
|---|---|
| Roblox games API (universe 10685282333) | `updated` = 2026-10-05T05:00:37Z (UPD8). Checked again on 2026-10-12 and it was the same. 106.8M visits, 35.9k playing, 25 per server. |
| Wiki Codes page (API) | UPD1-UPD8, 100 coins each. Last edited 2026-10-05. There is no UPD9. |
| Wiki new pages since 10-04 | Robux Ball, Shuriken, Conductor, Fibonacci, Lightwing, Hive and Orbit. The wiki is catching up on balls that already existed: all of them are in our Damage Reference or Gap List notes and have egg equivalents in EggConfig. Robux Ball goes to the Weekly Top-50 spenders, which is already in CONTRACT. |
| Wiki edits 10-09 to 10-11 | Only ability text and gifs for existing balls (Harpoon, Bow, Range, Blade, and others). |
| YouTube (sorted by upload date, plus a "UPD9" search) | Videos about existing balls ("Robux Ball", "Orbit", "Fibonacci should be removed"). None mentions a new update. |

Nothing new to copy: no new balls, systems or codes. No new eggs are needed for the toon pipeline.

## (B) On-screen checks
| # | item | seen | result |
|---|---|---|---|
| 1 | Practice-bot 3-2-1 with "BOT" | The bot takes the empty pad, the VS board shows a red **BOT** circle next to a "2" countdown, and the text reads "Get ready to battle! / A practice bot is joining you" with Invite / Leave. | OK. The pad panel said "Waiting for players 1/2..." during the bot's countdown. **FIXED**: the server counts the bot, so the panel now reads **"Players 2/2 / Starting in 3!"** with no "waiting" dots. A full pad of 2 players shows the same. Seen after the fix. |
| 2 | Gift cards with machine pictures | 3 or 1 gacha machine pictures, but in a flat row on a gold sunburst, with "X3" underneath and a **green** Claim. BvB has a dark see-through panel with a fanned stack of cards, X3 to the right and a **blue** Claim. | **FIXED** (EggHud `rewardCard(..., dark)`): the welcome gift and first-battle cards now use a dark panel, a white title, a fanned 3-card stack (tilted back cards) and a blue Claim. Seen after the fix, and it matches `Welcome gift 3 gacha` and `First battle gacha XP bar`. Level cards keep the sunburst. |
| 3 | 1.5-egg aim arrow | Dashed arrow about 150 px from the egg's edge to the tip, on a 120 px egg, so about 1.25 egg widths past the edge. BvB is about 1.4. | OK. |
| 4 | Store keeps its scroll after a roll | Scrolled to 162 px, then Open 1, the reel and Receive. The Store came back at 162 px. | OK. In one earlier try the Store did not reopen; I could not make it happen again. |
| 5 | Online icons | Pick Any showed the blue cards icon. The 60 min "Coins Egg Gacha" stop showed a **plain orange egg**. BvB shows the gacha machine. | **FIXED** (EggUI `U.rewardIcon`): a Roll reward now draws `U.machinePic` (the plain egg is only a fallback). Seen after the fix. Pick Any stays blue; BvB's is a purple ticket, which is a small difference. |
| 6 | Round lengths, timed | Practice bot (not tutorial): **23.8 / 29.2 / 32.1 / 39.2 s, median ~30.7 s** (lost 1-3). Tutorial bot: 15.3 / 15.9 / 16.2 s in one match, then 31.0 / 22.3 / 30.5 / 20.0 / 17.6 s in the next. | OK. This is inside the sim's 10-90% band (19-37 s, median 27). BvB's uncut fights are 22-42 s. No change. |
| 7 | Coin fly-in | Hooked on the HUD: 8 coin images were made at the same moment as the End event (a +50 win). The counter ticked to 50. | Works, but **only checked by code, not seen by eye**: the screenshot comes about 2 s after End, by which time the coins have landed. A screen recording would settle it. |

## Other notes
- The 3D viewport goes black when Studio is minimized: both the world and the ViewportFrames render black. StudioOffscreen.ps1 fixed it. At the end the save script left Studio on the owner's screen ("owner has it on screen").
- Studio mouse input uses GUI coordinates (below the top bar), so clicks by screenshot pixel landed 36 px too low. Clicking by instance path works.

Files changed: EggHud.luau, EggUI.luau, EggServer.luau, EggMatch.luau (all in `.tools/EggVsEgg/`).
