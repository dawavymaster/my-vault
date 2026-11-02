---
title: "Startup"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: troubleshooting/startup.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/startup.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/startup.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Startup

Section anchor. ^rst-adf64f570cb0669a

If Blender fails to start, there are a few common causes to check for:

- See if your computer meets the [minimum requirements ](https://www.blender.org/download/requirements/).
- Confirm that your graphics card is supported and that the drivers are up to date (see
[Troubleshooting Graphics Hardware](gpu/index.md)).
- Make sure any antivirus software is not preventing Blender from starting.
- Ensure that you have appropriate user permissions on the computer.

If you cannot find a solution to your problem here, try asking the [community](../getting_started/about/community.md)
for help.

## Common Startup Messages

Section anchor. ^rst-1293913a4f45152c

**Note**
If you launch Blender from an icon within your graphical desktop environment, you may not see the console window.
To ensure you can see any error messages that appear at launch, open a command-line window and navigate to the
location where the Blender executable is, and run blender from that location.

The specifics of this will vary by operating system. See [command line](../advanced/command_line/index.md).

The *Blender Console Window* can display many different types of status and error messages. Some messages simply
inform the user what Blender is doing, but have no real impact on Blender's ability to function. Other messages can
indicate serious errors that will most likely prevent Blender carrying out a particular task and may even make Blender
non-responsive or shut down completely. The *Blender Console Window* messages can also originate internally from
within the Blender code or from external sources such as [Python scripts](../editors/preferences/extensions.md).

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/startup.rst)**
This message indicates that Blender was able to find the [Python](../advanced/scripting/index.md#^rst-bcd1596da9e7cfee) library for the Python
interpreter embedded within Blender. If this folder is missing or unable to be found, it is likely that an error
will occur, and this message will not appear.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/startup.rst)**
The preferences use this path.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/startup.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/troubleshooting/startup.html)
