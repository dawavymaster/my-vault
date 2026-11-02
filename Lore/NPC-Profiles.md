---
title: NPC Profiles
created: 2026-11-02
tags:
  - lore
  - npc
  - dialogue
type: lore
status: draft
---

# NPC Profiles

Profiles for named NPCs: vendors ([[NPC-Vendors]]), faction contract givers ([[Faction-Politics]]) and hub characters. Each NPC gets one copy of the template below. Setting and tone: [[World-Bible#5. Tone]].

## 1. Rules
- Dialogue is for ages 10+, short (≤ 2 lines per bubble) and easy to localize. Avoid wordplay that won't translate.
- NPCs explain systems **in character**, but the key number (price, requirement) is always shown in plain text too.
- Dialogue never pressures players to spend money ([[Monetization-Guardrails]]).
- Dialogue tree IDs follow `npcId.node`, so they can be looked up as data by a `DialogueController` ([[Luau-Architecture]]).

## 2. Profile Template
Copy everything between the lines into a new `### <NPC Name>` section below.

---
### {{NPC Name}}
| Field | Value |
|---|---|
| **ID** | `snake_case_id` |
| **Role** | Vendor / Contract giver / Hub / Tutorial |
| **Faction** | [[Faction-Politics]] faction or *Independent* |
| **Location** | Hub Bazaar / [[Island-Tiers\|Crew Island]] / Biome + depth |
| **Gameplay function** | e.g. sells Tier I–II materials; gives Rustreach contracts |

**Motivations**
| Layer | Answer |
|---|---|
| Wants (surface) | |
| Needs (deeper) | |
| Fears | |
| Opinion of the [[World-Bible\|Squall]] | |
| Opinion of Driftwrights | |

**Speaking Style**
| Trait | Value |
|---|---|
| Register | Formal / casual / gruff / cheerful |
| Sentence length | Short / medium |
| Verbal tic or catchphrase | |
| Words they use | |
| Words they never use | |
| Sample line | "" |

**Default Dialogue Tree**
```
npcId.greet         "<greeting>"
├─ [What do you do?]     → npcId.about
├─ [Show me your wares]  → open shop UI          (vendors only)
├─ [Any work?]           → npcId.contracts       (contract givers only)
├─ [Tell me about <faction/biome>] → npcId.lore
└─ [Goodbye]             → npcId.bye

npcId.about         "<one-line role explanation>"          → npcId.greet
npcId.contracts     "<contract pitch>"   → open contract board
npcId.lore          "<one fact from World-Bible>"          → npcId.greet
npcId.bye           "<farewell>"
```
**Conditional lines** (on a Rep rank, an Island Tier or a first meeting):
| Condition | Node | Line |
|---|---|---|
| First meeting | `npcId.first` | |
| Rep ≥ 3 | `npcId.trusted` | |
| Island T3+ | `npcId.village` | |
---

## 3. Profiles
*(none yet: add NPCs here using the template)*

---

## Related
- [[World-Bible]] · [[Faction-Politics]]
- Gameplay: [[NPC-Vendors]] · [[Reputation-and-Zones]] · [[Expedition-Session-Loop]]

## LihFolk References
- [[Writing Dialogue for Roblox Players]]
- [[Dialogue System End to End]]
