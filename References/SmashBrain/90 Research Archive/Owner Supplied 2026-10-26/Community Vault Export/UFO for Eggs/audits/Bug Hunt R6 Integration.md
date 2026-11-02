> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 6
seat: integrator (Opus, Studio)
updated: 2026-10-23
---
# Bug Hunt R6 - Integration (+ R7-C1 Helper fix)

Installed a **clean export of HEAD c255bf3** (5e62ed8 + dbacbf5 + 9036b97 R7 C1/C2 + my 86e7dd4 test hunk). Other seats' uncommitted edits in the tree (UfoClient, UfoHud, UfoUI and others) were NOT installed. **Selftest PASS 798/798** (the R6 B1 + R6 DE-1 blocks are included). At 5e62ed8/dbacbf5 before R7 it was also 798/798.

| row | verdict | how |
|---|---|---|
| R6-C1 Helper window fits 480x320 | **dbacbf5 alone: did not open** (R7 found it, opts passed 6th). **With 9036b97: VERIFIED (opener, live)** | iPhone SE 480x320 (vp 480x300): Helper frame y 15-214, lowest button y 196. Everything is inside the frame and the screen. On PC (1914x838) it also opens (y 135-586). V98_helper_480x320.jpg. Saucer tap: UNVERIFIED. No ProximityPrompt showed in any MCP Play session (PromptShown never fired, also at the Hatch Spot), so the tap was replayed through `U.open("Helper")`, the same call the prompt's Triggered makes (UfoHelperClient.luau:81). LOW leftover: the status line "Faster Helper owned: trips are twice as fast!" is cut off at 480x320 (TextFits false at the 14 px floor). |
| R6-C2 Index claim keeps scroll | VERIFIED (live, PC) | 5 Normal species found by real hatches. Scrolled the list to CanvasPosition y 500 with the mouse wheel, then a real tap on "CLAIM $8K" (Dawnbeak Phoenix). After 2.5 s: the claim was gone (claimed), the grid was rebuilt and the position was still **y 500**. V98_index_scroll_kept.jpg. |
| R6-C6 escape pill clears GO | VERIFIED (live at 480x320) / 568x320 VERIFIED (geometry) | A real run (Board -> PERFECT -> skip to Escaping) on iPhone SE 480x320: pill x 132-347, GO x 354-466, so it clears by 7 px. With the R7 touch text "RUN! Hold GO, steer with the stick". At 568x320 the same `E.helpScale` gives pk 0.42: pill x 133-435, GO x 444-554, a 9 px gap, about 16 px text. There is no 568x320 touch device in the Studio simulator. V98_escape_pill_480x320.jpg. Leftover: at 480 the pill text is **11 px** (below the 14 px floor). |
| R6-B1, R6-DE-1 | VERIFIED (selftest) | Included in 798/798. |
| R6-C5 | VERIFIED (Lune, fixer) | Not replayed in Studio. |
| R6-C3 Daily Deal key | UNVERIFIED | Needs a UTC day change. |

New on the 480x320 **run** HUD (UI scan during an escape): GO overlaps the Wheel (-22 px) and Pets (-24 px) tiles, and the ZoneBar "SUGARPOP" label is 7 px. The lobby scan at 480x320 has 0 HIGH.
