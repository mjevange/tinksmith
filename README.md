<p align="center"><img src="docs/banner.svg" alt="TinkSmith" width="100%"></p>

# TinkSmith

**Edit your RetroTINK's profiles and remote buttons straight from its SD card.** A guided
wizard sets up your card for your console and TV, loads ready-made favourite looks onto the
remote, builds fresh cards from a blank SD, and updates firmware. No serial cable, Wi-Fi bridge
or extra hardware.

Made for the **RetroTINK 6X CE**, which has no serial-over-USB, so tools that talk to a live
scaler can't reach it; it handles the **RetroTINK-4K Pro and 4K CE** too. (A tinsmith shapes and
mends tin; TinkSmith shapes and mends your Tink's SD card.)

## Quick start

Power off the RetroTINK, put its SD card in your computer, and run (nothing is installed):

```bash
curl -fsSL https://mjevange.github.io/tinksmith/run.sh | bash
```

<p align="center"><img src="docs/screenshot.svg" alt="The TinkSmith wizard in a terminal" width="720"></p>

Or install a `tinksmith` command (in `~/.local/bin`; run the same line again to update):

```bash
curl -fsSL https://mjevange.github.io/tinksmith/install.sh | bash
```

Prefer to read before you run? `curl -fsSL https://mjevange.github.io/tinksmith/run.sh -o run.sh
&& less run.sh && bash run.sh`.

## What it does

- **Finds your card**, even unmounted, and backs it up before changing anything.
- **Learns your setup**: your RetroTINK, each console *and how it's connected* (an SNES can be
  composite, S-Video, RGB SCART or RGB over HD-15), and what your TV accepts. It reads most of
  this from the card and asks you to confirm.
- **Loads a profile pack** onto your remote: tuned CRT looks, fitted to your setup, each as a
  4:3 fill with its 16:9 stretch on the next button.
- **Fixes profiles that don't fit your setup**: community packs made for other inputs or 4K
  output, BFI blocked by the wrong sync mode, missing files.
- **Helps you find your favourite look** with side-by-side rounds on spare buttons, and
  fine-tunes the fill so the picture fills the screen without spilling over
  ([docs/DIAL-IN.md](docs/DIAL-IN.md)).
- **Builds a fresh card** from a blank SD: formats it, lays down RetroTINK's stock image with
  the newest firmware, and loads a pack ([docs/FIRMWARE.md](docs/FIRMWARE.md)).
- **Updates firmware** from RetroTINK's own releases (SHA-256 checked), with plain-words steps
  for installing it.

## Profile packs

A pack is a recipe, not a bundle of files: it takes stock profiles that ship on every
RetroTINK card, fits them to *your* setup (input, output, and a crop for your console so
games fill the screen top to bottom) and puts them on buttons, each 4:3 fill with its 16:9
stretch version right after it.

| Pack | What you get |
|---|---|
| **Matty Pack** (`matty`, recommended) | Our tested and workshopped setup: the looks we liked best after seven rounds of side-by-side comparisons. Kuro Houou's Sony KV-FV310 (consumer Trinitron) and JVC TM-H150CG (pro monitor), with a touch more colour, bright HDR and Gen sync. Tuned on an SNES (RGB over HD-15) and an LG OLED. |
| **Pro Monitors** (`pro-monitors`) | The sharp studio look: Kuro Houou's Sony PVM 20L5 and JVC TM-H1950CG, as their author tuned them. |
| **Living-Room TVs** (`living-room`) | The softer consumer-TV look: Kuro Houou's Toshiba AF44 and JVC D-Series D200. |
| **RetroTINK Classics** (`retrotink-classics`) | RetroTINK's own 6X CE looks: Classic PVM and Classic Consumer (6X CE cards only). |
| **Taster: try them all** (`taster`) | A dozen-or-so different looks, one per button, all 4:3 fill: flip through to find what you like, then load that pack. |

Packs work on the 6X CE and the RetroTINK-4K Pro and CE: every profile they use ships on that
model's stock card (checked against RetroTINK's images), and the list only offers packs your
model has.

```sh
tinksmith pack --list
tinksmith pack CARD matty               # fill, stretch, fill, stretch on 1-4, plus power-on
tinksmith pack CARD matty --no-stretch  # just the two fills on 1-2
tinksmith pack CARD taster              # twelve looks on 1-12
```

## Compatibility and status

| | |
|---|---|
| RetroTINK 6X CE | Tested on real hardware: every feature above |
| RetroTINK-4K Pro / CE | Supported; follows a settings map measured on a 4K Pro, not yet tested by us |
| Your computer | Linux (tested); macOS should work, not yet tested; needs `git` and Python 3.10+ |
| Shells | bash, zsh, fish |

Version 0.3. Keep backups (TinkSmith makes them for you, too). What's been verified on which
model is listed in [docs/FORMAT.md](docs/FORMAT.md); new to profiles? Start with
[docs/CONCEPTS.md](docs/CONCEPTS.md).

## Command line

Everything the wizard does is also a command, for scripting or if you prefer typing.
`CARD` is where your card is mounted, e.g. `/media/you/SDCARD` or `E:\`.

<details>
<summary><b>All commands</b></summary>

#### Install with pip instead

```sh
git clone https://github.com/mjevange/tinksmith.git
cd tinksmith
pip install .          # or: pipx install .   (or run without installing: PYTHONPATH=src python3 -m tinksmith)
```

#### Typical session

Take the SD card out of the RetroTINK (power it off first) and mount it on your computer.
`CARD` below is the card's mount point, e.g. `/media/you/SDCARD` or `E:\`.

```sh
tinksmith backup CARD                      # copy the whole card to ~/tinksmith-backups/
tinksmith verify CARD                      # every profile's checksum
tinksmith buttons CARD                     # what buttons 1-12 and power-on load
```

#### Describe your setup

```sh
tinksmith setup CARD --detect          # what the card says: Tink model, firmware, the input
                                       # and output your own saved profiles use
tinksmith setup CARD --detect --save   # keep it (tinksmith.json on the card)
tinksmith setup CARD --source "SNES=HD15/RGBS" --output 1080p120 --hdr on   # adjust
```

Then:

```sh
tinksmith check CARD                   # profiles on buttons that won't work with your setup
tinksmith check CARD --all             # every profile on the card
tinksmith retarget CARD "CARD/profile/Some Pack" --out-dir "CARD/profile/Mine"
```

`retarget` sets input, output and HDR to your setup (and swaps Triple Buffer sync for Frame)
and leaves the look and fit alone.

#### Look at a profile

```sh
tinksmith show "CARD/profile/My Folder/My Profile.rt6"
tinksmith show "CARD/profile/My Folder/My Profile.rt6" --search hdmi
tinksmith settings --search hdr            # find setting keys and allowed values
```

Settings kept per input mode (crop, scaling, ADC) are shown for each mode the profile stores,
e.g. `CP 240p` for a console on the HD-15 input.

#### Change settings

```sh
# write a new profile next to the original
tinksmith set "CARD/profile/A.rt6" hdmi-output.hdr=off -o "CARD/profile/A no HDR.rt6"

# or change it in place (a backup copy is made first)
tinksmith set "CARD/profile/A.rt6" hdmi-output.deep-color=on color-correction-setup.saturation=0.75 --in-place
```

List values are matched case-insensitively, and a unique prefix is enough (`hdr=hdr10`).
Numbers are clamped to the setting's range.

#### Copy your tweaks to other profiles

Made one profile just right? Copy chosen settings to others:

```sh
tinksmith copy-settings "CARD/profile/Mine/Good.rt6" CARD/profile/Trial/*.rt6 --group fit
tinksmith copy-settings "CARD/profile/Mine/Good.rt6" CARD/profile/Trial/*.rt6 \
  -k hdmi-output.hdr,color-correction-setup.saturation
tinksmith groups                     # fit, look, colour, bfi, sync, sampling, source, display
```

Targets are edited in place after a backup, or written to `--out-dir` instead.

#### Comparison rounds

```sh
tinksmith variants "CARD/profile/Mine/Fav.rt6" processing-effects-setup.mask.strength=-6,0,6 \
  --card CARD --buttons 7-9
```

One profile per value, each with a single change, mapped to buttons 7–9. Flip between them at
the TV and keep the winner. See [docs/DIAL-IN.md](docs/DIAL-IN.md).

Handy extra settings: `bfi=On` switches black frame insertion the right way for your model, and
`mask-file="RGB Masks/Slot Mask Medium RGB.bmp"` picks the mask image.

#### Compare two profiles

```sh
tinksmith diff A.rt6 B.rt6
```

Lists every mapped setting that differs, then the byte ranges the map doesn't cover (bytes that
change on every save are hidden; `--raw` shows them). That's how you find unknown settings; see
[docs/MAPPING-METHOD.md](docs/MAPPING-METHOD.md).

#### Firmware and fresh cards

```sh
tinksmith firmware CARD                 # what firmware the card has
tinksmith firmware CARD --latest        # add RetroTINK's newest release (SHA-256 checked)
tinksmith init /media/you/BLANK --carry-from CARD   # fresh card: stock image + firmware + your profiles
```

#### Remote buttons

```sh
tinksmith buttons CARD                                   # list
tinksmith buttons CARD set 3 "My Folder/My Profile.rt6"  # path relative to profile/, or a full path
tinksmith buttons CARD set power-on "My Folder/My Profile.rt6"
tinksmith buttons CARD clear 3
```

Then put the card back in the RetroTINK and press the button to try it.

</details>

## Safety

- Nothing is written unless you pass `-o`, `--out-dir` or `--in-place` (and `setup` only writes
  `tinksmith.json`).
- In-place edits and button changes copy the original to `~/tinksmith-backups/` first. Skip
  that with `--no-backup`.
- Files are written through a temporary file and renamed into place, after re-checking the CRC.
- Only the bytes of the settings you change, plus the CRC, are modified. Everything else in the
  file is kept byte for byte.
- Eject or unmount the card properly before removing it.

## How it works

A profile is a 128-byte header and a settings body; the header stores a CRC-16/XMODEM of the
body. Button assignments live in `profile/prof.map`. Details, and what's been verified on which
model, are in [docs/FORMAT.md](docs/FORMAT.md).

## Credits

TinkSmith stands on other people's work:

- **[Cruller](https://github.com/margaale/Cruller)** by margaale (GPL-3.0). The settings map
  (`src/tinksmith/data/rt4k_settings.json`, vendored unmodified) and the decoding rules in
  `settings_map.py` (a Python port of Cruller's profile editor) come from it. Almost all of the
  per-setting knowledge here is theirs.
- **[RetroTINK Profiler / retro-bridge](https://github.com/SolidPIPe/retro-bridge)** by PIPe,
  the source of the input-mode names, and the note that the 6X CE has no serial-over-USB.
- **[rt4k-profile](https://github.com/boatmeme/rt4k-profile)** by boatmeme, an earlier
  TypeScript library for `.rt4` files.
- **[retrotink-profiles](https://github.com/Reefact/retrotink-profiles)** by Reefact, a .NET
  library with a format write-up.
- **RetroTINK** for the hardware, and the profile authors whose packs ship on the SD card
  (Wobbling Pixels, FirebrandX, Kuro Houou and others).

TinkSmith's own additions are the `prof.map` button-map format, the 6X CE checks and
differences (BFI byte, mask file field), the setup/check/retarget model, and the one-change
test-save method.

## Licence

GPL-3.0-or-later, see [LICENSE](LICENSE). It is GPL because it includes and ports GPL-3.0 code
and data from Cruller.

Not affiliated with RetroTINK LLC.
