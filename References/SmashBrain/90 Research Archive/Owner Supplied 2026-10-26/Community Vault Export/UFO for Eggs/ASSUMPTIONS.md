> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: assumptions
phase: 0
status: draft
updated: 2026-10-15
tags: [ufo-for-eggs]
---
# Assumptions (`ASSUMED` until verified)

## Design / numbers
| Item | Source | Verify by |
|---|---|---|
| Every Part 7 number ([[TUNING]]) | MP 7 | economy_sim + guardian_sim + Round 1 playtest |
| Pacing targets (Desert 30-45 min ... Dino 6-10 h) | MP 7.10 | economy_sim; fresh-profile tester logs (35.16) |
| Uniform taps hit PERFECT ~10 % on STANDARD | MP 11.6 | timing_sim |
| Run success: Farm >= 85 %, Forest 70-80 %, later 50-70 % | MP 1.5, 15.7 | guardian_sim bots, then playtests |
| Run repeatable in 60-120 s; 6-10 runs / 15 min | MP 1.2, 1.5 | Studio timestamps, playtest |
| Sessions 10-25 min; reward every 60-120 s | MP 1.3 | Creator Dashboard |
| Funnel: >= 60 % first launch < 90 s, >= 45 % first hatch | MP 1.5 | AnalyticsService funnel |
| Mentor retention targets (5-min 60 %, D1 20-30 %, D7 8-15 %, D30 3 %) | MP 1.5, 36 | dashboard after launch |
| Release value = income x 30; offline 2 h at 25 % | MP 17.2, 17.5 | sim |
| Modest numbers feel exciting enough | MP 39.3 | Round 1 interview |
| Egg Mass, beam tell etc. are fun | MP 39.4 | not built; backlog |

## Platform / API (verify in docs or Studio)
| Item | Source | Verify by |
|---|---|---|
| `Player:GetNetworkPing()` is one-way | MP 11.2, 37.6 (COMMUNITY) | Studio test with known ping |
| `AddReplicationFocus` + `RequestStreamAroundAsync` keep the strip loaded at ~1,100 st/s | MP 12.2, 38.28 | Phase 3 spike, pop-in notes |
| UnreliableRemoteEvent 900-byte cap, ~500 req/s | MP 37.6 | buffer-pack test |
| Perf budgets: 30 FPS low-end, <= 800 draw calls, <= 650k tris, < 1.3 GB | MP 24 | MicroProfiler + owner's phone |
| DataStore budgets ample at 6 players | MP 38.4 | budget math in TUNING |
| Max players page path + server-fill option names | MP 38.44 | read the Configure Place page |
| Template session lock is safe without ProfileStore | template, MP 20.1 | T-090..T-093 |
| Kids/Select evaluation: early traffic 16+ | MP 37.2 | Audience Reach dashboard |
| Fonts FredokaOne / BuilderSans available | MP 38.29 | Studio |
| Lighting `LightingStyle = Soft` exists | MP 5.9, 38.34 | Studio property |

## Mentor claims (MP 36.12 - never facts)
Algorithm details, platform statistics, Robux/DevEx figures, ad rules of thumb, retention benchmarks, Studio shortcuts. Each needs source + date before a decision depends on it.

## Process
| Item | Verify by |
|---|---|
| Vault Throw an Egg data matches MP Ref A | owner answer ([[CONFLICTS]] A1) |
| Studio MCP can build the map (method 1) | list tools + harmless call, record in Roblox-MCP-Capabilities |
| Graphify available | skill exists (`graphify`); run a query in Phase 0 |
