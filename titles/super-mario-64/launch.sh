# Super Mario 64: Render96ex, a native ARM64 PC port (not emulated).
# Run by game2pi-launcher from inside this folder.
#
#   sm64.us.f3dex2e   the game, built by game2pi-render96ex (make build) from
#                     the US ROM; original/ keeps a copy (only needed to rebuild)
#   res/              assets extracted from the ROM, plus Render96 HD textures
#   dynos/            Render96 model packs (Mario, Luigi, Wario) and audio
#
# Saves, settings and the DynOS pack choice all go under $XDG_DATA_HOME/sm64ex,
# so with XDG_DATA_HOME=$SAVES they land in ~/.local/share/game2pi/Super Mario 64/sm64ex/.
# Star pressed twice quits; that is built in (branch local/mupen-style-controls).
# First launch: game2pi's controls (controls.txt) and every model pack turned on.
export XDG_DATA_HOME="$SAVES"
mkdir -p "$SAVES/sm64ex"
[ -f "$SAVES/sm64ex/sm64config.txt" ] || cp controls.txt "$SAVES/sm64ex/sm64config.txt"
[ -f "$SAVES/sm64ex/DynOS.1.1.alpha.config.txt" ] ||
    cp DynOS.config.txt "$SAVES/sm64ex/DynOS.1.1.alpha.config.txt"
exec ./sm64.us.f3dex2e --fullscreen
