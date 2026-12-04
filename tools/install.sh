#!/bin/sh
# install.sh: copy build/stage and the title files into the title folder on the
# Pi. original/ (the ROM) and the saves are not touched. The previous
# executable is kept as sm64.us.f3dex2e.previous.
# Settings from ~/.config/game2pi/local.mk (or $GAME2PI_CONFIG): PI_HOST.
set -eu
cd "$(dirname "$0")/.."
cfg=${GAME2PI_CONFIG:-$HOME/.config/game2pi/local.mk}
[ -f "$cfg" ] && . "$cfg"
host=${PI_HOST:-game2pi}
dest="/srv/GAMES/Super Mario 64.game"
title=titles/super-mario-64
[ -f build/stage/sm64.us.f3dex2e ] || { echo "install.sh: nothing staged; run make build stage" >&2; exit 1; }
if ssh "$host" pgrep -x sm64.us.f3dex2e >/dev/null; then
    echo "install.sh: the game is running on $host; quit it first" >&2; exit 1
fi
ssh "$host" "cd '$dest' && cp -p sm64.us.f3dex2e sm64.us.f3dex2e.previous"
# -s keeps the spaces in the remote path. res/ and dynos/ are complete in the
# stage, so --delete only drops files the new build no longer has.
rsync -s -rlt --delete --chmod=Dg+s,ug+rwx,o+rx,Fug+rw,o+r build/stage/res build/stage/dynos "$host:$dest/"
rsync -s -lt --chmod=ug+rwx,o+rx build/stage/sm64.us.f3dex2e "$host:$dest/"
rsync -s -lt --chmod=ug+rw,o+r build/stage/DynOS.config.txt build/stage/SOURCE.txt \
    "$title/TODO.md" "$title/controls.txt" "$host:$dest/"
rsync -s -lt --chmod=ug+rw,o+r "$title/launch.sh" "$host:$dest/Super Mario 64.game"
ssh "$host" "cd '$dest' && sha256sum sm64.us.f3dex2e | cut -c1-8 && tail -1 SOURCE.txt"
