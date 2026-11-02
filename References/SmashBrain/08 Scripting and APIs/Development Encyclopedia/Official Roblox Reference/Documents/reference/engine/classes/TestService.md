---
title: TestService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TestService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TestService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TestService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TestService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service used by Roblox to run controlled tests of the engine. It is
available for developers to use, to a limited degree.


`TestService` is a service used by Roblox internally to run analytical tests
on the engine.

Scripts that are executed inside of `TestService` (via
[TestService:RunAsync()](https://create.roblox.com/docs/reference/engine/classes/TestService.md%29) have access to special macros that directly
invoke functions under the service. Macros are essentially substitutions for
large blocks of code that shouldn't need to be rewritten each time you want to
call them.

#### RBX_CHECK

This macro does tests with calls to the [TestService:Check()](TestService.md) function.

<table size="small">
  <thead>
	<tr>
		<th>Macro</th>
		<th>Test Condition</th>
	</tr>
  </thead>
  <tbody>
	<tr>
		<td><code>RBX_CHECK(cond)</code></td>
		<td><code>cond == true</code></td>
	</tr>
	<tr>
		<td><code>RBX_CHECK_MESSAGE(cond, failMsg)</code></td>
		<td><code>cond == true</code></td>
	</tr>
	<tr>
		<td><code>RBX_CHECK_THROW(CODE)</code></td>
		<td><code>pcall(function() CODE end) == false</code></td>
	</tr>
	<tr>
		<td><code>RBX_CHECK_NO_THROW(CODE)</code></td>
		<td><code>pcall(function() CODE end) == true</code></td>
	</tr>
	<tr>
		<td><code>RBX_CHECK_EQUAL(a, b)</code></td>
		<td><code>a == b</code></td>
	</tr>
	<tr>
		<td><code>RBX_CHECK_NE(a, b)</code></td>
		<td><code>a ~= b</code></td>
	</tr>
	<tr>
		<td><code>RBX_CHECK_GE(a, b)</code></td>
		<td><code>a &gt;= b</code></td>
	</tr>
	<tr>
		<td><code>RBX_CHECK_LE(a, b)</code></td>
		<td><code>a &lt;= b</code></td>
	</tr>
	<tr>
		<td><code>RBX_CHECK_GT(a, b)</code></td>
		<td><code>a &gt; b</code></td>
	</tr>
	<tr>
		<td><code>RBX_CHECK_LT(a, b)</code></td>
		<td><code>a &lt; b</code></td>
	</tr>
  </tbody>
</table>

#### RBX_REQUIRE

This macro does tests with calls to the [TestService:Require()](TestService.md)
function.

<table size="small">
  <thead>
	<tr>
		<th>Macro</th>
		<th>Test Condition</th>
	</tr>
  </thead>
  <tbody>
	<tr>
		<td><code>RBX_REQUIRE(cond)</code></td>
		<td><code>cond == true</code></td>
	</tr>
	<tr>
		<td><code>RBX_REQUIRE_MESSAGE(cond, failMsg)</code></td>
		<td><code>cond == true</code></td>
	</tr>
	<tr>
		<td><code>RBX_REQUIRE_THROW(CODE)</code></td>
		<td><code>pcall(function() CODE end) == false</code></td>
	</tr>
	<tr>
		<td><code>RBX_REQUIRE_NO_THROW(CODE)</code></td>
		<td><code>pcall(function() CODE end) == true</code></td>
	</tr>
	<tr>
		<td><code>RBX_REQUIRE_EQUAL(a, b)</code></td>
		<td><code>a == b</code></td>
	</tr>
	<tr>
		<td><code>RBX_REQUIRE_NE(a, b)</code></td>
		<td><code>a ~= b</code></td>
	</tr>
	<tr>
		<td><code>RBX_REQUIRE_GE(a, b)</code></td>
		<td><code>a &gt;= b</code></td>
	</tr>
	<tr>
		<td><code>RBX_REQUIRE_LE(a, b)</code></td>
		<td><code>a &lt;= b</code></td>
	</tr>
	<tr>
		<td><code>RBX_REQUIRE_GT(a, b)</code></td>
		<td><code>a &gt; b</code></td>
	</tr>
	<tr>
		<td><code>RBX_REQUIRE_LT(a, b)</code></td>
		<td><code>a &lt; b</code></td>
	</tr>
  </tbody>
</table>

#### RBX_WARN

This macro does tests with calls to the [TestService:Warn()](TestService.md) function.

<table size="small">
  <thead>
	<tr>
		<th>Macro</th>
		<th>Test Condition</th>
	</tr>
  </thead>
  <tbody>
	<tr>
		<td><code>RBX_WARN(cond)</code></td>
		<td><code>cond == true</code></td>
	</tr>
	<tr>
		<td><code>RBX_WARN_MESSAGE(cond, failMsg)</code></td>
		<td><code>cond == true</code></td>
	</tr>
	<tr>
		<td><code>RBX_WARN_THROW(CODE)</code></td>
		<td><code>pcall(function() CODE end) == false</code></td>
	</tr>
	<tr>
		<td><code>RBX_WARN_NO_THROW(CODE)</code></td>
		<td><code>pcall(function() CODE end) == true</code></td>
	</tr>
	<tr>
		<td><code>RBX_WARN_EQUAL(a, b)</code></td>
		<td><code>a == b</code></td>
	</tr>
	<tr>
		<td><code>RBX_WARN_NE(a, b)</code></td>
		<td><code>a ~= b</code></td>
	</tr>
	<tr>
		<td><code>RBX_WARN_GE(a, b)</code></td>
		<td><code>a &gt;= b</code></td>
	</tr>
	<tr>
		<td><code>RBX_WARN_LE(a, b)</code></td>
		<td><code>a &lt;= b</code></td>
	</tr>
	<tr>
		<td><code>RBX_WARN_GT(a, b)</code></td>
		<td><code>a &gt; b</code></td>
	</tr>
	<tr>
		<td><code>RBX_WARN_LT(a, b)</code></td>
		<td><code>a &lt; b</code></td>
	</tr>
  </tbody>
</table>

#### Additional Macros

<table size="small">
<thead>
<tr>
<th>Macro</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>RBX_ERROR(msg)</code></td>
<td>Directly calls the <code>Class.TestService:Error()</code> function.</td>
</tr>
<tr>
<td><code>RBX_FAIL(msg)</code></td>
<td>Directly calls the <code>Class.TestService:Fail()</code> function.</td>
</tr>
<tr>
<td><code>RBX_MESSAGE(msg)</code></td>
<td>Directly calls the <code>Class.TestService:Message()</code> function.</td>
</tr>
</tbody>
</table>


**Inherits:** [Instance](Instance.md)

**Tags:** ["Service"]

**Memory Category:** Instances

## Properties

### TestService.AutoRuns

If set to `true`, the game will start running when the service's
[TestService:RunAsync()](TestService.md) method is called.


If set to `true`, the game will start running when the service's
[TestService:RunAsync()](TestService.md) method is called.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Physics

**Serialization:** {"can_load": true, "can_save": true}

### TestService.Description

A description of the test being executed.


A description of the test being executed.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### TestService.ErrorCount

Measures how many errors have been recorded in the test session.


Measures how many errors have been recorded in the test session.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Results

**Serialization:** {"can_load": false, "can_save": true}

### TestService.ExecuteWithStudioRun

When set to `true`, `TestService` will be executed when using the **Run**
action in Roblox Studio.


When set to `true`, `TestService` will be executed when using the **Run**
action in Roblox Studio.

Note that if the [NumberOfPlayers](TestService.md)
property is set to a value above `0`, running the game will open
`NumberOfPlayers + 1` Studio windows where one window is a server and the
rest are players connected to that server. Try to keep this value within a
rational range (1 to 8 players) or else your computer's CPU will get
overloaded.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Settings

**Serialization:** {"can_load": true, "can_save": true}

### TestService.Is30FpsThrottleEnabled

Sets whether or not the physics engine should be throttled to 30 FPS while
the test is being ran.


Sets whether or not the physics engine should be throttled to 30 FPS while
the test is being ran.


**Type:** boolean

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This has been deprecated and directly renamed to
`Class.TestService.ThrottlePhysicsToRealtime|ThrottlePhysicsToRealtime` to
better reflect its practical use.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Physics

**Serialization:** {"can_load": true, "can_save": false}

### TestService.IsPhysicsEnvironmentalThrottled

Sets whether or not the physics environment should be throttled while
running this test.


Sets whether or not the physics environment should be throttled while
running this test.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Physics

**Serialization:** {"can_load": true, "can_save": true}

### TestService.IsSleepAllowed

Sets whether or not physics objects will be allowed to fall asleep while
the test simulation is running.


Sets whether or not physics objects will be allowed to fall asleep while
the test simulation is running.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Physics

**Serialization:** {"can_load": true, "can_save": true}

### TestService.NumberOfPlayers

The number of players expected in this test, if any.


The number of players expected in this test, if any.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Settings

**Serialization:** {"can_load": true, "can_save": true}

### TestService.SimulateSecondsLag

Sets a specific amount of additional latency experienced by players during
the test session.


Sets a specific amount of additional latency experienced by players during
the test session.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Settings

**Serialization:** {"can_load": true, "can_save": true}

### TestService.TestCount

Measures how many test calls have been recorded in the test session.


Measures how many test calls have been recorded in the test session.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Results

**Serialization:** {"can_load": false, "can_save": true}

### TestService.ThrottlePhysicsToRealtime

Sets whether the test should be throttled to simulate time according to
real world time or as fast as possible.


Sets whether the test should be throttled to simulate time according to
real world time or as fast as possible.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Physics

**Serialization:** {"can_load": true, "can_save": true}

### TestService.Timeout

The maximum amount of time that tests are allowed to run for.


The maximum amount of time that tests are allowed to run for.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Settings

**Serialization:** {"can_load": true, "can_save": true}

### TestService.WarnCount

Measures how many warning calls have been recorded in the test session.


Measures how many warning calls have been recorded in the test session.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Results

**Serialization:** {"can_load": false, "can_save": true}

## Methods

### TestService:Check

Prints result of a condition to the output.


If `condition` is `true`, prints `Check passed:` followed by `description`
to the output in blue text. Otherwise, prints `Check failed:` followed by
`description` in red text.


**Code Samples:** ["TestService-Check1"]

**Parameters**

- condition (`boolean`): The boolean expression to evaluate as the test assertion.


- description (`string`): A label that identifies this check in the test output.


- source (`Instance`): The script instance that invoked the check, used for output
attribution. Defaults to `nil`.


- line (`int`): The line number in the source script where the check was called.
Defaults to `0`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### TestService:Checkpoint

Prints `Test checkpoint:` followed by a string to the output in blue text.


Prints `Test checkpoint:` followed by `text` to the output in blue text.


**Code Samples:** ["TestService-Checkpoint1"]

**Parameters**

- text (`string`): The message to print alongside the checkpoint label.


- source (`Instance`): The script instance that invoked the checkpoint, used for output
attribution. Defaults to `nil`.


- line (`int`): The line number in the source script where the checkpoint was called.
Defaults to `0`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### TestService:Done

Prints `Testing Done` to the output in blue text.


Prints `Testing Done` to the output in blue text.


**Code Samples:** ["TestService-Done1"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### TestService:Error

Prints a red error message to the output, prefixed by `TestService: `.


Prints a red error message (`description`) to the output, prefixed by
`TestService: `.


**Code Samples:** ["TestService-Error1"]

**Parameters**

- description (`string`): The error message text to display.


- source (`Instance`): The script instance that raised the error, used for output
attribution. Defaults to `nil`.


- line (`int`): The line number in the source script where the error was raised.
Defaults to `0`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### TestService:Fail

Indicates a fatal error in a `TestService` run.


Indicates a fatal error in a `TestService` run. If this is called inside
of a script running inside the service, it will initiate a breakpoint on
the line that invoked the error.


**Parameters**

- description (`string`): The failure message text to display.


- source (`Instance`): The script instance where the failure occurred, used for output
attribution. Defaults to `nil`.


- line (`int`): The line number in the source script where the failure was triggered.
Defaults to `0`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### TestService:isFeatureEnabled

Returns whether the named feature identified by `name` is currently
enabled.


Returns `true` if the feature identified by `name` is set to `true`, and
`false` if it is set to any other value. Raises an error if `name` doesn't
correspond to a defined feature.


**Parameters**

- name (`string`): The name of the feature to query.


**Returns**

- result (`boolean`): `true` if the named feature resolves to `true`, `false` otherwise.


**Security:** None

**Thread Safety:** Unsafe

### TestService:Message

Prints `TestService:` followed by a string to the output in blue text.


Prints `TestService:` followed by `text` to the output in blue text.


**Code Samples:** ["TestService-Message1"]

**Parameters**

- text (`string`): The message to print to the output.


- source (`Instance`): The script instance that sent the message, used for output
attribution. Defaults to `nil`.


- line (`int`): The line number in the source script where the message was sent.
Defaults to `0`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### TestService:Require

Prints whether a condition is true along with a description string.


If `condition` is `true`, prints `Require passed:` followed by
`description` to the output in blue text. Otherwise prints
`Require failed. Test ended:` followed by `description` in red text.


**Code Samples:** ["TestService-Require1"]

**Parameters**

- condition (`boolean`): The boolean expression to evaluate as a required assertion.


- description (`string`): A label that identifies this requirement in the test output.


- source (`Instance`): The script instance that invoked the requirement, used for output
attribution. Defaults to `nil`.


- line (`int`): The line number in the source script where the requirement was called.
Defaults to `0`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### TestService:Run

Runs scripts which are parented to `TestService`.


**Returns**

- result (`()`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** Use `Class.TestService:RunAsync()|RunAsync()` instead.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### TestService:RunAsync

Runs scripts which are parented to `TestService`.


Runs scripts which are parented to `TestService`.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### TestService:ScopeTime

Returns a dictionary of per-scope physics simulation timings for
performance testing.


Returns a dictionary mapping physics simulation scopes to their measured
step times, used for per-scope physics performance testing. Raises an
error if the caller lacks permission.


**Returns**

- result (`Dictionary`): A dictionary mapping physics simulation scopes to their measured step
times.


**Security:** None

**Thread Safety:** Unsafe

### TestService:Warn

Prints if a condition is `true`, otherwise prints a warning.


If `condition` is `true`, prints `Warning passed:` followed by
`description` to the output in blue text. Otherwise prints `Warning:`
followed by `description` to the output in yellow text.


**Code Samples:** ["TestService-Warn1"]

**Parameters**

- condition (`boolean`): The boolean expression to evaluate as the warning assertion.


- description (`string`): A label that identifies this warning check in the test output.


- source (`Instance`): The script instance that invoked the warning, used for output
attribution. Defaults to `nil`.


- line (`int`): The line number in the source script where the warning was called.
Defaults to `0`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

## Events

### TestService.ServerCollectConditionalResult

Fires when the server should collect a conditional test result.


Fires when the server should collect a conditional test result.


**Parameters**

- condition (`boolean`): Whether the conditional test assertion passed or failed.


- text (`string`): The description label associated with the test assertion.


- script (`Instance`): The script instance that produced the result.


- line (`int`): The line number in the script where the assertion was made.


**Security:** None

### TestService.ServerCollectResult

Fires when the server should collect a test result.


Fires when the server should collect a test result.


**Parameters**

- text (`string`): The result message text sent from the client.


- script (`Instance`): The script instance that produced the result.


- line (`int`): The line number in the script where the result was generated.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#testservice) — 11 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
