---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/default-bindings.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/default-bindings.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/default-bindings.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Roblox provides default input bindings for movement, camera control, and basic environment interaction&nbsp;— Roblox players are familiar with these controls, so you should only override them in specific cases. Also note that the **reserved** inputs cannot be overridden and will always operate with their intended purpose.





### Roblox Reserved


<table>
<thead>
	<tr>
		<th>Action</th>
		<th width="23%">Mouse/Keyboard</th>
		<th width="23%">Gamepad</th>
		<th width="23%">Touch</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Open Roblox menu</td>
		<td><kbd>Esc</kbd></td>
		<td><kbd>Start</kbd> button ([ButtonStart](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29)</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>[Developer Console](../studio/developer-console.md)</td>
		<td><kbd>F9</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>Fullscreen mode (Windows)
Show desktop (Mac)</td>
		<td><kbd>F11</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>Record video (Windows)</td>
		<td><kbd>F12</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>Take screenshot</td>
		<td><kbd>PrintScreen</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
</tbody>
</table>





### Character


<table>
<thead>
	<tr>
		<th>Action</th>
		<th width="23%">Mouse/Keyboard</th>
		<th width="23%">Gamepad</th>
		<th width="23%">Touch</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Move forward</td>
		<td><kbd>W</kbd> <kbd>↑</kbd></td>
		<td>Press up on primary thumbstick</td>
		<td>Press up on virtual thumbstick</td>
	</tr>
	<tr>
		<td>Move backward</td>
		<td><kbd>S</kbd> <kbd>↓</kbd></td>
		<td>Press down on primary thumbstick</td>
		<td>Press down on virtual thumbstick</td>
	</tr>
	<tr>
		<td>Move left</td>
		<td><kbd>A</kbd></td>
		<td>Press left on primary thumbstick</td>
		<td>Press left on virtual thumbstick</td>
	</tr>
	<tr>
		<td>Move right</td>
		<td><kbd>D</kbd></td>
		<td>Press right on primary thumbstick</td>
		<td>Press right on virtual thumbstick</td>
	</tr>
	<tr>
		<td>Jump</td>
		<td><kbd>Space</kbd></td>
		<td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonA-Xbox.png)&nbsp;[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonA-PS.png)</td>
		<td>Tap virtual jump button</td>
	</tr>
</tbody>
</table>





### Interface / Inventory




The following action inputs are reserved unless you [disable the respective feature](../players/disable-ui.md).


<table>
<thead>
	<tr>
		<th>Action</th>
		<th width="23%">Mouse/Keyboard</th>
		<th width="23%">Gamepad</th>
		<th width="23%">Touch</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Open text chat</td>
		<td><kbd>/</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>Show/hide players list</td>
		<td><kbd>Tab</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>Toggle backpack</td>
		<td><kbd>`</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>Equip/unequip tools</td>
		<td><kbd>0</kbd>-<kbd>9</kbd></td>
		<td>Swap between tools using front‑left and front‑right triggers ([ButtonL1](../reference/engine/enums/KeyCode.md) and [ButtonR1](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29)</td>
		<td>Tap on-screen tool icons</td>
	</tr>
	<tr>
		<td>Use equipped tool</td>
		<td>Click left mouse button</td>
		<td>Back‑right trigger ([ButtonR2](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29)</td>
		<td>Tap on screen</td>
	</tr>
	<tr>
		<td>Drop equipped tool</td>
		<td><kbd>Backspace</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>Toggle **UI selection** mode&sup1;</td>
		<td><kbd>&#92;</kbd></td>
		<td><kbd>Select</kbd> button ([ButtonSelect](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29)</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>Navigate among interactive UI elements while in **UI&nbsp;selection** mode</td>
		<td><kbd>↑</kbd> <kbd>↓</kbd> <kbd>←</kbd> <kbd>→</kbd>
<kbd>W</kbd> <kbd>S</kbd> <kbd>A</kbd> <kbd>D</kbd></td>
		<td>Primary thumbstick ([Thumbstick1](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29) or D‑pad ([DPadUp](../reference/engine/enums/KeyCode.md); [DPadDown](../reference/engine/enums/KeyCode.md); [DPadLeft](../reference/engine/enums/KeyCode.md); [DPadRight](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29)</td>
		<td></td>
	</tr>
	<tr>
		<td>Activate an interactive UI element while in **UI&nbsp;selection** mode</td>
		<td><kbd>Enter</kbd></td>
		<td>Back‑right trigger ([ButtonR2](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29)</td>
		<td></td>
	</tr>
	<tr>
		<td>Scroll up/down/left/right in selected [ScrollingFrame](../reference/engine/classes/ScrollingFrame.md) while in **UI&nbsp;selection** mode</td>
		<td><kbd>PageUp</kbd>
<kbd>PageDown</kbd>
<kbd>Home</kbd>
<kbd>End</kbd></td>
		<td>Secondary thumbstick ([Thumbstick2](https://create.roblox.com/docs/reference/engine/enums/KeyCode.md%29)</td>
		<td></td>
	</tr>
</tbody>
</table>


&sup1; If [GuiNavigationEnabled](../reference/engine/classes/GuiService.md) is enabled (default)






### Camera


<table>
<thead>
	<tr>
		<th>Action</th>
		<th width="23%">Mouse/Keyboard</th>
		<th width="23%">Gamepad</th>
		<th width="23%">Touch</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Move camera view around</td>
		<td>While holding right mouse button</td>
		<td>Move secondary thumbstick</td>
		<td>Touch-drag around screen</td>
	</tr>
	<tr>
		<td>Zoom camera in/out</td>
		<td>Mouse scroll wheel
<kbd>I</kbd>/<kbd>O</kbd></td>
		<td>Press secondary thumbstick</td>
		<td>Pinch in/out on screen</td>
	</tr>
	<tr>
		<td>Rotate camera left or right</td>
		<td><kbd>←</kbd> <kbd>→</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
	<tr>
		<td>Toggle mouse lock&sup2;</td>
		<td><kbd>Shift</kbd></td>
		<td>
N/A
</td>
		<td>
N/A
</td>
	</tr>
</tbody>
</table>


&sup2; If [EnableMouseLockOption](../reference/engine/classes/StarterPlayer.md) is enabled (default)

Related: [Subject index](../../Indexes/includes.md) · [Reference home](../../INDEX.md)
