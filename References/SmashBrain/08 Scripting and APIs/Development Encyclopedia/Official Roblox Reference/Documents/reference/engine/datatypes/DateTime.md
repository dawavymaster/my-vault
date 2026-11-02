---
title: DateTime — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/DateTime.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DateTime

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A data type that represents a moment in time.


The **DateTime** data type represents a moment in time using a Unix timestamp.
It can be used to easily format dates and times in specific locales. When
converted to a string, a string conversion of the stored timestamp integer is
returned. They don't store timezone values. Instead, timezones are considered
when constructing and using **DateTime** objects.

**DateTime** objects are equal if and only if their
[UnixTimestampMillis](DateTime.md) properties are
equal.

#### Time Value Table

The [ToUniversalTime()](DateTime.md) and
[ToLocalTime()](DateTime.md) methods return a table of
time-related values, such as `Year`, `Month`, and `Day`. The format of the
table returned by these functions is described below, with each integer
element in descending size order.

<table>
<thead>
  <tr>
    <td>Name</td>
    <td>Range</td>
    <td>Notes</td>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>Year</code></td><td>1400&ndash;9999</td><td>&mdash;</td>
</tr>
<tr>
  <td><code>Month</code></td><td>1&ndash;12</td><td >&mdash;</td>
</tr>
<tr>
  <td><code>Day</code></td><td>1&ndash;31</td><td >&mdash;</td>
</tr>
<tr>
  <td><code>Hour</code></td><td>0&ndash;23</td><td >&mdash;</td>
</tr>
<tr>
  <td><code>Minute</code></td><td>0&ndash;59</td><td >&mdash;</td>
</tr>
<tr>
  <td><code>Second</code></td><td>0&ndash;59</td><td >&mdash;</td>
</tr> <tr>
  <td><code>Millisecond</code></td><td>0&ndash;999</td><td >&mdash;</td>
</tr>
</tbody>
</table>

#### String Format

The [DateTime](DateTime.md) object supports date/time conversion into a string
through the [FormatUniversalTime()](DateTime.md)
and [FormatLocalTime()](DateTime.md) methods. They both
work the same except for which timezone the [DateTime](DateTime.md) should be
interpreted in.

The first argument passed to these methods must be a string representing one
of the tokens shown below. The tokens are then replaced with a specific value
depending on the provided locale.

```lua
local dt = DateTime.now()

-- The "dddd" token is replaced with the full day of the week
print("Today is " .. dt:FormatLocalTime("dddd", "en-us"))

-- For the "en-us" locale, the "LL" token equals "MMMM D, YYYY"
print("The date is " .. dt:FormatLocalTime("LL", "en-us"))
```

##### Composite Tokens

Depending on locale, these tokens replace to **specific combinations** of the
**elemental tokens** described in the next section. This produces a correct
date/time string depending on the locale. For example, in English, the date
has the "[month]&nbsp;[day]" as in "June&nbsp;11". In French, the date is in a
"[day]&nbsp;[month]" format as in "11&nbsp;juin". These special rules are
handled for you automatically through the following composite tokens, so use
these if you're displaying simple time and/or date information.

<table>
  <thead>
    <tr>
      <th>Token(s)</th>
      <th>Locale Examples (Format)</th>
    </tr>
  </thead>
    <thead>
    <tr>
      <th colspan=2>Time</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>LT</code></td>
      <td>
        <div><code>en-us</code> : <code>8:30 PM</code> (<code>h:mm A</code>)</div>
        <div><code>zh-cn</code> : <code>20:30</code> (<code>HH:mm</code>)</div>
      </td>
    </tr>
  </tbody>
    <thead>
    <tr>
      <th colspan=2>Time with Seconds</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>LTS</code></td>
      <td>
        <div><code>en-us</code> : <code>8:30:25 PM</code> (<code>h:mm:ss A</code>)</div>
        <div><code>zh-cn</code> : <code>20:30:25</code> (<code>HH:mm:ss</code>)</div>
      </td>
    </tr>
  </tbody>
    <thead>
    <tr>
      <th colspan=2>Month (Number), Day, Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>L</code></td>
      <td>
        <div><code>en-us</code> : <code>09/04/1986</code> (<code>MM/DD/YYYY</code>)</div>
        <div><code>zh-cn</code> : <code>1986/09/04</code> (<code>YYYY/MM/DD</code>)</div>
      </td>
    </tr>
    <tr>
      <td><code>l</code></td>
      <td>
        <div><code>en-us</code> : <code>9/4/1986</code> (<code>M/D/YYYY</code>)</div>
        <div><code>zh-cn</code> : <code>1986/9/4</code> (<code>YYYY/M/D</code>)</div>
      </td>
    </tr>
  </tbody>
    <thead>
    <tr>
      <th colspan=2>Month (Name), Day, Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>LL</code></td>
      <td>
        <div><code>en-us</code> : <code>September 4, 1986</code> (<code>MMMM D, YYYY</code>)</div>
        <div><code>zh-cn</code> : <code>1986年9月4日</code> (<code>YYYY年M月D日</code>)</div>
      </td>
    </tr>
    <tr>
      <td><code>ll</code></td>
      <td>
        <div><code>en-us</code> : <code>Sep 4, 1986</code> (<code>MMM D, YYYY</code>)</div>
        <div><code>zh-cn</code> : <code>1986年9月4日</code> (<code>YYYY年M月D日</code>)</div>
      </td>
    </tr>
  </tbody>
    <thead>
    <tr>
      <th colspan=2>Month (Name), Day, Year, Time</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>LLL</code></td>
      <td>
        <div><code>en-us</code> : <code>September 4, 1986 8:30 PM</code> (<code>MMMM D, YYYY h:mm A</code>)</div>
        <div><code>zh-cn</code> : <code>1986年9月4日晚上8点30分</code> (<code>YYYY年M月D日Ah点mm分</code>)</div>
      </td>
    </tr>
    <tr>
      <td><code>lll</code></td>
      <td>
        <div><code>en-us</code> : <code>Sep 4, 1986 8:30 PM</code> (<code>MMM D, YYYY h:mm A</code>)</div>
        <div><code>zh-cn</code> : <code>1986年9月4日 20:30</code> (<code>YYYY年M月D日 HH:mm</code>)</div>
      </td>
    </tr>
  </tbody>
    <thead>
    <tr>
      <th colspan=2>Day of Week, Month (Name), Day, Year, Time</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>LLLL</code></td>
      <td>
        <div><code>en-us</code> : <code>Thursday, September 4, 1986 8:30 PM</code> (<code>dddd, MMMM D, YYYY h:mm A</code>)</div>
        <div><code>zh-cn</code> : <code>1986年9月4日星期四晚上8点30分</code> (<code>YYYY年M月D日ddddAh点mm分</code>)</div>
      </td>
    </tr>
    <tr>
      <td><code>llll</code></td>
      <td>
        <div><code>en-us</code> : <code>Thu, Sep 4, 1986 8:30 PM</code> (<code>ddd, MMM D, YYYY h:mm A</code>)</div>
        <div><code>zh-cn</code> : <code>1986年9月4日星期四 20:30</code> (<code>YYYY年M月D日dddd HH:mm</code>)</div>
      </td>
    </tr>
  </tbody>
</table>

##### Elemental Tokens

Each of these tokens replace to a **single value** and can be used as elements
of a larger time string. Avoid using these if you only need simple date and
time information, as the **composite tokens** are more appropriate for those
purposes.

<table>
<thead>
  <tr>
    <th>Token(s)</th>
    <th>Examples</th>
  </tr>
</thead>
  <thead>
  <tr>
    <th colspan=2>Year</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>YY</code></td>
  <td><code>70</code>, <code>71</code>, &hellip;, <code>29</code>, <code>30</code></td>
</tr>
<tr>
  <td><code>YYYY</code></td>
  <td><code>1970</code>, <code>1971</code>, &hellip;, <code>2029</code>, <code>2030</code></td>
</tr>
</tbody>
  <thead>
  <tr>
    <th colspan=2>Month</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>M</code></td>
  <td><code>1</code>, <code>2</code>, &hellip;, <code>11</code>, <code>12</code></td>
</tr>
<tr>
  <td><code>MM</code></td>
  <td><code>01</code>, <code>02</code>, &hellip;, <code>11</code>, <code>12</code></td>
</tr>
<tr>
  <td><code>MMM</code></td>
  <td><code>Jan</code>, <code>Feb</code>, &hellip;, <code>Nov</code>, <code>Dec</code></td>
</tr>
<tr>
  <td><code>MMMM</code></td>
  <td><code>January</code>, <code>February</code>, &hellip;, <code>November</code>, <code>December</code></td>
</tr>
</tbody>
  <thead>
  <tr>
    <th colspan=2>Day of Month</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>D</code></td>
  <td><code>1</code>, <code>2</code>, &hellip;, <code>30</code>, <code>31</code></td>
</tr>
<tr>
  <td><code>DD</code></td>
  <td><code>01</code>, <code>02</code>, &hellip;, <code>30</code>, <code>31</code></td>
</tr>
</tbody>
  <thead>
  <tr>
    <th colspan=2>Day of Year</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>DDD</code></td>
  <td><code>1</code>, <code>2</code>, &hellip;, <code>364</code>, <code>365</code></td>
</tr>
<tr>
  <td><code>DDDD</code></td>
  <td><code>001</code>, <code>002</code>, &hellip;, <code>364</code>, <code>365</code></td>
</tr>
</tbody>
  <thead>
  <tr>
    <th colspan=2>Day of Week</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>d</code></td>
  <td><code>0</code>, <code>1</code>, &hellip;, <code>5</code>, <code>6</code></td>
</tr>
<tr>
  <td><code>dd</code></td>
  <td><code>Su</code>, <code>Mo</code>, &hellip;, <code>Fr</code>, <code>Sa</code></td>
</tr>
<tr>
  <td><code>ddd</code></td>
  <td><code>Sun</code>, <code>Mon</code>, &hellip;, <code>Fri</code>, <code>Sat</code></td>
</tr>
<tr>
  <td><code>dddd</code></td>
  <td><code>Sunday</code>, <code>Monday</code>, &hellip;, <code>Friday</code>, <code>Saturday</code></td>
</tr>
</tbody>
  <thead>
  <tr>
    <th colspan=2>Hour</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>H</code></td>
  <td><code>0</code>, <code>1</code>, &hellip;, <code>22</code>, <code>23</code></td>
</tr>
<tr>
  <td><code>HH</code></td>
  <td><code>00</code>, <code>01</code>, &hellip;, <code>22</code>, <code>23</code></td>
</tr>
<tr>
  <td><code>h</code></td>
  <td><code>1</code>, <code>2</code>, &hellip;, <code>11</code>, <code>12</code></td>
</tr>
<tr>
  <td><code>hh</code></td>
  <td><code>01</code>, <code>02</code>, &hellip;, <code>11</code>, <code>12</code></td>
</tr>
</tbody>
  <thead>
  <tr>
    <th colspan=2>Minute</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>m</code></td>
  <td><code>0</code>, <code>1</code>, &hellip;, <code>58</code>, <code>59</code></td>
</tr>
<tr>
  <td><code>mm</code></td>
  <td><code>00</code>, <code>01</code>, &hellip;, <code>58</code>, <code>59</code></td>
</tr>
</tbody>
  <thead>
  <tr>
    <th colspan=2>Second</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>s</code></td>
  <td><code>0</code>, <code>1</code>, &hellip;, <code>58</code>, <code>59</code></td>
</tr>
<tr>
  <td><code>ss</code></td>
  <td><code>00</code>, <code>01</code>, &hellip;, <code>58</code>, <code>59</code></td>
</tr>
</tbody>
  <thead>
  <tr>
    <th colspan=2>Fractional Second</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>S</code></td>
  <td><code>0</code>, <code>1</code>, &hellip;, <code>8</code>, <code>9</code></td>
</tr>
<tr>
  <td><code>SS</code></td>
  <td><code>00</code>, <code>01</code>, &hellip;, <code>98</code>, <code>99</code></td>
</tr>
<tr>
  <td><code>SSS</code></td>
  <td><code>000</code>, <code>001</code>, &hellip;, <code>998</code>, <code>999</code></td>
</tr>
</tbody>
  <thead>
  <tr>
    <th colspan=2>AM/PM</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>A</code></td>
  <td><div><code>en-us</code> : <code>AM</code>, <code>PM</code></div>
        <div><code>zh-cn</code> : <code>凌晨|早上|上午|中午|下午|晚上</code></div></td>
</tr>
<tr>
  <td><code>a</code></td>
  <td><div><code>en-us</code> : <code>am</code>, <code>pm</code></div>
        <div><code>zh-cn</code> : <code>凌晨|早上|上午|中午|下午|晚上</code></div></td>
</tr>
</tbody>
</table>


## Constructors

### DateTime.now

Returns a [DateTime](DateTime.md) representing the current moment in time.


Returns a new [DateTime](DateTime.md) representing the current moment in time,
using the device's local clock. Most operating systems automatically sync
their local time against online time servers, so this should be within a
few hundred milliseconds. However, users can easily disable sync behavior
and set the system time to anything they want; for synchronized time
between client and server, use [Workspace:GetServerTimeNow()](../classes/Workspace.md)
instead.

When you need to precisely measure the time elapsed between two points in
time, like when testing performance, use [os.clock()](../libraries/os.md) instead.


### DateTime.fromUnixTimestamp

Returns a [DateTime](DateTime.md) representing the given Unix timestamp.


Returns a new [DateTime](DateTime.md) object from the given Unix timestamp, or
the number of **seconds** since January 1st, 1970 at 00:00 (UTC).

This function only has granularity to 1 second. To represent sub-second
timestamps, use [DateTime.fromUnixTimestampMillis()](DateTime.md) instead.


**Parameters**

- unixTimestamp (`number`): The number of seconds since January 1st, 1970 at 00:00 UTC (the Unix
epoch). Must be between -17,987,443,200 and 253,402,300,799
(approximately years 1400 to 9999).


### DateTime.fromUnixTimestampMillis

Returns a [DateTime](DateTime.md) representing the given Unix timestamp in
milliseconds.


Returns a new [DateTime](DateTime.md) object from the given Unix timestamp, or
the number of **milliseconds** since January 1st, 1970 at 00:00 (UTC).


**Parameters**

- unixTimestampMillis (`number`): The number of milliseconds since January 1st, 1970 at 00:00 UTC (the
Unix epoch). Must be between -17,987,443,200,000 and
253,402,300,799,999 (approximately years 1400 to 9999).


### DateTime.fromUniversalTime

Returns a new [DateTime](DateTime.md) using the given units from a UTC time.


Returns a new [DateTime](DateTime.md) using the given units from a UTC time.
The values accepted are similar to those found in the time value table
returned by [ToUniversalTime()](DateTime.md).

- Date units (year, month, day) that produce an invalid date will raise an
  error. For example, January 32nd or February 29th on a non-leap year.
- Time units (hour, minute, second, millisecond) that are outside their
  normal range are valid. For example, 90 minutes will cause the hour to
  roll over by 1; -10 seconds will cause the minute value to roll back
  by 1.
- Non-integer values are rounded down. For example, providing 2.5 hours
  will be equivalent to providing 2 hours, not 2 hours 30 minutes.
- Omitted values are assumed to be their lowest value in their normal
  range, except for year which defaults to 1970.


**Parameters**

- year (`number`): The year value, between 1400 and 9999.


- month (`number`): The month value, between 1 and 12.


- day (`number`): The day of the month, between 1 and 31.


- hour (`number`): The hour value, between 0 and 23.


- minute (`number`): The minute value, between 0 and 59.


- second (`number`): The second value, between 0 and 60.


- millisecond (`number`): The millisecond value, between 0 and 999.


### DateTime.fromLocalTime

Returns a new [DateTime](DateTime.md) using the given units from a local time.


Returns a new [DateTime](DateTime.md) using the given units from a local time.
The values accepted are similar to those found in the time value table
returned by [ToLocalTime()](DateTime.md).

- Date units (year, month, day) that produce an invalid date will raise an
  error. For example, January 32nd or February 29th on a non-leap year.
- Time units (hour, minute, second, millisecond) that are outside their
  normal range are valid. For example, 90 minutes will cause the hour to
  roll over by 1; -10 seconds will cause the minute value to roll back
  by 1.
- Non-integer values are rounded down. For example, providing 2.5 hours
  will be equivalent to providing 2 hours, not 2 hours 30 minutes.
- Omitted values are assumed to be their lowest value in their normal
  range, except for year which defaults to 1970.


**Parameters**

- year (`number`): The year value, between 1400 and 9999.


- month (`number`): The month value, between 1 and 12.


- day (`number`): The day of the month, between 1 and 31.


- hour (`number`): The hour value, between 0 and 23.


- minute (`number`): The minute value, between 0 and 59.


- second (`number`): The second value, between 0 and 60.


- millisecond (`number`): The millisecond value, between 0 and 999.


### DateTime.fromIsoDate

Returns a [DateTime](DateTime.md) from an ISO 8601 date-time string (in UTC).


Returns a [DateTime](DateTime.md) from an ISO 8601 date-time string in UTC
time, such as those returned by
[ToIsoDate()](DateTime.md). If the string parsing fails,
the function returns `nil`.

An example ISO 8601 date-time string would be `2020-01-02T10:30:45Z`,
which represents January 2nd 2020 at 10:30 AM, 45 seconds.


**Parameters**

- isoDate (`string`): An ISO 8601 date-time string in UTC, such as `"2020-01-02T10:30:45Z"`.


## Properties

### DateTime.UnixTimestamp

The number of **seconds** between January 1st, 1970 at 00:00 UTC (the Unix
epoch).


The number of **seconds** since January 1st, 1970 at 00:00 UTC (the Unix
epoch). Range is -17,987,443,200 to 253,402,300,799, approximately years
1400&ndash;9999.


**Type:** number

### DateTime.UnixTimestampMillis

The number of **milliseconds** between January 1st, 1970 at 00:00 UTC (the
Unix epoch).


The number of **milliseconds** since January 1st, 1970 at 00:00 UTC (the
Unix epoch). Range is -17,987,443,200,000 to 253,402,300,799,999,
approximately years 1400&ndash;9999.


**Type:** number

## Methods

### DateTime:ToUniversalTime

Returns the components of the [DateTime](DateTime.md) in UTC.


Converts the value of this [DateTime](DateTime.md) object to Universal
Coordinated Time (UTC). The returned table contains the following keys:
`Year`, `Month`, `Day`, `Hour`, `Minute`, `Second`, `Millisecond`. For
more details, see the time value table in this data type's description.
The values within this table could be passed to
[fromUniversalTime()](DateTime.md) to produce the
original [DateTime](DateTime.md) object.


**Returns**

- result (`Dictionary`): 

### DateTime:ToLocalTime

Returns the components of the [DateTime](DateTime.md) in local time.


Converts the value of this [DateTime](DateTime.md) object to local time. The
returned table contains the following keys: `Year`, `Month`, `Day`,
`Hour`, `Minute`, `Second`, `Millisecond`. For more details, see the time
value table in this data type's description. The values within this table
could be passed to [fromLocalTime()](DateTime.md) to
produce the original [DateTime](DateTime.md) object.


**Returns**

- result (`Dictionary`): 

### DateTime:ToIsoDate

Returns the [DateTime](DateTime.md) as an ISO 8601 date-time string.


Formats a date as a ISO 8601 date-time string. The value returned by this
function could be passed to
[fromIsoDate()](DateTime.md) to produce the original
[DateTime](DateTime.md) object.

An example ISO 8601 date-time string would be `2020-01-02T10:30:45Z`,
which represents January 2nd 2020 at 10:30 AM, 45 seconds.


**Returns**

- result (`string`): 

### DateTime:FormatUniversalTime

Returns the DateTime's value in UTC formatted into a string.


Generates a string from the [DateTime](DateTime.md) value interpreted as
Universal Coordinated Time (UTC) and a format string. The format string
should contain tokens, which will replace to certain date/time values
described by the [DateTime](DateTime.md) object. For more details, see the
**String Format** section in this data type's description.

```lua
local dt = DateTime.now()
-- For en-us, the "LL" token equals "MMM D, YYYY", which gives "June 11, 2020"
print("The date is " .. dt:FormatUniversalTime("LL", "en-us"))
--> "The date is June 11, 2020"
```


**Parameters**

- format (`string`): A format string containing tokens that are replaced with date and time
values, such as `"LL"` or `"YYYY-MM-DD"`.


- locale (`string`): A BCP 47 locale identifier (such as `"en-us"`) that determines
language and formatting conventions.


**Returns**

- result (`string`): 

### DateTime:FormatLocalTime

Returns the [DateTime](DateTime.md) object's value in local time formatted
into a string.


Generates a string from the [DateTime](DateTime.md) value interpreted as
**local time** and a format string. The format string should contain
tokens, which will replace to certain date/time values described by the
[DateTime](DateTime.md) object. For more details, see the **String Format**
section in this data type's description.

```lua
local dt = DateTime.now()
-- For en-us, the "LL" token equals "MMM D, YYYY", which gives "June 11, 2020"
print("The date is " .. dt:FormatLocalTime("LL", "en-us"))
--> "The date is June 11, 2020"
```


**Parameters**

- format (`string`): A format string containing tokens that are replaced with date and time
values, such as `"LL"` or `"YYYY-MM-DD"`.


- locale (`string`): A BCP 47 locale identifier (such as `"en-us"`) that determines
language and formatting conventions.


**Returns**

- result (`string`):

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#datetime) — 13 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
