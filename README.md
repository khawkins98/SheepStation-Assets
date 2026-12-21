# SheepStation Assets

[Contribution guidelines and local Git hooks](CONTRIBUTING.md)

Fifteen applications, two document families and the Sheep Update prototype share graphite outlines and a muted palette. The website mascot inspired the updater’s gold fleece, rose wool, helmet and jet boots. Sage and blue distinguish instrument panels from the warm paper and parcel icons. Large and small sizes are independently drawn. Run `python3 tools/sheet.py /tmp/sheet` to review both grids in color and monochrome on light and dark grounds.

## Optional checkout

The [36 procedural icons](artwork.json) use project-authored pixel designs. The
[preview and illustration manifest](previews/resources.json) covers the other
16 catalog files. The [screenshots gallery](screenshots/README.md) shows the
apps running in Mac OS 9.2.2. Run `python3 tools/check.py` after a full LFS pull
to verify all three manifests and every file digest.

Use Git LFS with automatic downloads skipped for a new checkout. From this repository, fetch the app you need at the revision pinned by SheepStation-Apps.

```sh
git lfs pull --include='masters/CueSheet/**' --exclude=''
```

[The drawing program](tools/draw.py) uses the Python standard library. Run `python3 tools/draw.py` from this checkout to regenerate **all** 36 PNGs and update the manifest. Each original pixel becomes a 32 by 32 block, giving 1024 and 512 pixel masters without antialiasing. The files are deliberately small for a first selective-fetch trial. Keep full screenshots, binaries, ROMs and guest data elsewhere.

## Discover previews

SheepPkg uses 14 original app illustrations. Each pairs the app's Finder icon
with a pixel-art depiction of a task, such as a cue, a folder comparison, or a
waveform. The renderer uses the procedural icons and drawings in this
repository. It needs Python 3 and uses no guest captures or system artwork.

Run `python3 tools/previews.py` to regenerate the illustrations and their
manifest entries. Each preview is a 360 by 216 big-endian RGB555 bitmap
without a header. Review the rendered files before updating the matching
digest pins in SheepStation-Apps.

## Illustrated collections

The Discover atlas in `masters/discover/collections.png` was generated with
OpenAI image generation for SheepStation. Its five rows depict the space
sheep, file search, a programming desk, cassette headphones and a printing
press. The master and packed RGB strip are stored in Git LFS.

Run `sh tools/collections.sh` with ImageMagick 7 to regenerate the 82 by 185
RGB strip from the master. Inspect at native size before changing the digest
pinned in Apps `updates/illustrations.py`. This strip is linked into SheepPkg.
The 14 app illustrations remain separate files on disc.

## Application screenshots

The [gallery](screenshots/README.md) preserves the 14 original window crops
as PNGs for viewing. These screenshots sit outside the artwork license below.
They are separate from the artwork shipped on the managed disc.

## Artwork license and marks

Ken Hawkins and the SheepStation contributors license the project-owned
artwork identified in [artwork.json](artwork.json) and
[previews/resources.json](previews/resources.json) under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/),
to the extent of the rights they hold. Credit “SheepStation project,” link to
the license and indicate modifications. The SheepStation name and logo are
trademarks of Ken Hawkins. The artwork license grants no trademark rights.
