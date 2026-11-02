---
title: Feature packages — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/feature-packages/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/feature-packages/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Feature packages

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/feature-packages/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Feature packages are fully functional, customizable features that you can drag and drop directly into your game. Each feature package comes with:

- Functional back-end code for minimal engineering work
- Default UI components that you can customize to fit your unique aesthetics
- Built-in game design and UI/UX best practices
- Funnel analytics and insights

You can use feature packages to add new functionality and gameplay features to your games, improve your game's key metrics, and contribute to sustainable [live operations](../../production/game-design/liveops-essentials.md) (LiveOps).


 








<h2 style={{marginBottom: 12}}>Bundles</h2>



The **Bundles** feature package offers out-of-the-box functionality to sell collections of items to players at a discount.



<>






<div class="container"
style={{position: "relative", paddingBottom: "56.25%", height: 0}}>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/feature-packages/Bundles/Bundles-Intro.png)
</div>







<>
<Stepper activeStep={3} orientation="vertical">

<Step style={{marginTop: -36}}>
<StepLabel optional="Register your own in-game currency for players to purchase items.">

<h5 style={{marginTop: 36}}>Define currencies</h5>
</StepLabel>

</Step>

<Step style={{marginTop: -36}}>
<StepLabel
 optional="Select the items you want to bundle at a discount.">

<h5 style={{marginTop: 36}}>Choose items</h5>
</StepLabel>
</Step>
<Step style={{marginTop: -36}}>
<StepLabel optional="Create bundle prompts that anticipate player needs at key points of your game." >
<h5 style={{marginTop: 36}}>Customize prompts</h5>
</StepLabel>
</Step>
</Stepper>
</>






</>

<a href="../feature-packages/bundles.md">
  <Button
    variant="contained"
    size="large">
  Start creating
  </Button>
</a>







 








<h2 style={{marginBottom: 12}}>Missions</h2>



The **Missions** feature package offers out-of-the-box functionality to create missions that players can complete to achieve rewards and progress in your game.



<>






<div class="container"
style={{position: "relative", paddingBottom: "56.25%", height: 0}}>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/feature-packages/Missions/Missions-Intro.png)
</div>







<>
<Stepper activeStep={3} orientation="vertical">

<Step style={{marginTop: -36}}>
<StepLabel optional="Determine what players need to do to complete a mission.">

<h5 style={{marginTop: 36}}>Define tasks</h5>
</StepLabel>

</Step>

<Step style={{marginTop: -36}}>
<StepLabel
 optional="Add logic that updates task progress as players work on set objectives.">

<h5 style={{marginTop: 36}}>Track progress</h5>
</StepLabel>
</Step>
<Step style={{marginTop: -36}}>
<StepLabel optional="Create unique UI that matches the aesthetics of your games." >
<h5 style={{marginTop: 36}}>Customize menus</h5>
</StepLabel>
</Step>
</Stepper>
</>






</>

<a href="../feature-packages/missions.md">
  <Button
    variant="contained"
    size="large">
  Start creating
  </Button>
</a>







 








<h2 style={{marginBottom: 12}}>Season passes</h2>



The **Season Passes** feature package offers out-of-the-box functionality to create quests that players can complete to earn rewards during a pre-defined period of time.



<>






<div class="container"
style={{position: "relative", paddingBottom: "56.25%", height: 0}}>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/feature-packages/Season-Passes/Season-Passes-Intro.png)
</div>







<>
<Stepper activeStep={3} orientation="vertical">

<Step style={{marginTop: -36}}>
<StepLabel optional="Determine what players need to do to complete a quest.">

<h5 style={{marginTop: 36}}>Define quests</h5>
</StepLabel>

</Step>

<Step style={{marginTop: -36}}>
<StepLabel
 optional="Add logic that updates quest progress as players work on set objectives.">

<h5 style={{marginTop: 36}}>Track progress</h5>
</StepLabel>
</Step>
<Step style={{marginTop: -36}}>
<StepLabel optional="Create game-specific rewards to encourage players to progress through a season." >
<h5 style={{marginTop: 36}}>Customize rewards</h5>
</StepLabel>
</Step>
</Stepper>
</>






</>

<a href="../feature-packages/season-passes.md">
  <Button
    variant="contained"
    size="large">
  Start creating
  </Button>
</a>







 








<h2 style={{marginBottom: 12}}>Engagement rewards</h2>



The **Engagement Rewards** feature package is a customizable framework for offering in-game rewards for certain player activities, such as daily logins, login streaks, and time played.



<>






<div class="container"
style={{position: "relative", paddingBottom: "56.25%", height: 0}}>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/feature-packages/engagement/rewards.jpg)
</div>







<>
<Stepper activeStep={3} orientation="vertical">

<Step style={{marginTop: -36}}>
<StepLabel optional="Set up the core function to give players rewards.">

<h5 style={{marginTop: 36}}>Initialize the package</h5>
</StepLabel>

</Step>

<Step style={{marginTop: -36}}>
<StepLabel
 optional="Create rewards, provide thumbnails, and set reward criteria.">

<h5 style={{marginTop: 36}}>Add rewards</h5>
</StepLabel>
</Step>
<Step style={{marginTop: -36}}>
<StepLabel optional="Match the user interface to your game." >
<h5 style={{marginTop: 36}}>Customize the UI</h5>
</StepLabel>
</Step>
</Stepper>
</>






</>

<a href="../feature-packages/engagement-rewards.md">
  <Button
    variant="contained"
    size="large">
  Start creating
  </Button>
</a>

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
