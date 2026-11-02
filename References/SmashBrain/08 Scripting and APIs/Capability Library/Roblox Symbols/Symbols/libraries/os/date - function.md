---
title: os.date — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/os/functions/os.date
owner: os
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/os.yaml
source_sha256: ed15598cc243ca0c179b2ef0371b944b2f02c8dfd144785488f63734c499664b
member_sha256: 6370c3cc1f3e1d4e4d0f7436579fb0c8aa75533be8e8be239095cdce2fecfac1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/os.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# os.date — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/os.md) · [Owner symbol route](../../../Routes/Libraries.md#os) · [Symbol home](../../../INDEX.md)

### Declaration

```text
os.date(formatString: string, time: int) -> Dictionary
```

Formats the given string with date/time information based on the given
time.

Formats the given `formatString` with date/time information based on the
given time, or if not provided, the value returned by [os.time()](time%20-%20function.md).

This function should be avoided in new work. Instead, use the
[DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) API, which supports localized formatting.

The following specifiers (based on the C function strftime) are supported:

<table>
  <thead>
    <tr>
      <th>Specifier</th>
      <th>Meaning</th>
      <th>Example<sup>&dagger;</sup></th>
     </tr>
  </thead>
<tbody>
<tr>
  <td><code>%a</code></td>
  <td>Abbreviated weekday name *</td>
  <td>Mon</td>
</tr>
<tr>
  <td><code>%A</code></td>
  <td>Full weekday name *</td>
  <td>Monday</td>
</tr>
<tr>
  <td><code>%b</code></td>
  <td>Abbreviated month name *</td>
  <td>Feb</td>
</tr>
<tr>
  <td><code>%B</code></td>
  <td>Full month name *</td>
  <td>February</td>
</tr>
<tr>
  <td><code>%c</code></td>
  <td>Date and time *</td>
  <td>Mon Feb 12 14:14:35 2024</td>
</tr>
<tr>
  <td><code>%d</code></td>
  <td>Day of the month</td>
  <td>12</td>
</tr>
<tr>
  <td><code>%H</code></td>
  <td>Hour, using 24-hour clock</td>
  <td>14</td>
</tr>
<tr>
  <td><code>%I</code></td>
  <td>Hour, using 12-hour clock</td>
  <td>02</td>
</tr>
<tr>
  <td><code>%j</code></td>
  <td>Day of year</td>
  <td>043</td>
</tr>
<tr>
  <td><code>%m</code></td>
  <td>Month</td>
  <td>02</td>
</tr>
<tr>
  <td><code>%M</code></td>
  <td>Minute</td>
  <td>14</td>
</tr>
<tr>
  <td><code>%p</code></td>
  <td>Either "AM" or "PM"</td>
  <td>PM</td>
</tr>
<tr>
  <td><code>%S</code></td>
  <td>Second</td>
  <td>35</td>
</tr>
<tr>
  <td><code>%U</code></td>
  <td>Week number (first Sunday as the first day of week one)</td>
  <td>06</td>
</tr>
<tr>
  <td><code>%w</code></td>
  <td>Weekday</td>
  <td>1</td>
</tr>
<tr>
  <td><code>%W</code></td>
  <td>Week number (first Monday as the first day of week one)</td>
  <td>07</td>
</tr>
<tr>
  <td><code>%x</code></td>
  <td>Date *</td>
  <td>02/12/24</td>
</tr>
<tr>
  <td><code>%X</code></td>
  <td>Time *</td>
  <td>14:14:35</td>
</tr>
<tr>
  <td><code>%y</code></td>
  <td>Two-digit year</td>
  <td>24</td>
</tr>
<tr>
  <td><code>%Y</code></td>
  <td>Full year</td>
  <td>2024</td>
</tr>
<tr>
  <td><code>%z</code></td>
  <td>ISO 8601 offset from UTC in timezone (1 minute = 1, 1 hour = 100)</td>
  <td>-0800</td>
</tr>
<tr>
  <td><code>%Z</code></td>
  <td>Timezone name or abbreviation *</td>
  <td>PST</td>
</tr>
<tr>
  <td><code>%%</code></td>
  <td>The % character</td>
  <td>%</td>
</tr>
</tbody>
</table>

\* This value can vary depending on the current locale.

&dagger; The example provided is for February 12th, 2024 (Monday) at
2:14:35 PM (14:14:35), run using locale "en-us" in Pacific Standard Time
(PST).

If the provided `formatString` is exactly `"*t"` (local time) or `"!*t"`
(UTC time), this function instead returns a dictionary containing the
following components, which are normally available in the specifiers
above.

<table>
  <thead>
    <tr>
      <th>Field</th>
      <th>Type</th>
      <th>Description</th>
    </tr>
  </thead>
<tbody>
  <tr>
    <td>year</td>
    <td>int</td>
    <td>An integer that describes the current year of the Current Era (ex. 2017)</td>
  </tr>
  <tr>
    <td>month</td>
    <td>int</td>
    <td>An integer between 1 and 12 (starting from January) that describes the current month.</td>
  </tr>
  <tr>
    <td>wday</td>
    <td>int</td>
    <td>An integer between 1 and 7 (starting from Sunday) that describes the current week day.</td>
  </tr>
  <tr>
    <td>yday</td>
    <td>int</td>
    <td>An integer between 1 and 366 describing how many days we are into the year.
There can be 366 days if it is a leap year.</td>
  </tr>
  <tr>
    <td>day</td>
    <td>int</td>
    <td>An integer between 1 and 31 describing the current day of the month.</td>
  </tr>
  <tr>
    <td>hour</td>
    <td>int</td>
    <td>An integer between 1 and 24 describing the current hour of the day.</td>
  </tr>
  <tr>
    <td>min</td>
    <td>int</td>
    <td>An integer between 0 and 59 describing the current minute of the hour.</td>
  </tr>
  <tr>
    <td>sec</td>
    <td>int</td>
    <td>An integer between 0 and 60 describing the current second of the hour.
(60 because the function is described to indicate leap seconds, but in practice it probably doesn't).</td>
  </tr>
  <tr>
    <td>isdst</td>
    <td>bool</td>
    <td>A boolean describing if daylight savings time is currently active.</td>
  </tr>
</tbody>
</table>

### Parameters

**formatString** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Must be either `"*t"` or `"!*t"`.

**time** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The time value to format.

### Returns

**Result 1** — `Dictionary`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/os.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/os#date) · [Exact member record](../../../Records/Members/4d344444a41c6a412132.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
