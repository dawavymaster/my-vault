---
title: "MOC: UI/UX & Component-Driven Design"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - moc
  - ui
---

# MOC: UI/UX & Component-Driven Design

## TL;DR
- Domain hub: 6 topics. Most link into the existing [[000 Home|LihFolk]] reference set; 1 are new gap notes in `Knowledge/04_UI_UX_&_COMPONENT_DRIVEN`.
- Each bullet gives the one-line rule; open the linked note for the full detail.
- Parent: [[Roblox-Dev-Hub]].

## Notes
- [[Declarative UI - React-Lua and Fusion|Fusion]]: Declarative reactive UI: state objects (`Value`, `Computed`, `ForPairs`) drive Instances.
- [[UI-Labs]] *(new)*: Studio plugin for storybooks: render UI components in isolation with controls.
- [[References/LihFolk/57 API and Concept Atlas/ViewportFrame|ViewportFrames]]: Renders 3D objects inside 2D UI via its own `CurrentCamera`.
- [[References/LihFolk/57 API and Concept Atlas/CanvasGroup|CanvasGroup]]: Composites descendants to one texture → `GroupTransparency`, `GroupColor3` apply to the whole tree.
- [[References/LihFolk/57 API and Concept Atlas/TweenService|TweenService]]: `TweenService:Create(inst, TweenInfo.new(t, style, dir), goals):Play()`.
- [[Layout - Scale Offset and Constraints|UI Scaling and Layout]]: Prefer Scale over Offset; lock shapes with `UIAspectRatioConstraint`.

## Adjacent Hubs
- [[MOC-Luau-Core]]
- [[MOC-Engine-DataModel]]
- [[MOC-Networking-Security]]
- [[MOC-Toolchain-DevOps]]
- [[MOC-Game-Systems]]
- [[MOC-Performance]]
- [[MOC-Monetization-Compliance]]
- [[MOC-Community-Resources]]
