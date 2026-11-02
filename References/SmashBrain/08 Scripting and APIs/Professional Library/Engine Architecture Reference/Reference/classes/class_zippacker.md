---
title: "Godot 4.7 - ZIPPacker"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_zippacker.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_zippacker.rst) · [Unmodified local source](../../Source%20Files/classes/class_zippacker.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ZIPPacker


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Allows the creation of ZIP files.



## Description


This class implements a writer that allows storing the multiple blobs in a ZIP archive. See also [ZIPReader](class_zipreader.md) and [PCKPacker](class_pckpacker.md).


```text
# Create a ZIP archive with a single file at its root.
func write_zip_file():
    var writer = ZIPPacker.new()
    var err = writer.open("user://archive.zip")
    if err != OK:
        return err
    writer.start_file("hello.txt")
    writer.write_file("Hello World".to_utf8_buffer())
    writer.close_file()

    writer.close()
    return OK
```



## Properties




```text
+-----------------------+----------------------------------------------------------------------+--------+
| :ref:`int<class_int>` | :ref:`compression_level<class_ZIPPacker_property_compression_level>` | ``-1`` |
+-----------------------+----------------------------------------------------------------------+--------+
```




## Methods




```text
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`add_directory<class_ZIPPacker_method_add_directory>`\ (\ path\: :ref:`String<class_String>`, permissions\: |bitfield|\[:ref:`UnixPermissionFlags<enum_FileAccess_UnixPermissionFlags>`\] = 493, modified_time\: :ref:`int<class_int>` = 0\ ) |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`close<class_ZIPPacker_method_close>`\ (\ )                                                                                                                                                                                                   |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`close_file<class_ZIPPacker_method_close_file>`\ (\ )                                                                                                                                                                                         |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`open<class_ZIPPacker_method_open>`\ (\ path\: :ref:`String<class_String>`, append\: :ref:`ZipAppend<enum_ZIPPacker_ZipAppend>` = 0\ )                                                                                                        |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`start_file<class_ZIPPacker_method_start_file>`\ (\ path\: :ref:`String<class_String>`, permissions\: |bitfield|\[:ref:`UnixPermissionFlags<enum_FileAccess_UnixPermissionFlags>`\] = 420, modified_time\: :ref:`int<class_int>` = 0\ )       |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`write_file<class_ZIPPacker_method_write_file>`\ (\ data\: :ref:`PackedByteArray<class_PackedByteArray>`\ )                                                                                                                                   |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ZipAppend**: `🔗`




Create a new zip archive at the given path.




Append a new zip archive to the end of the already existing file at the given path.




Add new files to the existing zip archive at the given path.


----



enum **CompressionLevel**: `🔗`




Start a file with the default Deflate compression level (`6`). This is a good compromise between speed and file size.




Start a file with no compression. This is also known as the "Store" compression mode and is the fastest method of packing files inside a ZIP archive. Consider using this mode for files that are already compressed (such as JPEG, PNG, MP3, or Ogg Vorbis files).




Start a file with the fastest Deflate compression level (`1`). This is fast to compress, but results in larger file sizes than `COMPRESSION_DEFAULT`. Decompression speed is generally unaffected by the chosen compression level.




Start a file with the best Deflate compression level (`9`). This is slow to compress, but results in smaller file sizes than `COMPRESSION_DEFAULT`. Decompression speed is generally unaffected by the chosen compression level.


----



## Property Descriptions






- |void| **set_compression_level**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_compression_level**\ (\ )

The compression level used when `start_file()` is called. Use `CompressionLevel` as a reference.


----



## Method Descriptions





Adds directory to the archive. If `modified_time` is set to `0`, current system time is used.

**Note:** Directories are automatically created when `start_file()` is called, use this function before adding files to create directories with custom permissions and modification time.


----




Closes the underlying resources used by this instance.


----




Stops writing to a file within the archive.

It will fail if there is no open file.


----




Opens a zip file for writing at the given path using the specified write mode.

This must be called before everything else.


----




Starts writing to a file within the archive. Only one file can be written at the same time. If `modified_time` is set to `0`, current system time is used.

Must be called after `open()`.


----




Write the given `data` to the file.

Needs to be called after `start_file()`.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ZIPReader](class_zipreader.md) · [PCKPacker](class_pckpacker.md) · [int](class_int.md) · [@GlobalScope](class_@globalscope.md) · [String](class_string.md) · [FileAccess](class_fileaccess.md) · [PackedByteArray](class_packedbytearray.md)
