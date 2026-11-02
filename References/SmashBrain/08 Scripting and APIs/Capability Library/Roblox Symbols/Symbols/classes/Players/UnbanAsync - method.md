---
title: Players:UnbanAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Players/methods/Players:UnbanAsync
owner: Players
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Players.yaml
source_sha256: c7a3719b9687885cd322b592f941378d666b7dac7e6ffa475567b60820526362
member_sha256: e11c2094a3f731745d1b681fbb8a7fb045bc97250db5a61467ada57b48bb09ac
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Players:UnbanAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Players.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#players) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Players:UnbanAsync(config: Dictionary) -> ()
```

Unbans players banned from [Players:BanAsync()](BanAsync%20-%20method.md) or the User
Restrictions Open Cloud API. This method is enabled and disabled by the
[Players.BanningEnabled](BanningEnabled%20-%20property.md) property, which you can toggle in Studio.

Unbans players banned from [Players:BanAsync()](BanAsync%20-%20method.md) or the
[User Restrictions Open Cloud API](https://create.roblox.com/docs/cloud/reference/UserRestriction). This
method is enabled and disabled by the [Players.BanningEnabled](BanningEnabled%20-%20property.md)
property, which you can toggle in Studio.

Like [Players:BanAsync()](BanAsync%20-%20method.md), this method takes in a `config`
dictionary that will let you bulk unban users. This configures the users
that are unbanned and the scope from which they are unbanned from.

Unbans will only take effect on bans with the same `ApplyToUniverse`
scope. For example, an unban with `ApplyToUniverse` set to `true` will not
invalidate a previous ban with `ApplyToUniverse` set to `false`. In other
words, a universe level unban will not invalidate a place level ban. The
opposite also holds true.

For the case where a user's device may be blocked by a ban where
`ApplyDeviceBlock` was set to `true`, an unban applied by this method will
override the device block for the unbanned player. Please note that
unbanning a user through any other method, such as the Open Cloud API or
the Creator Hub, will not lift the device block.

This method invokes a HTTP call to backend services, which are throttled
and may fail. If you are calling this API with multiple UserIds, this
method will attempt to make this HTTP call for each UserId. It will then
aggregate any error messages and join them as a comma separated list. For
example, if this method is invoked for five `UserIds`: `{1, 2, 3, 4, 5}`
and requests for users 2 and 4 fail then the following error message
appears:
`HTTP failure for UserId 2: Timedout, HTTP 504 (Service unavailable) failure for UserId 4: Service exception.`
The message will always include `failure for UserId {}` if it is an HTTP
error. It is undefined behavior if you pass in both valid and invalid
UserIds, i.e. a `UserId` that is not a positive number, as some network
requests may succeed before all input is validated.

Because of the risks associated with banning users, this method may only
be called on the backend server. Client side calls will result in an
error. You may test this API in Studio, Team Create, and Team Test, but
the bans will not apply to production. This function call will only
attempt ban requests on production servers and not in Studio testing.
However, all input validation steps will still work in Studio.

This API uses the
[User Restrictions Open Cloud API](https://create.roblox.com/docs/cloud/reference/UserRestriction). You
will be able to utilize these APIs to manage your bans in third party
applications.

### Parameters

**config** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

<table><thead>
<tr>
  <th>Name</th>
  <th>Type</th>
  <th>Description</th>
</tr></thead>
<tbody>
  <tr>
    <td><code>UserIds</code></td>
    <td>array</td>
    <td>UserIDs to be force allowed into the experience(s). 
 
Max size is <code>50</code>.</td>
  </tr>
  <tr>
    <td><code>ApplyToUniverse</code></td>
    <td>boolean</td>
    <td>Propagates the unban to all places within this universe.
</td>
  </tr>
</tbody>
</table>

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Players",
    "Consequences"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Players-Unban"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Players#UnbanAsync) · [Exact member record](../../../Records/Members/5fdcd52cee281124bd25.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
