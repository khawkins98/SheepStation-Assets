# SheepStation Assets

[Contribution guidelines and local Git hooks](CONTRIBUTING.md)

Fifteen applications, two document families and the Sheep Update prototype share graphite outlines and a muted palette. The website mascot inspired the updater’s gold fleece, rose wool, helmet and jet boots. Sage and blue distinguish instrument panels from the warm paper and parcel icons. Large and small sizes are independently drawn. Run `python3 tools/sheet.py /tmp/sheet` to review both grids in color and monochrome on light and dark grounds.

## Optional checkout

Keep only redistributable or owner-controlled content here. The [36 procedural icons](artwork.json) use no third-party inputs. The [illustration and preview manifest](previews/resources.json) records the remaining 16 files separately so icon regeneration preserves their provenance. Run `python3 tools/check.py` after a full LFS pull to check both manifests. Public licensing remains an explicit owner decision.

Use Git LFS with automatic downloads skipped for a new checkout. From this repository, fetch the app you need at the revision pinned by SheepStation-Apps.

```sh
git lfs pull --include='masters/CueSheet/**' --exclude=''
```

[The drawing program](tools/draw.py) uses the Python standard library. Run `python3 tools/draw.py` from this checkout to regenerate **all** 36 PNGs and update the manifest. Each original pixel becomes a 32 by 32 block, giving 1024 and 512 pixel masters without antialiasing. The files are deliberately small for a first selective-fetch trial. Keep full screenshots, binaries, ROMs and guest data elsewhere.

## Discover previews

The 14 LFS files in previews are private runtime resources for SheepPkg. Each is a 360 by 216 big-endian RGB555 bitmap with no header. They show application windows from the extended suite and the second releases of SheepShell, SheepDisk, WaveDeck, SheepCommander, SheepEdit, Scout, SheepArchive, SheepFetch, ScriptDeck, CueSheet, TimeCapsule, PressCheck and PressView plus SheepMonitor 3 on disposable Mac OS 9.2.2 guests with Platinum at 1024 by 768. The first group used an isolated disc with three apps and a Cues folder. The second group used Studio, a disposable workspace with numbered takes, an original sample script and two test folders. SheepDisk shows an actual scan passed from SheepShell. WaveDeck shows a generated signal during playback. The utility previews show a paused process sample, a local package verification from a private Sheep Depot disc and the restored fork sizes of a sample application. CueSheet plays a generated Bell clip. ScriptDeck shows the rehearsal sample and TimeCapsule shows six practice installations after a recovery. PressCheck and PressView show the same 39-entry job after a one-byte resource fork change to Cover. Full guest frames remain outside Git. Review rights before any distribution.

The windows.json values are left, top, width and height in guest pixels. Use the Apps encoder in updates/Previews.swift with the corresponding guest capture, those four integers and the destination file. Review new crops before updating Apps digest pins.

## Illustrated collections

The Discover atlas in masters/discover/collections.png is original AI-generated artwork made with OpenAI image generation for this private prototype. Its five rows depict the space sheep, file search, a programming desk, cassette headphones and a printing press. Keep the master and the packed RGB strip in Git LFS. Public use requires owner review.

Run `sh tools/collections.sh` with ImageMagick 7 to regenerate the 82 by 185 RGB strip from the master. Inspect at native size before changing the digest pinned in Apps updates/illustrations.py. This strip is linked into SheepPkg. The 14 application previews remain separate files on disc.

## Artwork integrity CI

The workflow checks the full checkout on pull requests and pushes to main.
Run `git lfs fsck --pointers HEAD`, `git lfs fsck --objects HEAD`,
`python3 tools/check.py` and `python3 tools/test-hooks.py --lfs` to repeat
it locally. The inventory includes every tracked file in masters and previews
except the two preview metadata files. Each payload needs an LFS entry and
a matching digest. Source and license fields must be populated. This check
cannot establish redistribution rights. The workflow publishes no assets.
