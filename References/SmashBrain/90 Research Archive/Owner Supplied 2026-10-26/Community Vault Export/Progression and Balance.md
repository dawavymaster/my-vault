> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Progression and Balance

All numbers live in `ReplicatedStorage.GameBalance`. Change them there.

## Core loop
Power per hit = fighter power × bag × pets × rebirth × potion × upgrade × friend boost.
Stage enemy health = recommended power × 1.6 × clear seconds (12 s normal, 35 s boss), so at the recommended power a stage takes about 13 s and a boss about 40 s.

## World 1 stages
| Stage | Recommended Power | Wins |
|---|---|---|
| 1 | 10 | 1 |
| 2 | 50 | 2 |
| 3 (boss) | 200 | 5 |
| 4 | 1K | 10 |
| 5 | 5K | 25 |
| 6 (boss) | 20K | 50 |
| 7 | 100K | 100 |
| 8 | 300K | 250 |
| 9 (boss) | 1M | 500 |
| 10 | 3M | 1K |
| 11 | 10M | 2.5K |
| 12 (boss) | 30M | 5K |
| 13 | 100M | 10K |
| 14 | 300M | 25K |
| 15 (boss) | 1B | 50K |

World 2: 1.5B power at Stage 1, about ×3.16 per stage; wins from 100K, ×1.5 per stage.

## Rebirths
- Level comes from Power (level 2 at 50, then ×1.25 per level).
- Rebirth needs a level: **10 / 20 / 32**, then 43, 46, … (+3 per rebirth to 10, then +1).
- Rebirth multiplier: 1x → 2x → 3x … (shown as real multipliers to players).
- Auto Rebirth game pass rebirths for you when ready.

## Fighters (World 1)
Starter +1 · Luffy +2 (1 win) · Deku +5 · Tanjiro +10 · Nezuko +25 · Zenitsu +60 · Levi +150 · Killua +400 · Zoro +1K · Itadori +3K · Denji +8K · Ichigo +22K · Naruto +60K (300K wins).
World 2: Gon +350K … Saitama +6B.
Exclusives: Gear 5 Luffy (+500, 270 R$), UI Goku (W2, 270 R$), Kurama Naruto (1.5× best owned, 540 R$).

## Training bags
World 1: ×1 free, then ×4/10/20/35/50 at 2/4/6/8/10 rebirths. Robux: ×10 (90), ×50 (180), ×250 (585).
World 2: ×50 … ×500 at 15-100 rebirths. Robux bags shared with World 1 passes.

## Eggs
Basic Egg 5 wins (Dog ×2 … Dragon ×10) · Barn Egg 2.5K (×6-16) · Snow Egg 500K · Frost Egg 100M.

## Changes made from analytics
- Enemy HP was 3× too high (assumed 4 hits/s): fixed.
- Stages 3/4/5 eased to 200 / 1K / 5K; Stage 6 30K → 20K.
- Rebirth 2 and 3 levels 25/40 → 20/32 (55% of players quit between rebirth 1 and 2).

See [[Analytics Log]].
