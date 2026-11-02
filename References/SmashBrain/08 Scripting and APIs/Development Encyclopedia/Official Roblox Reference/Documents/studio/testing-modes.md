---
title: Studio testing modes — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: studio/testing-modes.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/testing-modes.md
license: CC-BY-4.0 prose; MIT code samples
---

# Studio testing modes

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/testing-modes.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import BetaAlert from '../includes/beta-features/beta-alert.md'
import PlaytestModes from '../includes/studio/playtest-modes.md'

Because of the underlying [client-server model](../projects/client-server.md) of the Roblox Engine, it's important that you test your game in various modes before [releasing it to the public](../production/publishing/publish-games-and-places.md#release-games). All of the testing options are accessible in the left portion of the mezzanine.

[Upstream media: Testing controls indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Controls.png)

## Playtesting

There are three common options for playtesting a game. Choose the desired option from the dropdown menu and click the **Play** button to its right to begin the playtest.

[Upstream media: Test option in the testing modes dropdown of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Mode-Test.png)

<PlaytestModes components={props.components} />

Once a playtest is running, additional options become available in the mezzanine.

[Upstream media: Additional options available during a playtest from Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Options.png)

<table>
<thead>
	<tr>
		<th>Action</th>
		<th>Shortcut</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>**Pause**&nbsp;/&nbsp;**Resume**</td>
		<td></td>
		<td>Lets you [pause/resume physics and animations](#pauseresume).</td>
	</tr>
	<tr>
		<td>**Stop**</td>
		<td><kbd>Shift</kbd><kbd>F5</kbd></td>
		<td>Stops simulation of the game and resets all objects and instances to how they were before the playtest.</td>
	</tr>
	<tr>
		<td>**Client** / **Server**</td>
		<td></td>
		<td>During playtesting in a "solo" mode (**Test** or **Test&nbsp;Here**), toggles between **Client** mode and **Server** mode. See [toggle client/server](testing-modes.md#toggle-clientserver) for details.</td>
	</tr>
</tbody>
</table>

### Toggle client/server

When testing in either **Test** or **Test Here** mode, Studio runs two separate simulations&nbsp;— one [client](../projects/client-server.md#client) simulation and one [server](../projects/client-server.md#server) simulation&nbsp;— which can provide a more accurate impression of how the game will execute in production.

While solo playtesting, you can toggle between **Client** and **Server** modes by clicking the **Client/Server** toggle button. When you toggle, the button changes to reflect the current simulation mode.



	

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Client.png)
    
Client

  

	

	

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Server.png)
    
Server

  

	




Depending on the simulation mode, control of your character and the camera changes as follows:





### Client Mode


	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/debugging/Client-Server-Toggle-3D-Client.jpg)
    
In **Client** mode, the 3D viewport is surrounded by a **blue** border and the simulation uses your character controls and camera setup. This testing mode is a close simulation of the game running on the Roblox application, without multiple players.

  





### Server Mode


	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/debugging/Client-Server-Toggle-3D-Server.jpg)
    
In **Server** mode, the 3D viewport is surrounded by a **green** border and your character is inserted but is not under your control. You can move about the place with a free‑floating camera, select objects, and inspect their properties.

  






Within the [Explorer](explorer.md) window hierarchy, certain objects only exist in their expected containers.

<GridContainer numColumns="2">
  

    [Upstream media: Explorer window showing items that exist on client only](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/debugging/Client-Server-Toggle-Explorer-Client.png)
    
In **Client** mode, the expected client-side objects are present in the hierarchy, including those copied over from [StarterPack](../reference/engine/classes/StarterPack.md) to the player's [Backpack](../reference/engine/classes/Backpack.md) and from [StarterPlayer](../reference/engine/classes/StarterPlayer.md) into the player's [PlayerScripts](../reference/engine/classes/PlayerScripts.md).

  

  

    [Upstream media: Explorer window showing items that exist on server only](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/debugging/Client-Server-Toggle-Explorer-Server.png)
    
In **Server** mode, the expected server-side objects are present in the hierarchy, including scripts in [ServerScriptService](../reference/engine/classes/ServerScriptService.md) and objects you placed in [ServerStorage](../reference/engine/classes/ServerStorage.md).

  

</GridContainer>

In the [Output](output.md) window, messages are labeled **blue** (client) or **green** (server), indicating their origin from either the client or server. For messages output from [ModuleScripts](../reference/engine/classes/ModuleScript.md), the label color is determined by whether the module was called from a client-side [LocalScript](../reference/engine/classes/LocalScript.md) or from a server-side [Script](../reference/engine/classes/Script.md).

[Upstream media: Output window showing green label for server output and blue label for client output](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Output-Window-Client-Server-Labels.png)

### Pause/resume

While solo playtesting, the **Pause/Resume** button is useful for debugging ephemeral scenes and mechanisms, without disabling rendering.

[Upstream media: Pause/Resume button indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Pause.png)

By default, pausing and resuming acts upon both the client **and** server. If you wish to pause or resume only the client **or** server:

1. Set the [client/server toggle](#toggle-clientserver) based on which simulation you want to pause/resume.
2. Click the small arrow on the **Pause/Resume** button and select the alternate option of **Pause/Resume&nbsp;Client** or **Pause/Resume&nbsp;Server**. Clicking the button will then pause or resume only that side of the simulation.

When the simulation is paused, you can **step forward** 1/60th of a second (60&nbsp;Hz) by clicking the **Step&nbsp;Forward** button. Like the **Pause/Resume** button to its left, clicking the small arrow lets you select stepping for only the client **or** server based on the [client/server toggle](#toggle-clientserver).

[Upstream media: Step Forward button indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Step-Forward.png)

Note the following technical details in relation to pause/resume:

- Although [Animations](../reference/engine/classes/Animation.md) are not based on physics, these toolbar buttons also pause/resume animations.
- Pausing or resuming has no effect on running scripts.
- Only the [RunService](../reference/engine/classes/RunService.md) callbacks [PreAnimation](../reference/engine/classes/RunService.md), [PreSimulation](../reference/engine/classes/RunService.md), [PostSimulation](../reference/engine/classes/RunService.md), and [Stepped](../reference/engine/classes/RunService.md) pause or resume through these toolbar buttons. Other callbacks ([PreRender](../reference/engine/classes/RunService.md), [Heartbeat](../reference/engine/classes/RunService.md), and [RenderStepped](https://create.roblox.com/docs/reference/engine/classes/RunService.md%29) continue to fire, maintaining normal functionality of camera scripts, rendered visualizations, and plugins.

## Multi-client simulation

The **Server & Clients** option from the dropdown menu lets you launch multiple sessions of Studio, one acting as the server and each other acting as a client. This testing mode is a valuable tool for comparing how a client "sees" other clients within the game.

1. With the **Server & Clients** option selected in the dropdown menu, choose the number of client sessions to test. Usually 1–2 clients is sufficient, although you can simulate up to eight.

   [Upstream media: Server & Clients option in the testing modes dropdown of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Mode-Server-Clients.png)

1. Press the **Play** button or <kbd>F7</kbd> to begin the client-server simulation.
1. When you're finished testing, press the **End&nbsp;Session** button from any of the simulation sessions to close all simulated clients and the simulated server.

   [Upstream media: End Session indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-End-Session.png)

## Party simulation

The **Party Simulator** allows you to test and debug games that use party-related APIs directly within Studio, without needing to publish and coordinate multiple devices. This tool lets you configure and emulate parties for test players in your [Server & Clients](#multi-client-simulation) play tests.

When play testing, Party Simulator automatically assigns all test players to the configured simulated parties.

[Upstream media: Party Emulator displaying simulated parties and various assignment options](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Party-Simulator.png)

If Party Simulator is enabled:

- Each [Player.PartyId](../reference/engine/classes/Player.md) property reflects the Party Simulator assignments.
- [SocialService:GetPartyAsync()](../reference/engine/classes/SocialService.md) returns a simulated table of party data.
- [SocialService:GetPlayersByPartyId()](../reference/engine/classes/SocialService.md) returns a list of [Player](../reference/engine/classes/Player.md) instances assigned to the provided [Player.PartyId](../reference/engine/classes/Player.md).

You can adjust the number of local test players at any time using Studio's [Server & Clients](#multi-client-simulation) setting. When the test player count changes, the emulator automatically updates to include or remove players in the configuration.

## Collaborative testing

If you're working on a game with others in [collaboration](../projects/collaboration.md) mode, you can test with other collaborators as follows:

1. Select **Team Test** in the dropdown menu and press the **Play** button to open a new Studio session with your character inserted.

   [Upstream media: Team Test option in the testing modes dropdown of Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Mezzanine-Testing-Mode-Team-Test.png)

1. Other collaborators can then join by pressing the **Play** button from the mezzanine in their Studio session.

   

   Only one team test session can run at any given time. To close a session and kick out all testers, click the **End&nbsp;Session** button.
   


## Device simulation

Use [Device Simulator](device-simulator.md) to preview how your experience looks and behaves on a device you don't have in front of you, including its screen dimensions, pixel density, on-screen keyboard, and touch input. Device Simulator pairs with [Controller Emulator](controller-emulator.md) to emulate the gamepads, VR controllers, handhelds, and TV remotes players use to control your experience.

## Network simulation

Use [Network Simulator](network-simulator.md) to add latency, jitter, and packet loss to Studio [playtest](#playtesting) connections and reproduce the network conditions players encounter on wired, Wi-Fi, and mobile connections. This is especially useful for testing games that use [Server Authority](../projects/server-authority/index.md), since prediction and rollback/resimulation mechanisms are sensitive to networking conditions, and for testing [UnreliableRemoteEvents](../reference/engine/classes/UnreliableRemoteEvent.md), which might be lost or arrive out of order.

## Scripted testing

In addition to the interactive testing tools above, Studio exposes services that let you drive testing programmatically from a plugin or build pipeline. All three services are Studio-only and do nothing when run in a published experience.

<table>
	<thead>
		<tr>
			<th>Service</th>
			<th>Purpose</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>[StudioDeviceSimulatorService](../reference/engine/classes/StudioDeviceSimulatorService.md)</td>
			<td>Scriptable [device simulation](device-simulator.md). Browse device presets, switch the active device, override resolution and DPI, control orientation and scaling, and create custom device profiles that persist to disk.</td>
		</tr>
		<tr>
			<td>[StudioTestService](../reference/engine/classes/StudioTestService.md)</td>
			<td>Programmatic [multi-client simulation](#multi-client-simulation). Start a server with up to 8 simulated clients, add players mid-session, pass arguments into the test, trigger client disconnects, and end tests from the server.</td>
		</tr>
		<tr>
			<td>[VirtualInput](../reference/engine/classes/VirtualInput.md)</td>
			<td>Simulated mouse, keyboard, and pointer events that are processed exactly like real hardware input. Obtain an instance from [UserInputService:CreateVirtualInput()](../reference/engine/classes/UserInputService.md).</td>
		</tr>
	</tbody>
</table>

These services enable include cross-device multiplayer testing (cycle through device profiles and launch a multiplayer test at each), player join/leave stress testing, orientation regression testing, and end-to-end UI flow automation.

## VR headsets

If you'd like to support virtual reality (VR) headsets for your game, make sure to test or [emulate](#vr-emulation) VR in Studio.

### VR emulation

**VR emulation** lets you test VR games in Studio without a physical headset. Just like emulating any other device, use [Device Simulator](device-simulator.md) to choose a **Headset** device such as **Meta&nbsp;Quest&nbsp;2** or **Meta&nbsp;Quest&nbsp;3**. [Controller Emulator](controller-emulator.md) automatically selects the appropriate controller for the headset.




[Upstream media: The Controller Emulator with a Quest 3 controller.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Controller-Emulator-VR.png)


[Upstream media: Emulator with a Quest 3 emulation.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Emulator-Viewport-VR.jpg)




The combination of a headset and multiple controllers, each with motion tracking, make VR emulation more complex:

- For motion tracking emulation, press <kbd>Alt</kbd><kbd>1</kbd> (<kbd>⌥</kbd><kbd>1</kbd>) to lock the mouse to and unlock the mouse from the viewport.

- Use <kbd>Shift</kbd><kbd>&larr;</kbd> or <kbd>Shift</kbd><kbd>&rarr;</kbd> to switch between common combinations of the headset, left controller, and right controller. For example, you might use the **Headset** option to look around as you walk forward with the left controller button, but then switch to the **Right&nbsp;Controller** when you need to use motion controls to aim at a target.

### Headset configuration

Studio supports testing for all VR headsets that are compatible with [OpenXR](https://www.khronos.org/openxr/), the open‑source industry standard providing access to VR.



Currently, testing in VR is only supported on Windows.



To enable Studio testing in VR, you must connect your headset to your PC and configure the OpenXR runtime **before** launching Studio. If you've already launched Studio, quit and complete the configuration steps first.

If you only have one VR headset, installing the corresponding VR app automatically configures the runtime for you. If you have multiple headsets, you must set up the runtime manually and make sure to **only** configure the one that you want to use for testing.

The following steps are for the two most common VR apps:

- SteamVR for headsets such as the HTC Vive and Valve Index.
- Oculus for headsets such as the Meta Quest and Oculus Rift.





### Steam VR



1. Install and open the SteamVR app on your computer.
2. Under **SteamVR Settings**, select the **Developer** tab. Then select **Show Advanced Settings**.
3. Set SteamVR as OpenXR runtime.
4. Turn the controllers on by pressing the **System** button until you hear a beeping sound.
   - To turn the controller off, press and hold the **System** button until you hear the same beeping sound.

If you follow the steps correctly, the status icons on the SteamVR app and the status lights on the hardware should all be green, indicating that the configuration is completed.



When you quit the SteamVR app, the controllers automatically turn off. The controllers also automatically turn off after being idle for a period of time.







### Oculus VR



1. Install and open the Oculus app on your computer.
2. Confirm that your device is connected and the status is ready.
3. Under **Settings / General** in the Oculus app, select **OpenXR Runtime**.
4. <Chip label="OPTIONAL" size="small" variant="outlined" /> Bring up the **Devices** tab and find your headset to confirm the configuration by checking if the status is green without errors.



When using Oculus VR, ensure the following:
- At minimum, Oculus drivers require an NVIDIA GeForce GTX 1060 graphics card or equivalent.
- If you are using a Quest 2 with a link cable, you must enable the link inside the headset.








### Roblox Quest app

You can test your game in the Roblox app on Quest without linking your headset to your computer. Use the following steps to access your game on your headset in this mode:

1. In Studio, [publish your game](../production/publishing/publish-games-and-places.md#publish-games).
2. Using your [Creator Dashboard](https://create.roblox.com/dashboard/creations) or the link in Studio, open the game page in your web browser.
3. On the game page, add the game to your favorites by clicking the **Favorite** icon.
4. Using your headset, open the standalone Roblox app.
5. Scroll down to the **Favorites** section in the home page and run your game.

### Studio VR mode

After [configuring your headset](#headset-configuration), you can turn on the Studio VR testing mode through the following steps:

1. In the **File** menu, select **Studio Settings**.
2. Select **Rendering**.
3. Under **General** settings, turn on **Enable VR Mode**.

You can now test your game using your VR headset using any of the available [playtest options](#playtesting). During a VR testing session, if your headset cable disconnects or you close the Roblox Studio Beta app on the headset, you'll need to restart Studio to re-run testing.

## Player emulation

For detailed emulation of game [localization](../production/localization/index.md) and content policies, you can test through the **Player&nbsp;Emulator**, accessible from Studio's **Test** menu.

With the emulator window open, toggle on **Enable Test Profile**. Emulation will remain as toggled (enabled or disabled) even if you close the window.

Lower down in the window, commonly used options include:

<table>
	<thead>
		<tr>
			<th>Option</th>
			<th>Description</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>**Locale**</td>
			<td>Lets you emulate a [localized](../production/localization/index.md) language while playtesting.</td>
		</tr>
		<tr>
			<td>**Pseudolocalize**</td>
			<td>Swaps out characters with similar but slightly different characters so that it's easy to identify which strings are going through the [translation](../production/localization/index.md) system. Enabling this helps you identify **unlocalized** text without having to change the emulation language. For example:<ul><li>
`Bloxy Cola` &nbsp;&rang;&nbsp; `ßℓôж¥ Çôℓá`
</li><li>
`Dominus Empyreus` &nbsp;&rang;&nbsp; `Ðô₥ïñúƨ É₥ƥ¥řèúƨ`
</li></ul></td>
		</tr>
		<tr>
			<td>**Elongate**</td>
			<td>Elongates text strings by a factor defined via the slider. For example:<ul><li>
`Bloxy Cola` &nbsp;&rang;&nbsp; `Bloooxyy Coolaa` (50% longer)
</li><li>
`Dominus Empyreus` &nbsp;&rang;&nbsp; `Doomiinuus Eempyyreus` (30% longer)
</li></ul>Using elongation helps you identify places where your user interfaces might not be able to handle text that's longer than the default translated text. Note that Spanish is on average 30% longer than English and the equivalent for German is even longer. Also note that this only affects text that goes through the [translation](../production/localization/index.md) system.</td>
		</tr>
		<tr>
			<td>**Region**</td>
			<td>Lets you emulate a player's country/region while playtesting; this selection may impact other toggles and checkboxes in the window as outlined in [GetPolicyInfoForPlayerAsync()](../reference/engine/classes/PolicyService.md).</td>
		</tr>
	</tbody>
</table>

Related: [Subject index](../../Indexes/studio.md) · [Reference home](../../INDEX.md)
