---
title: Faction Politics
created: 2026-11-02
tags:
  - lore
  - factions
type: lore
status: draft
---

# Faction Politics

Each faction is tied to one biome and gives out **contracts** and **reputation** there ([[Reputation-and-Zones]]). Faction names are placeholders until the design is signed off.

## 1. Factions
| Faction (working name) | Biome | Believes | Wants from Driftwrights | Launch? |
|---|---|---|---|---|
| **The Keel Union** | Rustreach | The old fleet can fly again | Hull plating, engine parts, Warden Alloy | ✅ |
| **The Prism Circle** | Glasswind | Stormglass holds the old world's memory | Intact crystals, Eye Shards, records | ✅ |
| **The Choir Keepers** | Hollow Choir | The [[World-Bible\|Squall]] can be calmed by song | Silence-safe recovery of relics | Season 2 |
| **The Undertow Compact** | Undertow | The fallen city is a warning | Mapping, sealed vaults left closed | Season 3 |

## 2. Relationships
```mermaid
flowchart LR
  Keel[Keel Union] -- trade rivals --- Prism[Prism Circle]
  Prism -- uneasy allies --- Choir[Choir Keepers]
  Keel -- distrust --- Compact[Undertow Compact]
  DW((Driftwrights)) -->|contracts| Keel & Prism & Choir & Compact
```

- Driftwrights are **neutral contractors**. Working for one faction never costs reputation with another. This is a design rule: reputation never goes down ([[Multi-Tier-Progression]]).
- Rivalry shows up in **dialogue and contract flavour only**, never as a gameplay penalty.

## 3. How Politics Reach Gameplay
| Lore element | Gameplay surface | Note |
|---|---|---|
| Faction priorities | Contract types offered | [[Expedition-Session-Loop]] |
| Rep ranks = trust | Unlocks blueprints, zones, cosmetics | [[Reputation-and-Zones]] |
| Capstone blueprint | Faction's best-kept secret (Tier V) | [[Gear-Tiers]] |
| Faction cosmetics | Earned colours and banners | [[Monetization-Guardrails]]: never sold |
| Seasonal story beats | Season track themes | [[Season-Track]] |

## 4. Rank Titles (flavour)
| Rank | Title |
|---|---|
| 1–2 | Hired Hand |
| 3–4 | Trusted Salvager |
| 5–6 | Sworn Driftwright |
| 7 | Faction Champion |

## 5. Open Questions
- Does any faction know the truth about the Breaking ([[World-Bible#6. Open Questions]])?
- Should crews be able to fly a faction banner on their [[Island-Tiers|Crew Island]]?

---

## Related
- [[World-Bible]] · [[NPC-Profiles]]
- Loops: [[Meta-Loop]] · [[Core-Gameplay-Loops]]

## LihFolk References
- [[Quest Writing and Hooks]]
- [[Story State Flags and Chapter Saves]]
