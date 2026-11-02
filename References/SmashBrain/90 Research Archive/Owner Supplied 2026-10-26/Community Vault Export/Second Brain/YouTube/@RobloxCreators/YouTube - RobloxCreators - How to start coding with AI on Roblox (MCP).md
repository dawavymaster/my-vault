> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to start coding with AI on Roblox (MCP)"
tags: [source/youtube, type/tool, lesson/video, guide, topic-studio-workflow, topic-scripting-luau, topic-education-tutorials]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=v8r1d80DxOY
video_id: "v8r1d80DxOY"
original_title: "How to start coding with AI on Roblox (MCP)"
date: 2026-06-11
duration: "3:55"
duration_seconds: 235
views: 80008
likes: 1107
comments: 92
chapters: 5
quality: keep
quality_score: 23.0
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to start coding with AI on Roblox (MCP)

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=v8r1d80DxOY) · 2026-06-11 · 3:55 · 80,008 views · 1,107 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[robloxcreators-v8r1d80DxOY-02_00021s_installing-dependencies.jpg|480]]

## Summary

A beginner setup guide for building Roblox games with an AI coding agent:
1. Install an editor (VS Code or Cursor), Roblox Studio and **Git**. Git is the safety net that lets you revert anything the agent breaks.
2. Download the "Wave Survival" starter repo.
3. Connect Studio to the folder with **Script Sync**.
4. Enable the **Studio MCP server** so the agent can read the game tree, create objects and run playtests.

Finish with a first Git commit so you always have a known-good state.

## Key steps

1. Install a text editor, Roblox Studio and Git (winget on Windows, Homebrew on macOS).
2. Unzip the starter repo into a `Wave Survival` folder. It has ServerScriptService (server logic), ReplicatedStorage (shared modules) and StarterPlayerScripts (client). The `.gitkeep` files only keep empty folders tracked.
3. Create a blank place and save it. `.rbxlx` (XML) is friendlier if you move to Rojo later.
4. Enable **Script Sync** and right-click each service folder in Studio to sync it with the matching disk folder (pick the Wave Survival folder).
5. Test: ask the agent to create a script that prints "Hello from ScriptSync". It should appear under ServerScriptService.
6. **Assistant → Manage MCP Servers**: enable MCP and pick your editor under **Quick connect**, or paste the JSON snippet for other tools.
7. Verify: ask the agent to list the Workspace via MCP, then to add test scripts and run a playtest.
8. `git init`, `git add .`, `git commit -m "initial"`. Later, use `git restore` to throw away bad agent changes.

## Code and settings

```text
git init
git add -A
git commit -m "Initial Wave Survival setup"
# undo uncommitted agent edits to a file:
git restore path/to/file.luau
```

## API check (Creator Docs, 2026-10-24)

- The Script Sync page now documents the feature without a beta label, so the "enable the beta and restart" step from the video may no longer be needed.
- Studio MCP docs: enable it under **Assistant Settings → MCP Servers**. Quick connect lists Antigravity, Codex CLI, Claude Code, Claude Desktop, Cursor, Gemini CLI and VS Code, with JSON or CLI setup for anything else.

## Chapters

- [0:00](https://www.youtube.com/watch?v=v8r1d80DxOY&t=0s) Introduction
- [0:13](https://www.youtube.com/watch?v=v8r1d80DxOY&t=13s) Installing dependencies
- [1:10](https://www.youtube.com/watch?v=v8r1d80DxOY&t=70s) Downloading resources
- [1:45](https://www.youtube.com/watch?v=v8r1d80DxOY&t=105s) Enabling script sync
- [2:31](https://www.youtube.com/watch?v=v8r1d80DxOY&t=151s) Connecting MCP

## Keyframes

![[robloxcreators-v8r1d80DxOY-02_00021s_installing-dependencies.jpg|360]]
[0:21](https://www.youtube.com/watch?v=v8r1d80DxOY&t=21s)

![[robloxcreators-v8r1d80DxOY-03_00078s_downloading-resources.jpg|360]]
[1:18](https://www.youtube.com/watch?v=v8r1d80DxOY&t=78s)

![[robloxcreators-v8r1d80DxOY-04_00113s_enabling-script-sync.jpg|360]]
[1:53](https://www.youtube.com/watch?v=v8r1d80DxOY&t=113s)

![[robloxcreators-v8r1d80DxOY-05_00159s_connecting-mcp.jpg|360]]
[2:39](https://www.youtube.com/watch?v=v8r1d80DxOY&t=159s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - AI-Assisted Dev
- Skill - Tooling (Rojo, CI, Testing)
- TikTok - cuhfilme - Link Claude Code to Roblox Studio (MCP)
- [[YouTube - RobloxCreators - How to make a game using AI on Roblox]]
- TikTok - cuhfilme - How to Make a Roblox Game in One Prompt (Setup)

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=v8r1d80DxOY&t=0s) Introduction**
>
> This video is for new developers and walks you through the process of getting your tools installed, connected, and ready to use in order to build Roblox games with AI assistance. No prior coding experience required.
>
> **[0:13](https://www.youtube.com/watch?v=v8r1d80DxOY&t=13s) Installing dependencies**
>
> To start, you guessed it, we need to download and install a bunch of stuff. The first one is a text editor and the world is awash with amazing options here. The most popular are Visual Studio Code and Cursor. I personally like Cursor since it has built-in support for numerous AI models and it's easy to connect to Roblox Studio, but use whichever you like. You also need Roblox Studio, our all-in-one IDE for building, testing, and publishing games on Roblox. Finally, you need Git, the free and open-source version control system from the creator of Linux. The benefit of Git is not just that you can track your changes over time or collaborate with a team. In this case, it's a safety net. If the AI agent ever does something you don't like, Git lets you revert to a known good state with a single command. You can build incrementally and safely rather than digging a deeper hole for yourself. You can install Git manually from git-scm.com, but if you're on Windows, you probably want to use winget.
>
> macOS users probably want to use Homebrew.
>
> **[1:10](https://www.youtube.com/watch?v=v8r1d80DxOY&t=70s) Downloading resources**
>
> Download our starter repository and unzip it to a folder named Wave Survival. Open the repository in your text editor and check it out. You should see three folders. Server Script Service holds server scripts, things like game logic, enemy AI, wave management, etc. Replicated storage holds modules that you can share code between the client and the server. Starter Player Scripts holds client scripts that run for each player. The .gitkeep files inside each folder are just placeholders so that Git will track the otherwise empty folders.
>
> **[1:45](https://www.youtube.com/watch?v=v8r1d80DxOY&t=105s) Enabling script sync**
>
> Next, we'll create a blank project in Roblox Studio and set up ScriptSync. Just a few clicks. When you save the file, either format works, but RBXLX lets you work with Rojo more easily down the road. Rojo is for more advanced developers, but it's an awesome option for file-based workflows. Check it out. ScriptSync is still in beta, so we have to enable it first, reboot Studio, and then set it up for each folder. Just right click, ScriptSync, choose the Wave Survival folder, not the pre-made folders, thank you, and Bob's your uncle. I mean, well, you're you're all set. I'm I'm not sure why I said that. I'm not English. Anyway, it's time it's finally time. In your text editor chat panel, prompt your AI agent to create a test script that prints "Hello from ScriptSync." In Roblox Studio, check out the explorer. You should see a script pop up under server script service.
>
> **[2:31](https://www.youtube.com/watch?v=v8r1d80DxOY&t=151s) Connecting MCP**
>
> So, we can script now, but Roblox Studio's MCP server enables a whole bunch of other functions, reading the game tree, creating objects, running and testing our game, and more. Let's enable it now. In the assistant window, choose manage MCP servers. Make sure MCP is enabled, and choose your text editor under quick connect. If you're using a different editor or AI coding tool, not a problem. Chances are very good you can get it working by copying and pasting the JSON snippet under setup instructions. All right, let's verify. Prompt the AI agent to use the MCP connection with Studio to read the current game tree and list everything in the workspace. Looks good to me. Now, let's create and run some test scripts to make sure everything's working. Just one more prompt. If you watch in Roblox Studio, check it out. The agent has added the scripts, but it's also started a play test and is verifying the output.
>
> Lastly, here's our safety net. We're happy with how everything is set up and want to build on top of this foundation, so let's do our initial Git commit. Two quick commands. At this point, you're ready to start developing. Your project is synced to Studio, your AI of choice can talk to it directly, and it's easy to revert to your previous commit or discard changes with Git restore. Check out the accompanying video to build a Wave Survival game. See you there. Hey.
