---
title: "UI Labs"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - ui
  - ui
  - tooling
  - plugin
---

# UI Labs

## TL;DR
- Studio plugin for storybooks: render UI components in isolation with controls.
- Supports [[Declarative UI - React-Lua and Fusion|Fusion]], [[Declarative UI - React-Lua and Fusion|React Lua]] and vanilla Instances.
- Stories are ModuleScripts (`*.story.luau`) synced via [[External Tooling - Rojo Wally Selene StyLua|Rojo]].

## Detailed Spec & Code
Component-driven development means building and testing each component in isolation before wiring it into gameplay. UI-Labs gives a hot-reloading preview panel with typed controls, like Storybook for the web.

Keep stories in `src/client` beside components. Linting/formatting run through [[External Tooling - Rojo Wally Selene StyLua|Selene]] and [[External Tooling - Rojo Wally Selene StyLua|StyLua]]. Test layout at multiple viewport sizes ([[Layout - Scale Offset and Constraints|UI Scaling and Layout]]) and preview effects like [[References/LihFolk/57 API and Concept Atlas/CanvasGroup|CanvasGroup]] fades and [[References/LihFolk/57 API and Concept Atlas/ViewportFrame|ViewportFrames]].

## Related
- Hub: [[MOC-UI-UX]]
- [[Declarative UI - React-Lua and Fusion|Fusion]]
- [[External Tooling - Rojo Wally Selene StyLua|Rojo]]
- [[Layout - Scale Offset and Constraints|UI Scaling and Layout]]
- [[References/LihFolk/57 API and Concept Atlas/CanvasGroup|CanvasGroup]]
- [[References/LihFolk/57 API and Concept Atlas/ViewportFrame|ViewportFrames]]
- [[References/LihFolk/57 API and Concept Atlas/TweenService|TweenService]]
- [[Community-Modules]]
- [[Strict Type Checking|Strict Mode]]
- [[Luau-Language-Server]]
- [[Events Signals and Connections|Connection Cleanup]]
