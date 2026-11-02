---
title: "Extensions Command Line Arguments"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/command_line/extension_arguments.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L1).

Reference anchor: `command_line-args-extensions`. ^rst-8a4129fc96b3c318

# Extensions Command Line Arguments

Section anchor. ^rst-6ebd7b0799c38584

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L12).

Command for managing Blender extensions.

**options:**
-h, --help            show this help message and exit

subcommands:

**[Package Management](extension_arguments.md#^rst-3f9327014a0b3a19)**
- :list:                List all packages.
- :sync:                Synchronize with remote repositories.
- :update:              Upgrade any outdated packages.
- :install:             Install packages.
- :install-file:        Install package from file.
- :remove:              Remove packages.

**[Repository Management](extension_arguments.md#^rst-0a301f3712d18040)**
- :repo-list:           List repositories.
- :repo-info:           Show repository information.
- :repo-add:            Add repository.
- :repo-remove:         Remove repository.

**[Extension Creation](extension_arguments.md#^rst-06e39ba9882a88e4)**
- :build:               Build a package.
- :validate:            Validate a package.
- :server-generate:     Create a listing from all packages.

## Package Management

Section anchor. ^rst-3f9327014a0b3a19

Reference anchor: `command-line-args-extension-list`. ^rst-d464c4c53b186688

### Subcommand: `list`

Section anchor. ^rst-0e95236692e775a2

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L53).

List packages from all enabled repositories.

**options:**
-h, --help  show this help message and exit
-s, --sync  Sync the remote directory before performing the action.

Reference anchor: `command-line-args-extension-sync`. ^rst-1bc7c71c09a26318

### Subcommand: `sync`

Section anchor. ^rst-eba0c6296afaaec6

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L68).

Download package information for remote repositories.

**options:**
-h, --help  show this help message and exit

Reference anchor: `command-line-args-extension-update`. ^rst-60cab8efdd11fb80

### Subcommand: `update`

Section anchor. ^rst-1232575677791f9d

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L82).

Download and update any outdated packages.

**options:**
-h, --help  show this help message and exit
-s, --sync  Sync the remote directory before performing the action.

Reference anchor: `command-line-args-extension-install`. ^rst-8c6aa98016247ec1

### Subcommand: `install`

Section anchor. ^rst-5adb86af9e683c14

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L97).

**positional arguments:**
- :PACKAGES:      The packages to operate on (separated by `,` without spaces).

**options:**
-h, --help    show this help message and exit
-s, --sync    Sync the remote directory before performing the action.
-e, --enable  Enable the extension after installation.
--no-prefs    Treat the user-preferences as read-only,
preventing updates for operations that would otherwise modify them.
This means removing extensions or repositories for example, won't update the user-preferences.

Reference anchor: `command-line-args-extension-install-file`. ^rst-3fcaa6ed8ac2fffb

### Subcommand: `install-file`

Section anchor. ^rst-fd32f4f5c7f3196c

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L118).

Install a package file into a user repository.

**positional arguments:**
- :FILE:             The packages file.

**options:**
-h, --help       show this help message and exit
-r, --repo REPO  The repository identifier.
-e, --enable     Enable the extension after installation.
--no-prefs       Treat the user-preferences as read-only,
preventing updates for operations that would otherwise modify them.
This means removing extensions or repositories for example, won't update the user-preferences.

Reference anchor: `command-line-args-extension-remove`. ^rst-ad103b1a66fb8784

### Subcommand: `remove`

Section anchor. ^rst-de0762dbc78e2986

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L141).

Disable & remove package(s).

**positional arguments:**
- :PACKAGES:    The packages to operate on (separated by `,` without spaces).

**options:**
-h, --help  show this help message and exit
--no-prefs  Treat the user-preferences as read-only,
preventing updates for operations that would otherwise modify them.
This means removing extensions or repositories for example, won't update the user-preferences.

## Repository Management

Section anchor. ^rst-0a301f3712d18040

Reference anchor: `command-line-args-extension-repo-list`. ^rst-334320effd40cce0

### Subcommand: `repo-list`

Section anchor. ^rst-fb5ea970a9626892

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L165).

List all repositories stored in Blender's preferences.

**options:**
-h, --help  show this help message and exit

Reference anchor: `command-line-args-extension-repo-info`. ^rst-7150e19b129cd500

### Subcommand: `repo-info`

Section anchor. ^rst-667b68ad75a50f7c

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L179).

Show high level information about a repository,
using the listing downloaded by the last "sync".

**positional arguments:**
- :ID:          The repository identifier.

**options:**
-h, --help  show this help message and exit
-s, --sync  Sync the remote directory before performing the action.

Reference anchor: `command-line-args-extension-repo-add`. ^rst-356f8ef49c44dab3

### Subcommand: `repo-add`

Section anchor. ^rst-ff6d353f038b9f29

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L198).

Add a new local or remote repository.

**positional arguments:**
- :ID:                    The repository identifier.

**options:**
-h, --help            show this help message and exit
--name NAME           The name to display in the interface (optional).
--directory DIRECTORY
The directory where the repository stores local files (optional).
When omitted a directory in the user's directory is automatically selected.
--url URL             The URL, for remote repositories (optional).
When omitted the repository is considered "local"
as it is not connected to an external repository,
where packages may be installed by file or managed manually.
--access-token ACCESS_TOKEN
The access token to use for remote repositories which require a token.
--source SOURCE       The type of source in ('USER', 'SYSTEM').
System repositories are managed outside of Blender and are considered read-only.
--cache BOOLEAN       Use package cache (default=1).
--clear-all           Clear all repositories before adding, simplifies test setup.
--no-prefs            Treat the user-preferences as read-only,
preventing updates for operations that would otherwise modify them.
This means removing extensions or repositories for example, won't update the user-preferences.

Reference anchor: `command-line-args-extension-repo-remove`. ^rst-0bf1e2ebb4f43b5d

### Subcommand: `repo-remove`

Section anchor. ^rst-25ea25f925473bd0

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L239).

Remove a repository.

**positional arguments:**
- :ID:          The repository identifier.

**options:**
-h, --help  show this help message and exit
--no-prefs  Treat the user-preferences as read-only,
preventing updates for operations that would otherwise modify them.
This means removing extensions or repositories for example, won't update the user-preferences.

## Extension Creation

Section anchor. ^rst-06e39ba9882a88e4

Reference anchor: `command-line-args-extension-build`. ^rst-26cf1f6384d4f36c

### Subcommand: `build`

Section anchor. ^rst-b7053e0e91714e57

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L263).

Build a package in the current directory.

**options:**
-h, --help            show this help message and exit
--source-dir SOURCE_DIR
The package source directory containing a `blender_manifest.toml` manifest.

Defaults to the current directory.
--output-dir OUTPUT_DIR
The package output directory.

Defaults to the current directory.
--output-filepath OUTPUT_FILEPATH
The package output filepath (should include a `.zip` extension).

Defaults to [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst) using values from the manifest.
--valid-tags VALID_TAGS_JSON
Reference a file path containing valid tags lists.

If you wish to reference custom tags a `.json` file can be used.
The contents must be a dictionary of lists where the `key` matches the extension type.

**For example:**
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst)

To disable validating tags, pass in an empty path [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst).
--split-platforms     Build a separate package for each platform.
Adding the platform as a file name suffix (before the extension).

This can be useful to reduce the upload size of packages that bundle large
platform-specific modules (`*.whl` files).
--verbose             Include verbose output.

Reference anchor: `command-line-args-extension-validate`. ^rst-716f1f96b8834e73

### Subcommand: `validate`

Section anchor. ^rst-4e27e7b4300d4e67

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L309).

Validate the package meta-data in the current directory.

**positional arguments:**
- :SOURCE_PATH:           The package source path (either directory containing package files or the package archive).
This path must containing a `blender_manifest.toml` manifest.

Defaults to the current directory.

**options:**
-h, --help            show this help message and exit
--valid-tags VALID_TAGS_JSON
Reference a file path containing valid tags lists.

If you wish to reference custom tags a `.json` file can be used.
The contents must be a dictionary of lists where the `key` matches the extension type.

**For example:**
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst)

To disable validating tags, pass in an empty path [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst).

Reference anchor: `command-line-args-extension-server-generate`. ^rst-26822ded5299f81a

### Subcommand: `server-generate`

Section anchor. ^rst-ad1c8a7c36eb7d4d

usage:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L341).

Generate a listing of all packages stored in a directory.
This can be used to host packages which only requires static-file hosting.

**options:**
-h, --help            show this help message and exit
--repo-dir REPO_DIR   The remote repository directory.
--repo-config REPO_CONFIG
An optional server configuration to include information which can't be detected.
Defaults to `blender_repo.toml` (in the repository directory).

                        This can be used to defined blocked extensions, for example :
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst#L359).

--assetlib-auth-method <PER_LIBRARY,FROM_REPOSITORY>
How asset libraries provided by this repository's extensions authenticate:

      - PER_LIBRARY: Each asset library uses its own access token (default).
      - FROM_REPOSITORY: Asset libraries use the access token of this repository.
--html                Create a HTML file (`index.html`) as well as the repository JSON
to support browsing extensions online with static-hosting.
--html-template HTML_TEMPLATE_FILE
An optional HTML file path to override the default HTML template with your own.

The following keys will be replaced with generated contents:

      - [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst) is replaced the extensions contents.
      - [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst) is replaced the creation date.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/command_line/extension_arguments.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/command_line/extension_arguments.html)
