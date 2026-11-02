---
title: AnalyticsService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AnalyticsService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnalyticsService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Collection of methods that allows you to track how users interact with your
experiences.


`AnalyticsService` is a collection of methods that allows you to track how
users interact with your experiences, specifically player progression,
in-experience economy, funnels, and custom events. For more information on
using this service, see
[Event types](../../../production/analytics/event-types.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Properties

### AnalyticsService.ApiKey

PlayFab API key. Must be set in order to use
[FireEvent](AnalyticsService.md).


This property contains the game's PlayFab API key. It must be set and
valid in order to use [FireEvent](AnalyticsService.md).


**Type:** string

**Tags:** ["Deprecated"]

**Deprecation Message:** This property is deprecated. Do not use it for new work.


**Security:** {"read": "LocalUserSecurity", "write": "LocalUserSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### AnalyticsService:FireCustomEvent

Fires a custom event with a custom event name and data.


This function triggers a custom event with a custom event name data.


**Code Samples:** ["analytics-event---custom"]

**Parameters**

- player (`Instance`): The player who triggered the custom event. `nil` if not player
related.


- eventCategory (`string`): User defined category. This should be the name of the event.


- customData (`Variant`): Optional. User defined data, could be a string, a number or a table.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated function is a variant of
`Class.AnalyticsService:LogCustomEvent()` which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:FireEvent

Report a custom event to PlayFab.


This function reports a custom event to PlayFab. The event is reported
using a **category** and **value**, where the category is a string and the
value can be a string or table. In order to use PlayFab, you must have a
valid [ApiKey](AnalyticsService.md) set.


**Parameters**

- category (`string`): 'The category of event to report. Cannot contain the following
characters: comma `,`, double quote `"` or newline characters `\r\n`'.


- value (`Variant`): A value to be serialized and reported. Serialized length must not
exceed 1 KiB, or 1024 bytes.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated in favor of more descriptive methods,
including `Class.AnalyticsService:LogCustomEvent()`,
`Class.AnalyticsService:LogEconomyEvent()`, and
`Class.AnalyticsService:LogProgressionEvent()`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:FireInGameEconomyEvent

Fire an event used to track player actions pertaining to the in-game


This function triggers an event used to track player actions pertaining to
the in-game economy. For example, it should be called to track when
players acquire or spend virtual items within the economy like currency.


**Code Samples:** ["analytics-event---economy"]

**Parameters**

- player (`Instance`): The player who triggered the economy event.


- itemName (`string`): The name of the item.


- economyAction (`AnalyticsEconomyAction`): Indicates the acquisition or spending of an in game resource.


- itemCategory (`string`): A user defined category for items such as "Vehicle," "Weapon.".


- amount (`int`): The amount of the currency.


- currency (`string`): The currency used. Examples: 'gold', 'gems', 'life.'.


- location (`Variant`): The event location. A dictionary that each key-value represents an
entry of location data. The key-value is a string-string pair. With
this you can query which are the most popular "stores" then maybe you
want to increase/lower the price for the stores.

See the example below:

```lua
local location = {
    ["placeDesc"] = "Dungeon1",
    ["levelDesc"] = "level2",
    ["mapDesc"] = "LeftChamberMap",
    ["storeName"] = "DarkSmith",
    ["userDefinedKey"] = "0005"
}
```


- customData (`Variant`): Optional. User defined data, could be a string, a number or a table.


**Returns**

- result (`()`): No return.


**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated function is a variant of
`Class.AnalyticsService:LogEconomyEvent()` which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:FireLogEvent

Fire a log event used to track errors and warnings experienced by players.


This function triggers an event used to track errors and warnings
experienced by players. For example, it could be called to indicate when a
function call fails, such as a datastore save or
[TeleportService:Teleport()](TeleportService.md). See the example below.


**Code Samples:** ["analytics-event---log"]

**Parameters**

- player (`Instance`): The player who triggered the error event, `nil` if not player related.


- logLevel (`AnalyticsLogLevel`): The specified log level (e.g. Debug, Error).


- message (`string`): User defined message.


- debugInfo (`Variant`): Optional. A dictionary which contains predefined keys including
"errorCode" and "stackTrace". Both keys values are strings. stackTrace
is a traceback of the current function call stack.


- customData (`Variant`): Optional. User defined data, could be a string, a number or a table.


**Returns**

- result (`()`): No return.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:FirePlayerProgressionEvent

Fire an event used to track player progression through the game.


This function triggers an event used to track player progression through
the game. For example, it should be called when a player starts an in-game
tutorial and again that player finishes the tutorial.


**Code Samples:** ["analytics-event---progression"]

**Parameters**

- player (`Instance`): The player who triggered the event.


- category (`string`): A user defined category for progression.


- progressionStatus (`AnalyticsProgressionStatus`): Indicates the status of the progression.


- location (`Variant`): The event location. A dictionary that each key-value represents an
entry of location data. The key-value is a string-string pair. With
this developers can query where is the most frequent location for a
specific progression event category. For example, the category could
be "LevelUp".


- statistics (`Variant`): Optional. A dictionary that each key-value represents an entry of
statistics data that allows developers to track any specific data that
they want to collect as players progress through their game. Key-Value
is a string-number pair.


- customData (`Variant`): Optional. User defined data, could be a string, a number or a table.


**Returns**

- result (`()`): No return.


**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated function is a variant of
`Class.AnalyticsService:LogProgressionEvent()` which should be used
instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:GetPlayerSegmentsAsync

Returns coarse player segment buckets for the current experience.


This server-only method returns coarse segment buckets for a player in the
current experience. Use these buckets at runtime to personalize content or
gate features for specific player groups. If a cached result is not
already available, the method may yield while the engine fetches the
segment data. Successfully fetched results are cached per player for the
lifetime of the server session.

If segment data is unavailable, this method does not throw. Instead, it
returns `HasData = false` and all enum fields are set to `Unknown`.

This method throws only when called from the client or when the `player`
argument is invalid.

The returned dictionary has the following structure:

<table>
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Description</th>
		</tr>
	</thead>
	<tr>
		<td><code>HasData</code></td>
		<td>bool</td>
		<td>Whether segment data was successfully retrieved for the player.</td>
	</tr>
	<tr>
		<td><code>ActivePayerStatus</code></td>
		<td><code>Enum.ActivePayerStatus</code></td>
		<td>The player's current payer status bucket for this experience.</td>
	</tr>
	<tr>
		<td><code>WhenUserFirstPlayed</code></td>
		<td><code>Enum.WhenUserFirstPlayed</code></td>
		<td>When the player first played this experience, represented as a bucket.</td>
	</tr>
	<tr>
		<td><code>PlatformSpenderStatus</code></td>
		<td><code>Enum.PlayerPlatformSpenderStatus</code></td>
		<td>The player's platform-wide spender status bucket, including whether the player falls outside the active spender bucket.</td>
	</tr>
	<tr>
		<td><code>ExperienceActivationStatus</code></td>
		<td><code>Enum.ExperienceActivationStatus</code></td>
		<td>Whether the player is new, active, lapsed, or reactivated in this experience, based on the last 30 days.</td>
	</tr>
	<tr>
		<td><code>EngagementLevel</code></td>
		<td><code>Enum.EngagementLevel</code></td>
		<td>How many days the player played this experience in the last 7 days, represented as a bucket.</td>
	</tr>
	<tr>
		<td><code>PlatformActivationStatus</code></td>
		<td><code>Enum.PlayerPlatformActivationStatus</code></td>
		<td>Whether the player is new, active, lapsed, or reactivated on Roblox, based on the last 60 days.</td>
	</tr>
	<tr>
		<td><code>UserNewReturningStatus</code></td>
		<td><code>Enum.UserNewReturningStatus</code></td>
		<td>Whether the player is new to this experience or has played it before.</td>
	</tr>
	<tr>
		<td><code>UserAcquisitionSource</code></td>
		<td><code>Enum.UserAcquisitionSource</code></td>
		<td>How the player first found this experience.</td>
	</tr>
</table>


**Code Samples:** ["AnalyticsService-GetPlayerSegmentsAsync"]

**Parameters**

- player (`Player`): The player whose segment buckets should be returned.


**Returns**

- result (`Dictionary`): A dictionary containing coarse player segment buckets for the current
experience.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:LogCustomEvent

Logs an event used to track custom metrics of a user in experience.


Logs an event used to track custom metrics of a user in experience. For
more information, see
[Custom events](../../../production/analytics/custom-events.md).


**Code Samples:** ["Log-Custom-Event"]

**Parameters**

- player (`Player`): The user who triggered the event.


- eventName (`string`): The name of the custom event.


- value (`double`): The value of the event that will be used in aggregation.


- customFields (`Dictionary`): Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:LogEconomyEvent

Logs an event used to track player actions related in experience.


Logs an event used to track player actions related in experience. For more
information, see
[Economy events](../../../production/analytics/economy-events.md).


**Code Samples:** ["AnalyticsService-LogEconomyEvent-IAP"]

**Parameters**

- player (`Player`): The user who triggered the event.


- flowType (`AnalyticsEconomyFlowType`): Should specify the direction that currency is flowing using
[AnalyticsEconomyFlowType](../enums/AnalyticsEconomyFlowType.md).


- currencyType (`string`): The name of the currency being added or removed, for example `"gold"`,
`"gems"`, or `"energy"`. Limited to 5 unique currency types per
experience.


- amount (`float`): The amount of currency being added or removed. This value should
always be positive.


- endingBalance (`float`): The user's balance after the currency has been added or removed. This
value should always be greater than or equal to `0`.


- transactionType (`string`): The type of transaction that occurred. While you're free to use any
transaction type, it's recommended to use the provided types from
[AnalyticsEconomyTransactionType](../enums/AnalyticsEconomyTransactionType.md) such as `"IAP"` or
`"ContextualPurchase"` to enable future insights from Roblox tools and
charts.

Because this field type is a string, you'll need to pass the `Name`
value of the enum. For example
[Enum.AnalyticsEconomyTransactionType.IAP.Name](../enums/AnalyticsEconomyTransactionType.md).

Limited to 20 unique types per experience.


- itemSku (`string`): Optional SKU of the item or bundle being purchased. This is a unique
identifier for the item being purchased. Limited to 100 unique SKUs
per experience.


- customFields (`Dictionary`): Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:LogFunnelStepEvent

Logs an event used to track user actions stepping through a pre-planned
funnel.


Logs an event used to track user actions stepping through a pre-planned
funnel. Funnel breakdowns only consider the user and event values from the
first step in a funnel session. See
[Funnel events](../../../production/analytics/funnel-events.md).


**Code Samples:** ["AnalyticsService-LogFunnelStepEvent-Shop"]

**Parameters**

- player (`Player`): The user who triggered the event.


- funnelName (`string`): The name of the funnel. This should be the same for all steps in the
funnel. Limited to 10 unique funnels per experience.


- funnelSessionId (`string`): Optional unique identifier for the funnel session. This should be the
same for all steps in the funnel.

Note that this field is only necessary for **recurring** funnels, for
example a purchase flow funnel or an item upgrade funnel. If you don't
have a natural funnel session identifier, it's recommended to use
[HttpService:GenerateGUID()](HttpService.md).


- step (`int`): The step number in the funnel. This should be unique for each step in
the funnel. All funnels start at step 1. Limited to steps 1-100.

Repeated steps by the same user in the same funnel session, or when
`funnelSessionId` is `nil` will be ignored.

Note that if any steps are skipped, the intermediate steps will be
considered completed.


- stepName (`string`): Optional name of the step in the funnel. This field is only used for
display purposes in Roblox-provided charts.


- customFields (`Dictionary`): Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:LogJourneyEvent

Logs a journey event used to track non-linear player paths through an
experience.


Logs a journey event used to track non-linear player paths through an
experience. Unlike funnels, which track ordered sequential steps, journeys
track graph-like player paths where players can move between named nodes
in any order. Each call records that a player reached a specific node
within a named journey. The resulting data is visualized as a Sankey
diagram in Creator Hub, showing how players distribute across paths in the
experience.


**Parameters**

- player (`Player`): The player who triggered the journey event.


- journeyName (`string`): The name of the journey. This should be the same for all nodes in the
journey. Cannot be empty and cannot contain a comma `,`, double quote
`"`, single quote `'`, or newline character.


- nodeName (`string`): The name of the node the player reached in the journey. Cannot be
empty, cannot contain a comma `,`, double quote `"`, single quote `'`,
or newline character, and cannot start with `__` (double underscore),
which is reserved.


- journeySessionId (`string`): Optional unique identifier for the journey session. This should be the
same for all nodes in a single session of the journey. If provided,
cannot contain a comma `,`, double quote `"`, single quote `'`, or
newline character.


- customFields (`Dictionary`): Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:LogOnboardingFunnelStepEvent

Logs an event used to track user actions stepping through an onboarding
funnel.


Logs an event used to track user actions stepping through an onboarding
funnel. Funnel breakdowns only consider the user and event values from the
first step in a funnel session. See
[Funnel events](../../../production/analytics/funnel-events.md).


**Code Samples:** ["AnalyticsService-LogOnboardingFunnelStepEvent-TwoSteps"]

**Parameters**

- player (`Player`): The user who triggered the event.


- step (`int`): The step number in the funnel. This should be unique for each step in
the funnel. All funnels start at step 1. Limited to steps 1-100.

Note that if any steps are skipped, the intermediate steps will be
considered completed.


- stepName (`string`): Optional name of the step in the funnel. This field is only used for
display purposes in Roblox-provided charts.


- customFields (`Dictionary`): Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:LogProgressionCompleteEvent

Logs an event for when a user has completed a level attempt.


Logs an event for when a user has completed a level attempt. This event
does not currently display in any Roblox-provided charts.


**Parameters**

- player (`Player`): The player who triggered the event.


- progressionPathName (`string`): The name of the progression path this event belongs to, such as a
world, chapter, or level group. This groups related progression events
together. Cannot be empty and cannot contain a comma `,`, double quote
`"`, single quote `'`, or newline character.


- level (`int`): The numeric level the player is progressing through within the
progression path.


- levelName (`string`): The name of the level associated with this event. This field is used
for display purposes in Roblox-provided charts.


- customFields (`Dictionary`): Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:LogProgressionEvent

Logs an event for when a user has started, completed, or failed a level
attempt.


Logs an event for when a user has started, completed, or failed a level
attempt. This event does not currently display in any Roblox-provided
charts.


**Parameters**

- player (`Player`): The player who triggered the event.


- progressionPathName (`string`): The name of the progression path this event belongs to, such as a
world, chapter, or level group. This groups related progression events
together. Cannot be empty and cannot contain a comma `,`, double quote
`"`, single quote `'`, or newline character.


- status (`AnalyticsProgressionType`): The progression status to record, provided as an
[AnalyticsProgressionType](../enums/AnalyticsProgressionType.md) value such as `Start`, `Complete`, or
`Fail`. The [AnalyticsService:LogProgressionStartEvent()](AnalyticsService.md),
[AnalyticsService:LogProgressionCompleteEvent()](AnalyticsService.md), and
[AnalyticsService:LogProgressionFailEvent()](AnalyticsService.md) methods are
shortcuts that set this status for you.


- level (`int`): The numeric level the player is progressing through within the
progression path.


- levelName (`string`): The name of the level associated with this event. This field is used
for display purposes in Roblox-provided charts.


- customFields (`Dictionary`): Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:LogProgressionFailEvent

Logs an event for when a user has failed a level attempt.


Logs an event for when a user has failed a level attempt. This event does
not currently display in any Roblox-provided charts.


**Parameters**

- player (`Player`): The user who triggered the event.


- progressionPathName (`string`): The name of the progression path this event belongs to, such as a
world, chapter, or level group. This groups related progression events
together. Cannot be empty and cannot contain a comma `,`, double quote
`"`, single quote `'`, or newline character.


- level (`int`): The numeric level the player is progressing through within the
progression path.


- levelName (`string`): The name of the level associated with this event. This field is used
for display purposes in Roblox-provided charts.


- customFields (`Dictionary`): Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AnalyticsService:LogProgressionStartEvent

Logs an event for when a user has started a level attempt.


Logs an event for when a user has started a level attempt. This event does
not currently display in any Roblox-provided charts.


**Parameters**

- player (`Player`): The player who triggered the event.


- progressionPathName (`string`): The name of the progression path this event belongs to, such as a
world, chapter, or level group. This groups related progression events
together. Cannot be empty and cannot contain a comma `,`, double quote
`"`, single quote `'`, or newline character.


- level (`int`): The numeric level the player is progressing through within the
progression path.


- levelName (`string`): The name of the level associated with this event. This field is used
for display purposes in Roblox-provided charts.


- customFields (`Dictionary`): Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#analyticsservice) — 16 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
