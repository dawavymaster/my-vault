---
title: 'MDN — Square tilemaps implementation: Static maps'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Games/Techniques/Tilemaps/Square_tilemaps_implementation:_Static_maps
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0bd1981cefc14f0ad197f34718f3a8f1fb6ff4ef5becc411d252e8ead7b919e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 601
---

# MDN — Square tilemaps implementation: Static maps

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Tiles and tilemaps overview](Games-Techniques-Tilemaps--a1c072becf.md) · [CanvasRenderingContext2D: drawImage() method](../web-api/Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md) · [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md) · [Canvas tutorial](../web-api/Web-API-Canvas_API-Tutorial--f44d1b2d4a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Games/Techniques/Tilemaps/Square_tilemaps_implementation:_Static_maps) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/techniques/tilemaps/square_tilemaps_implementation_colon__static_maps/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/techniques/tilemaps/square_tilemaps_implementation_colon__static_maps/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

This article covers how to implement static square tilemaps using the [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md).

> [!NOTE]
> When writing this article, we assumed previous reader knowledge of canvas basics such as how to get a 2D canvas context, load images, etc., which is all explained in the [Canvas API tutorial](../web-api/Web-API-Canvas_API-Tutorial--f44d1b2d4a.md), as well as the basic information included in our [Tilemaps](Games-Techniques-Tilemaps--a1c072becf.md) introduction article.

## The tile atlas

A tilemap might use one or several atlases — or spritesheets — that contain all of the tile images. This is the atlas we will be using as an example, which features five different tiles:

[Source image: Tiles packaged in an atlas](https://developer.mozilla.org/en-US/docs/Games/Techniques/Tilemaps/Square_tilemaps_implementation:_Static_maps/tiles.png)

To draw a tile from the atlas into the canvas we make use of the [drawImage()](../web-api/Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md) method in a canvas 2D context. We need to supply the atlas image, the coordinates and dimensions of the tile inside the atlas, and the target coordinates and size (a different tile size in here would scale the tile.)

So, for instance, to draw the tree tile, which is the third in the atlas, at the screen coordinates `(128, 320)`, we would call `drawImage()` with these values:

```js
context.drawImage(atlasImage, 192, 0, 64, 64, 128, 320, 64, 64);
```

In order to support atlases with multiple rows and columns, you would need to know how many rows and columns there are to be able to compute the source `x` and `y`.

## The tilemap data structure

To store that map data, we can use a plain object or a custom class. For the sake of simplicity, in the example code a plain object has been used. It contains the basic map properties:

- `cols`: The width of the map, in columns.
- `rows`: The height of the map, in rows.
- `tsize`: The tile size, in pixels.
- `tiles`: A 1-dimensional array containing the visual grid.
- `getTile()`: A helper method that gets the tile index in a certain position.

`tiles` contains the actual visual map data. We are representing the tiles with indices, assigned to the tiles dependent on their position in the atlas (e.g., `0` for the left-most tile.) However, we must account for **empty tiles**, since they are crucial for implementing layers — empty tiles are usually assigned a negative index value, `0`, or a null value. In these examples, empty tiles will be represented by index `0`, so we will shift the indices of the atlases by one (and thus the first tile of the atlas will be assigned index `1`, the second index `2`, etc.)

The `getTile()` helper method returns the tile contained at the specified column and row. If `tiles` were a 2D matrix, then the returned value would just be `tiles[column][row]`. However, it's usually more common to represent the grid with a 1-dimensional array. In this case, we need to map the column and row to an array index:

```js
const index = row * map.cols + column;
```

Wrapping up, an example of a tilemap object could look like the following. This features an 8 x 8 map with tiles 64 x 64 pixels in size:

```js
const map = {
  cols: 8,
  rows: 8,
  tsize: 64,
  tiles: [
    1, 3, 3, 3, 1, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1,
    1, 1, 2, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1,
  ],
  getTile(col, row) {
    return this.tiles[row * map.cols + col];
  },
};
```

## Rendering the map

We can render the map by iterating over its columns and rows. This snippet assumes the following definitions:

- `context`: A 2D canvas context.
- `tileAtlas`: An image object containing the tile atlas.
- `map`: The tilemap object discussed above.

```js
for (let c = 0; c < map.cols; c++) {
  for (let r = 0; r < map.rows; r++) {
    const tile = map.getTile(c, r);
    if (tile !== 0) {
      // 0 => empty tile
      context.drawImage(
        tileAtlas, // image
        (tile - 1) * map.tsize, // source x
        0, // source y
        map.tsize, // source width
        map.tsize, // source height
        c * map.tsize, // target x
        r * map.tsize, // target y
        map.tsize, // target width
        map.tsize, // target height
      );
    }
  }
}
```

## Demo

Our static tilemap implementation demo pulls the above code together to show what an implementation of this map looks like. You can see a [live demo](https://mozdevs.github.io/gamedev-js-tiles/square/no-scroll.html) and grab the [full source code](https://github.com/mozdevs/gamedev-js-tiles).

[[Source image: Aerial view of a field with trees, grass, and ground made from repeated sections of the tilemap.](https://developer.mozilla.org/en-US/docs/Games/Techniques/Tilemaps/Square_tilemaps_implementation:_Static_maps/no-scroll.png)](https://mozdevs.github.io/gamedev-js-tiles/square/no-scroll.html)
