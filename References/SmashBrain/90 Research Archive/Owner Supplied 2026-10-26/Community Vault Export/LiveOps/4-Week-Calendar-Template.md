> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# +1 Anime Awakening — 4-Week LiveOps Calendar TEMPLATE

> **Vault use:** Duplicate this note each cycle (or copy Week 1–4 blocks into a dated note). Replace every `{{...}}` placeholder. Do **not** invent unannounced content — slot only confirmed ships.
>
> **Peak days:** **Friday = hype** · **Saturday = drop**  
> **Cadence assumption:** Weekly Saturday update + post-drop Admin Abuse (adjust times to your confirmed ET/PT window).  
> **Patch Writer:** Drafts Discord/patch copy — hand off Friday night / Saturday pre-drop.
>
> **How to fill:** Mark status as `⬜ planned` → `🟡 locked` → `🟢 shipped` → `⬛ skipped`.

---

## Steal / raid genre — Saturday-drop patterns (research note)

Steal/raid-loop Roblox games (e.g. *Steal a Brainrot*–style collector/raid loops) typically treat **Saturday as the main weekly content beat**, not mid-week:

| Pattern | What usually ships |
| --- | --- |
| **Weekly Saturday update** | New collectibles / units, balance + bugfixes, limited-time machines or event layers, shop refresh |
| **Timing** | Common community-tracked window ~**3:00 PM ET** (≈12:00 PM PT) for the update + Admin Abuse stack — always confirm in your own Discord/event page |
| **Admin Abuse** | Dev-hosted **30–45 min** (sometimes up to ~60) server-wide chaos: rare spawns, Lucky Block–style drops, global buffs/traits; often **right after** the content drop |
| **Codes** | Often tied to update / milestone / Admin Abuse; not guaranteed every week; can be short-lived or limited-stock — Discord first |
| **Mid-week secondary beat** | Some titles add a mid-week Admin Abuse (e.g. themed Tuesday) for retention between Saturday drops |
| **Player prep culture** | Join early, clear inventory/slots, bank currency, watch official announcements same-day |

**Takeaway for +1 Anime Awakening:** Keep **Fri hype → Sat drop → Sat Admin Abuse** as the spine; use mid-week for codes, polish, and light engagement so Saturday remains the appointment-to-play.

---

## Global placeholders (fill once per cycle)

| Field | Value |
| --- | --- |
| Cycle label | `{{CYCLE_LABEL}}` e.g. `2026-Q4-Cycle-A` |
| Season / event arc | `{{SEASON_NAME}}` |
| Confirmed Sat drop time | `{{SAT_DROP_TIME}}` e.g. `3:00 PM ET / 12:00 PM PT` |
| Admin Abuse window | `{{AA_WINDOW}}` e.g. `~30–45 min post-drop` |
| Discord channels | Announce: `{{CH_ANNOUNCE}}` · Codes: `{{CH_CODES}}` · Patch: `{{CH_PATCH}}` |
| Patch Writer owner | `{{PATCH_WRITER}}` |
| LiveOps owner | `{{LIVEOPS_OWNER}}` |
| Default code reward kit | `{{CODE_REWARD_DEFAULT}}` e.g. gems / tickets / hatch tokens |

### Anime-sim pillar checklist (pick 1–2 heavy + 1 light per Saturday)

- [ ] **Power progression** — new stages, multipliers, rebirth/ascend gate, balance pass  
- [ ] **Unit banner / new anime characters** — limited banner window, pity notes, featured unit(s)  
- [ ] **Egg / hatch** — new egg pool, luck event, hatch rate bump  
- [ ] **World / map unlock** — new world, biome, raid zone  
- [ ] **Codes** — update code + optional milestone code  
- [ ] **Limited-time event** — weekend or 3–7 day event layer  
- [ ] **Admin Abuse** — post-drop live window  

---

## Week 1 — `{{WEEK1_DATES}}` · Theme: `{{WEEK1_THEME}}`

### Monday — Build / backlog
- Status: `⬜`
- Dev focus: `{{W1_MON_DEV}}` (bugfix queue, banner art, egg table)
- Community: light engagement / poll seed for Fri hype (`{{W1_MON_POLL}}`)
- Codes: none (or expire old: `{{W1_MON_CODE_EXPIRE}}`)
- Notes: `{{W1_MON_NOTES}}`

### Tuesday — Mid-week touch
- Status: `⬜`
- Optional **mid-week Admin Abuse / livestream tease?** `{{W1_TUE_AA_Y_N}}` · window `{{W1_TUE_AA_TIME}}`
- Soft content or hotfix: `{{W1_TUE_HOTFIX}}`
- Code (optional milestone): `{{W1_TUE_CODE}}` → reward `{{W1_TUE_REWARD}}`
- Notes: `{{W1_TUE_NOTES}}`

### Wednesday — Lock content
- Status: `⬜`
- **Lock Saturday ship list** (no new scope): `{{W1_WED_SHIP_LIST}}`
- QA pass owners: `{{W1_WED_QA}}`
- Patch Writer brief started (bullets only): `{{W1_WED_PATCH_BULLETS}}`
- Notes: `{{W1_WED_NOTES}}`

### Thursday — Soft hype
- Status: `⬜`
- Teaser asset / trailer / silhouette: `{{W1_THU_TEASER}}`
- Discord soft announce (no full patch): `{{W1_THU_DISCORD}}`
- Confirm Sat drop + AA times posted: `{{W1_THU_TIME_CONFIRM}}`
- Notes: `{{W1_THU_NOTES}}`

### Friday — **HYPE DAY** 🔥
- Status: `⬜`
- **Hype post live** (countdown, banner art, “tomorrow” CTA): `{{W1_FRI_HYPE}}`
- Patch Writer: **full Discord/patch draft due** → review by `{{W1_FRI_PATCH_REVIEW_BY}}`
- Pre-load codes (do not publish yet): `{{W1_FRI_CODE_DRAFT}}`
- Server/ops checklist: backups, feature flags, rollback plan `{{W1_FRI_OPS}}`
- Notes: `{{W1_FRI_NOTES}}`

### Saturday — **DROP DAY** 🚀
- Status: `⬜`
- **Update ships** @ `{{SAT_DROP_TIME}}`
  - Pillars this week: `{{W1_SAT_PILLARS}}`
  - Banner / new characters: `{{W1_SAT_BANNER}}`
  - Egg/hatch or world: `{{W1_SAT_EGG_OR_WORLD}}`
  - Power / balance: `{{W1_SAT_POWER}}`
  - LTD event start?: `{{W1_SAT_EVENT}}` · ends `{{W1_SAT_EVENT_END}}`
- **Patch / Discord post** (Patch Writer → publish): `{{W1_SAT_PATCH_POST}}`
- **Code drop** (with or right after update): `{{W1_SAT_CODE}}` → `{{W1_SAT_CODE_REWARD}}` · channel `{{CH_CODES}}`
- **Admin Abuse window:** `{{AA_WINDOW}}` · script/rewards: `{{W1_SAT_AA_SCRIPT}}`
- Post-drop monitor (30–90 min): crashes, economy, banner rates `{{W1_SAT_MONITOR}}`
- Notes: `{{W1_SAT_NOTES}}`

### Sunday — Stabilize / celebrate
- Status: `⬜`
- Hotfix if needed: `{{W1_SUN_HOTFIX}}`
- Recap / highlights / UGC shoutouts: `{{W1_SUN_RECAP}}`
- Metrics snapshot (CCU peak window, code redemptions, banner pulls — internal only): `{{W1_SUN_METRICS}}`
- Next-week seed: `{{W1_SUN_NEXT}}`
- Notes: `{{W1_SUN_NOTES}}`

---

## Week 2 — `{{WEEK2_DATES}}` · Theme: `{{WEEK2_THEME}}`

### Monday — Build / backlog
- Status: `⬜` · Dev: `{{W2_MON_DEV}}` · Community: `{{W2_MON_COMM}}` · Notes: `{{W2_MON_NOTES}}`

### Tuesday — Mid-week touch
- Status: `⬜`
- Mid-week AA / event ping?: `{{W2_TUE_AA_Y_N}}` · `{{W2_TUE_AA_TIME}}`
- Code?: `{{W2_TUE_CODE}}` → `{{W2_TUE_REWARD}}`
- Notes: `{{W2_TUE_NOTES}}`

### Wednesday — Lock content
- Status: `⬜`
- Sat ship list locked: `{{W2_WED_SHIP_LIST}}`
- Patch Writer bullets: `{{W2_WED_PATCH_BULLETS}}`
- Notes: `{{W2_WED_NOTES}}`

### Thursday — Soft hype
- Status: `⬜`
- Teaser: `{{W2_THU_TEASER}}` · Time confirm: `{{W2_THU_TIME_CONFIRM}}`
- Notes: `{{W2_THU_NOTES}}`

### Friday — **HYPE DAY** 🔥
- Status: `⬜`
- Hype post: `{{W2_FRI_HYPE}}`
- Patch Writer draft due / review: `{{W2_FRI_PATCH_REVIEW_BY}}`
- Codes staged (unpublished): `{{W2_FRI_CODE_DRAFT}}`
- Ops checklist: `{{W2_FRI_OPS}}`
- Notes: `{{W2_FRI_NOTES}}`

### Saturday — **DROP DAY** 🚀
- Status: `⬜`
- Update @ `{{SAT_DROP_TIME}}` · pillars: `{{W2_SAT_PILLARS}}`
  - Banner/characters: `{{W2_SAT_BANNER}}`
  - Egg/hatch or world: `{{W2_SAT_EGG_OR_WORLD}}`
  - Power/balance: `{{W2_SAT_POWER}}`
  - LTD event: `{{W2_SAT_EVENT}}` → ends `{{W2_SAT_EVENT_END}}`
- Patch post (Patch Writer): `{{W2_SAT_PATCH_POST}}`
- Code: `{{W2_SAT_CODE}}` → `{{W2_SAT_CODE_REWARD}}`
- **Admin Abuse:** `{{AA_WINDOW}}` · `{{W2_SAT_AA_SCRIPT}}`
- Monitor: `{{W2_SAT_MONITOR}}`
- Notes: `{{W2_SAT_NOTES}}`

### Sunday — Stabilize / celebrate
- Status: `⬜` · Hotfix: `{{W2_SUN_HOTFIX}}` · Recap: `{{W2_SUN_RECAP}}` · Metrics: `{{W2_SUN_METRICS}}` · Next: `{{W2_SUN_NEXT}}`
- Notes: `{{W2_SUN_NOTES}}`

---

## Week 3 — `{{WEEK3_DATES}}` · Theme: `{{WEEK3_THEME}}`  
*(Good week for a **mid-cycle seasonal beat** — e.g. event midpoint, 2nd banner wave, or world tease — still placeholders only.)*

### Monday — Build / backlog
- Status: `⬜` · Dev: `{{W3_MON_DEV}}` · Seasonal beat prep: `{{W3_MON_SEASONAL}}` · Notes: `{{W3_MON_NOTES}}`

### Tuesday — Mid-week touch
- Status: `⬜`
- Mid-week AA?: `{{W3_TUE_AA_Y_N}}` · `{{W3_TUE_AA_TIME}}`
- Code / engagement: `{{W3_TUE_CODE}}` → `{{W3_TUE_REWARD}}`
- Notes: `{{W3_TUE_NOTES}}`

### Wednesday — Lock content
- Status: `⬜`
- Sat ship list locked: `{{W3_WED_SHIP_LIST}}`
- Patch Writer bullets: `{{W3_WED_PATCH_BULLETS}}`
- Notes: `{{W3_WED_NOTES}}`

### Thursday — Soft hype
- Status: `⬜`
- Teaser (seasonal midpoint OK): `{{W3_THU_TEASER}}` · Time confirm: `{{W3_THU_TIME_CONFIRM}}`
- Notes: `{{W3_THU_NOTES}}`

### Friday — **HYPE DAY** 🔥
- Status: `⬜`
- Hype post: `{{W3_FRI_HYPE}}`
- Patch Writer draft due / review: `{{W3_FRI_PATCH_REVIEW_BY}}`
- Codes staged: `{{W3_FRI_CODE_DRAFT}}`
- Ops: `{{W3_FRI_OPS}}`
- Notes: `{{W3_FRI_NOTES}}`

### Saturday — **DROP DAY** 🚀
- Status: `⬜`
- Update @ `{{SAT_DROP_TIME}}` · pillars: `{{W3_SAT_PILLARS}}`
  - Banner/characters: `{{W3_SAT_BANNER}}`
  - Egg/hatch or world: `{{W3_SAT_EGG_OR_WORLD}}`
  - Power/balance: `{{W3_SAT_POWER}}`
  - Seasonal / LTD beat: `{{W3_SAT_EVENT}}` → ends `{{W3_SAT_EVENT_END}}`
- Patch post (Patch Writer): `{{W3_SAT_PATCH_POST}}`
- Code: `{{W3_SAT_CODE}}` → `{{W3_SAT_CODE_REWARD}}`
- **Admin Abuse:** `{{AA_WINDOW}}` · `{{W3_SAT_AA_SCRIPT}}`
- Monitor: `{{W3_SAT_MONITOR}}`
- Notes: `{{W3_SAT_NOTES}}`

### Sunday — Stabilize / celebrate
- Status: `⬜` · Hotfix: `{{W3_SUN_HOTFIX}}` · Recap: `{{W3_SUN_RECAP}}` · Metrics: `{{W3_SUN_METRICS}}` · Next: `{{W3_SUN_NEXT}}`
- Notes: `{{W3_SUN_NOTES}}`

---

## Week 4 — `{{WEEK4_DATES}}` · Theme: `{{WEEK4_THEME}}`  
*(Close the arc or bridge to next season — finale banner, event end, or “next season tease” only if approved.)*

### Monday — Build / backlog
- Status: `⬜` · Dev: `{{W4_MON_DEV}}` · Arc close / bridge tasks: `{{W4_MON_ARC}}` · Notes: `{{W4_MON_NOTES}}`

### Tuesday — Mid-week touch
- Status: `⬜`
- Mid-week AA?: `{{W4_TUE_AA_Y_N}}` · `{{W4_TUE_AA_TIME}}`
- Code?: `{{W4_TUE_CODE}}` → `{{W4_TUE_REWARD}}`
- Notes: `{{W4_TUE_NOTES}}`

### Wednesday — Lock content
- Status: `⬜`
- Sat ship list locked: `{{W4_WED_SHIP_LIST}}`
- Patch Writer bullets: `{{W4_WED_PATCH_BULLETS}}`
- Event end / next-cycle handoff notes: `{{W4_WED_HANDOFF}}`
- Notes: `{{W4_WED_NOTES}}`

### Thursday — Soft hype
- Status: `⬜`
- Teaser (finale or bridge): `{{W4_THU_TEASER}}` · Time confirm: `{{W4_THU_TIME_CONFIRM}}`
- Notes: `{{W4_THU_NOTES}}`

### Friday — **HYPE DAY** 🔥
- Status: `⬜`
- Hype post: `{{W4_FRI_HYPE}}`
- Patch Writer draft due / review: `{{W4_FRI_PATCH_REVIEW_BY}}`
- Codes staged: `{{W4_FRI_CODE_DRAFT}}`
- Ops + rollback for arc close: `{{W4_FRI_OPS}}`
- Notes: `{{W4_FRI_NOTES}}`

### Saturday — **DROP DAY** 🚀
- Status: `⬜`
- Update @ `{{SAT_DROP_TIME}}` · pillars: `{{W4_SAT_PILLARS}}`
  - Banner/characters: `{{W4_SAT_BANNER}}`
  - Egg/hatch or world: `{{W4_SAT_EGG_OR_WORLD}}`
  - Power/balance: `{{W4_SAT_POWER}}`
  - Arc finale / event end / bridge tease: `{{W4_SAT_EVENT}}` → ends `{{W4_SAT_EVENT_END}}`
- Patch post (Patch Writer): `{{W4_SAT_PATCH_POST}}`
- Code (update + optional “thanks / milestone”): `{{W4_SAT_CODE}}` → `{{W4_SAT_CODE_REWARD}}`
- **Admin Abuse:** `{{AA_WINDOW}}` · `{{W4_SAT_AA_SCRIPT}}`
- Monitor: `{{W4_SAT_MONITOR}}`
- Notes: `{{W4_SAT_NOTES}}`

### Sunday — Stabilize / celebrate + cycle retro
- Status: `⬜`
- Hotfix: `{{W4_SUN_HOTFIX}}`
- Recap / player thanks: `{{W4_SUN_RECAP}}`
- Metrics: `{{W4_SUN_METRICS}}`
- **4-week retro** (keep / cut / try): `{{W4_SUN_RETRO}}`
- Duplicate this template → next cycle: `{{NEXT_CYCLE_LABEL}}`
- Notes: `{{W4_SUN_NOTES}}`

---

## Quick-copy weekly strip (paste into Discord pins / staff channel)

```
+1 Anime Awakening — Week {{N}} ({{WEEK_DATES}})
Theme: {{WEEK_THEME}}
Mon: build
Tue: mid-week touch / optional AA {{TUE_AA}}
Wed: LOCK sat ship list
Thu: soft hype
FRI HYPE → Patch Writer draft due
SAT DROP @ {{SAT_DROP_TIME}} → code {{SAT_CODE}} → Admin Abuse {{AA_WINDOW}}
Sun: stabilize + recap
Pillars: {{PILLARS}}
```

---

## Sources (steal/raid Saturday-drop note)

1. https://www.eldorado.gg/blog/steal-a-brainrot-en/steal-a-brainrot-admin-abuse-schedule-explained/ — Sat update + Admin Abuse cadence (~3 PM ET), mid-week AA pattern, 30–45 min windows  
2. https://www.theclick.gg/steal-a-brainrot-saturday-update-time/ — Saturday package: new content, codes, balance, Admin Abuse follow-up  
3. https://skibidigames.com/roblox-steal-a-brainrot/admin-abuse/saturday-admin-abuse-time-and-event-guide/ — Sat AA timing, duration, spawn/chaos patterns  
4. https://foxbulletin.com/steal-a-brainrot-codes/ — Codes often update/milestone-tied, short-lived; Discord as primary source  
5. https://earnaldo.com/blog/steal-a-brainrot-update-log — Unbroken weekly Saturday update cadence example (content drops landing Saturday apart)

---

*Template for +1 Anime Awakening LiveOps · fill placeholders only · Fri hype / Sat drop*
