# game2pi-render96ex

Builds Super Mario 64 for game2pi, a Raspberry Pi 5 (8 GB, Raspberry Pi OS,
arm64, AMD GPU over PCIe, desktop OpenGL) running Pegasus. The game is
Render96ex, a native PC port (sm64ex with DynOS, Render96 models and HD
textures) built from the US ROM. Nothing is emulated.

## State (2026-12-04)

- Installed on the Pi and played (binary from 2026-11-24).
- `source/` is a submodule pointing to archie2x-upstream/Render96ex, branch
  game2pi. It is upstream's `tester` branch (the DynOS release line; `master`
  has no DynOS and split from it in 2020) with these merged:
  - build/luigi-cap-literals: Clang rejects the over-wide literals GCC truncates.
  - fix/sorted-language-files: English is the default language on ext4 too.
  - fix/sincos-float-index-tester: our PR #163 (branch fix/sincos-float-index,
    against `master`), copied onto `tester`.
  - feat/precache-loading-screen: a progress bar while textures load.
  - local/mupen-style-controls: game2pi's controls. Never goes upstream.
- Only #163 is proposed upstream. The fork also has sm64ex/sincos-float-index
  (the same fix for sm64ex).
- `make build/stage/install` have not been run yet. The installed binary may
  predate the latest controls change.

## Build and install

- `make build` cross-builds source/ (must be clean) into source/build/us_pc.
  Needs GAME2PI_TOOLCHAIN in ~/.config/game2pi/local.mk, GNU Make 4
  (`brew install make`) and, once, the US ROM (--rom or SM64_ROM); it is copied
  to source/baserom.us.z64, which git ignores. Never commit anything from the ROM.
- `make stage` adds Render96's model pack and HD texture pack (downloaded to
  build/downloads, checksums pinned; needs `brew install sevenzip`) and writes
  DynOS.config.txt, which turns every model pack on.
- `make install` copies the stage, the launcher (as `Super Mario 64.game`),
  controls.txt and TODO.md to `/srv/GAMES/Super Mario 64.game` on PI_HOST. The
  previous executable is kept as *.previous. original/ and saves are untouched.
- The launcher seeds $SAVES/sm64ex with controls.txt and DynOS.config.txt on
  first launch.
- build/old-gamepi/ has gamepi's earlier build output. Reference only.

## Rules

- No patches. Source changes are commits on a topic branch of the fork, merged
  into game2pi.
- I test a build before fixes for it are pushed.
- No private information in the repo.
- Commit messages: plain English, short, no Co-Authored-By lines.
- History goes in NOTES.md, newest last.
