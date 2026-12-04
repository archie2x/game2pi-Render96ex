# Super Mario 64 (Render96ex)

- [ ] Confirm it starts from Pegasus as game2pi, saves land in ~/.local/share/game2pi/Super Mario 64/sm64ex/,
      and Star twice quits back to Pegasus. Log: ~/.local/state/game2pi/last.log.
- [ ] Decide whether `sm64.us.f3dex2e.before-quit-confirm` (old build kept in
      my install) is still worth keeping; it was not copied here.
- [ ] Rebuild and install (not yet run): `make build stage install`. The
      fork's game2pi branch is upstream `tester` 61480c4 plus our topic branches.
- [ ] SUPER MARIO 64 MULTIPLAYER (the N64 hack, emulated) is a separate title,
      not this one.
- [ ] Replace the texture-precache loading bar (branch `feat/precache-loading-screen`) with the game2pi "2π" progress sweep from the boot splash
      (branding/plymouth-mockup.html, branding/render.html,
      scripts/build-plymouth-theme.py), so loading looks like the rest of game2pi.
- [ ] Try sm64coopdx (coop-deluxe/sm64coopdx) as this title's runner. Render96ex
      is quiet upstream (`tester` last changed 2024-12); sm64coopdx is active
      and has DynOS. Its co-op is online only. Local co-op means running a
      local server and two game windows on two screens, which labwc allows
      and Cage did not. Check: arm64 build, Render96 models and HD textures,
      which of our four fixes it still needs, controls. It would be a new
      wrapper (game2pi-sm64coopdx); this folder would switch runners and keep
      one menu entry.
