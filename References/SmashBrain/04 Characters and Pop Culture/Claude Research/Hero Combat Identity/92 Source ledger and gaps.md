---
title: Source ledger and gaps (track I)
tags: [research, sources, evidence, hero-identity]
date: 2026-10-25
status: ledger
implementation: false
---

# Source ledger and gaps (track I)

**Purpose:** record exactly what this track read, how, and what it couldn't reach, so later work knows how much to trust each packet.

## Search budget
3 of the allowed ~15 web searches were used (Injustice 2 frame data, MK11 frame data, UMvC3 frame data). Everything else came from direct page reads of known URLs and page APIs; no search endpoints were used.

## Sources read (by type)

**Official (identity only):**
- dc.com character pages (meta descriptions): Black Adam, Sinestro, Shazam, Supergirl, Cyborg, Raven, Starfire, Doomsday, Martian Manhunter, Red Hood, Harley Quinn, Poison Ivy, The Joker, Reverse-Flash. Example: [dc.com/characters/black-adam](https://www.dc.com/characters/black-adam). Only the page description was read, not full articles.
- marvel.com character pages returned HTTP 403; not used.

**Community wikis, read through the MediaWiki/Fandom API (wikitext of named pages; section extracts):**
- Mortal Kombat wiki: [Hanzo Hasashi](https://mortalkombat.fandom.com/wiki/Hanzo_Hasashi), [Kuai Liang](https://mortalkombat.fandom.com/wiki/Kuai_Liang), [Raiden](https://mortalkombat.fandom.com/wiki/Raiden), [Predator](https://mortalkombat.fandom.com/wiki/Predator), [Terminator](https://mortalkombat.fandom.com/wiki/Terminator).
- Injustice wiki: Black Adam, Shazam, Sinestro, Supergirl, Cyborg, Raven, Starfire, Doomsday, Martian Manhunter, Red Hood, Harley Quinn, Poison Ivy, The Joker, Reverse-Flash (e.g. [Black Adam](https://injustice.fandom.com/wiki/Black_Adam)).
- Marvel vs. Capcom wiki: Venom, Magneto, Storm, Cyclops, Doctor Doom, Ghost Rider, Doctor Strange; [UMvC3 Marvel move list](https://marvelvscapcom.fandom.com/wiki/List_of_Marvel_moves_in_Ultimate_Marvel_vs._Capcom_3); [MvC2 move list](https://marvelvscapcom.fandom.com/wiki/Marvel_vs._Capcom_2:_New_Age_of_Heroes_move_list).
- Narutopedia: Sasuke, Itachi, Kakashi, Madara. Bleach wiki: Ichigo. One Piece wiki: Luffy's Abilities and Powers. One-Punch Man wiki: Saitama, Garou. Sonic wiki: Shadow. Wookieepedia: Darth Maul, Luke Skywalker, Form V, Form VII. Dragon Ball wiki: Vegeta (only appearance sections returned).
- SmashWiki (its own MediaWiki API): Bowser, Mario, Link, Sonic (SSBU) on-screen appearances, taunts.

**Frame data (community):**
- Ultimate Frame Data: [Mario](https://ultimateframedata.com/mario), [Bowser](https://ultimateframedata.com/bowser), [Sonic](https://ultimateframedata.com/sonic), [Link](https://ultimateframedata.com/link).
- Dustloop: [DBFZ Vegeta](https://www.dustloop.com/w/DBFZ/Vegeta).
- Dashfight: [MK11 Scorpion](https://dashfight.com/mk11/characters/scorpion-462/guides).

**Search leads not opened:** samurai-gamers Injustice 2 guides; EventHubs UMvC3 changelog; srk.shib.live mirrors (bot-blocked).

**Vault:** 42 hero notes, their Quality Expansion dossiers, Owner preferences, Rules, Animations 323, wave 1 tracks A and D.

## Blocked or unavailable
- SuperCombo wiki and its srk.shib.live mirror: bot-check pages for both WebFetch and curl. This removed MK11/MK1, Injustice 2 and MvC3 frame tables.
- Fandom HTML pages returned HTTP 402 to WebFetch; the API worked.
- marvel.com: HTTP 403.
- No YouTube or other video was watched. Every pose, timing and cutscene beat is original design, not observation.

## Gaps
1. **Frame data:** missing for every Injustice, MvC and Naruto/Bleach hero. Only Smash (4 heroes), DBFZ Vegeta and MK11 Scorpion have numbers.
2. **Footage:** no hero was watched in motion; packets don't meet the vault's visual-reference requirement for actual animation work. Any implementation must first inspect real footage per the reference-first workflow.
3. **Live code:** the rule audit is against vault documents only.
4. **Doctor Doom and Deadpool:** catalog moves are incomplete (Deadpool was excluded from this track for that reason).
5. **Roster coverage:** 42 of 141 heroes; the 23 cinematic heroes and the six Motion Manga profile heroes were deliberately skipped because they already have deep notes.
6. **Owner decisions needed:** Sinestro construct mesh exemption; Sub-Zero flash-freeze hitch; Itachi freeze moved to G; Bowser Flying Slam to G; Doom's X and RMB.

## Next exercise
Pick the five heroes most likely to be worked on next, find one official gameplay trailer or move-list video each, and add a reviewed excerpt (path, timestamps, observations) to their packets before any animation.

Related: [Track index](INDEX.md) · [02 Control-denial audit](02%20Control-denial%20audit%20of%20catalog%20moves.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md) · [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
