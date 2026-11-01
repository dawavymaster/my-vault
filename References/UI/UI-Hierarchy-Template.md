---
title: "{{title}}"
created: "{{date}}"
type: template
status: draft
screen:
controller:
tags:
  - reference
  - ui
  - ui-hierarchy
---

# {{title}}

> [!note] How to use
> Copy this file into `References/UI/`, fill it in, and set `type: reference`. One file per screen or panel.

**Screen:** <name> · **Opened by:** <input / event> · **Controller:** `src/client/Controllers/<Name>Controller.luau`

## Reference
- Source / mockup: <link or embedded screenshot>
- Layout notes: (anchor, safe area, mobile vs desktop)

## Instance Hierarchy
```
ScreenGui  <Name>UI          ResetOnSpawn=false, IgnoreGuiInset=?
└─ Frame  Root               AnchorPoint=, Position=, Size=
   ├─ UIListLayout / UIGridLayout
   ├─ UIPadding
   ├─ TextLabel  Title
   ├─ Frame  Content
   │  └─ (template rows cloned at runtime)
   └─ TextButton  Close
```

## Elements
| Instance | Class | Size / Position (UDim2) | Data bound to | Interaction |
|---|---|---|---|---|
| Root | Frame | | | |
| Title | TextLabel | | | — |
| Close | TextButton | | | Hides screen |

## States
| State | Visible elements | Trigger |
|---|---|---|
| Closed | — | |
| Open | Root | |
| Loading / Empty / Error | | |

## Style
| Token | Value |
|---|---|
| Background | `Color3.fromRGB()` |
| Accent | `Color3.fromRGB()` |
| Font / size | `Enum.Font.` / |
| Corner radius | `UDim.new(0, )` |

## Data & Remotes
- Display only. The server is the authority ([[Security-Standards]]).
- Listens to: `RemoteName` (server → client); validate the payload shape.
- Sends: `RemoteName` (client → server): intent only.

## Cleanup
- All connections, tweens and cloned rows go in the screen's Maid; clean it when the screen closes ([[Memory-Management]]).

---

## Related
- [[Luau-Architecture]] · [[Video-Breakdown-Template]]
