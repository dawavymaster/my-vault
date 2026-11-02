---
title: "Reporting a Bug"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: troubleshooting/report_bug.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/report_bug.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/report_bug.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Reporting a Bug

Section anchor. ^rst-11d05d79eb879cd7

The best way to help the Blender team to fix a bug is to report the bug using the proper process.

## Before Reporting

Section anchor. ^rst-9616dc09107a6d59

Before reporting a bug, some basic steps should be taken to ensure that you are reporting a real issue.

- Ensure you have installed Blender according to the guidance in this manual under
[Installing Blender](../getting_started/installing/index.md).
- Follow the steps in this Troubleshooting section first, starting with loading factory settings. Many crashes and
errors may be caused by bad settings or add-ons that have not been updated to work with the newest release of
Blender.

**Registration Required**
If this is your first time using one of the Blender Projects sites, you will be required to register a new Blender
ID before you can file a bug report. The screen will guide you through the process.

## Report from within Blender

Section anchor. ^rst-77b3b5504677ea28

It is recommended to initiate your bug report from within Blender. Doing so allows Blender to automatically populate
a number of fields in the bug report template including your computer configuration, operating system, and specific
Blender build.

To initiate a bug report:

- Select **Topbar → Help → Report a Bug** from the menu.  This will open your default web browser to
the bug reporting page on blender.org with some of your information prepopulated.
- Give the bug a clear, easy-to-understand title - try to avoid long run-on sentences.
- Enter details about the steps to reproduce the bug. Bugs that are not consistently reproducible may be more
difficult to track down, so provide any additional information that you can.  Make sure to fill in the **Short
description of error** and the **Exact steps for others to reproduce the error** sections.
- Attach any pictures if you feel they will help the developers understand the issue more clearly. Videos can also be
attached, but please only do so if it is absolutely required to show the issue.
- If a crash occurs, attach a crash log as discussed below: [Attaching a Crash Log](report_bug.md#^rst-9de24c5b1366c87e).

**Note**
If Blender crashes before fully starting, this process will not work for you. In that case, you will need to
manually [Report on the Web](report_bug.md#^rst-ea0faaaf01d23aa4).

## Report on the Web

Section anchor. ^rst-ea0faaaf01d23aa4

The process here is similar to reporting from within Blender, with the added step of specifying details about your
computer.

To initiate a bug report:

- Open the bug reporting template on [projects.blender.org ](https://projects.blender.org/blender/blender/issues/new?template=.gitea/issue_template/bug.yaml).
- Give the bug a clear, easy-to-understand title - try to avoid long run-on sentences.
- Specify details about your computer and operating system in the **System Information** and **Blender Version**
sections.
- Enter details about the steps to reproduce the bug. Bugs that are not consistently reproducible may be more
difficult to track down, so provide any additional information that you can.  Make sure to fill in the **Short
description of error** and the **Exact steps for others to reproduce the error** sections.
- Attach any pictures if you feel they will help the developers understand the issue more clearly. Videos can also be
attached, but please only do so if it is absolutely required to show the issue.
- If a crash occurs, attach a crash log as discussed below: [Attaching a Crash Log](report_bug.md#^rst-9de24c5b1366c87e).

## Attaching a Crash Log

Section anchor. ^rst-9de24c5b1366c87e

Attaching a crash log to your bug report (in the case of a hard crash) may help the development team to identify the
problem more easily. Follow the directions in [Crashes](crash.md) to locate the text file and upload it to the bug
report.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/report_bug.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/troubleshooting/report_bug.html)
