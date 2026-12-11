#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
XKB_BASE="/usr/share/X11/xkb"
TEMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TEMP_DIR"' EXIT

install -D -m 0644 "$ROOT/linux/azerty_hybrid" "$TEMP_DIR/symbols/azerty_hybrid"

cat > "$TEMP_DIR/keymap.xkb" <<'XKB'
xkb_keymap {
    xkb_keycodes { include "evdev+aliases(qwerty)" };
    xkb_types { include "complete" };
    xkb_compatibility { include "complete" };
    xkb_symbols {
        include "pc+us(basic)+level3(ralt_switch)+azerty_hybrid(basic)"
    };
    xkb_geometry { include "pc(pc105)" };
};
XKB

xkbcomp -I"$TEMP_DIR" -I"$XKB_BASE" -w 10 -xkb "$TEMP_DIR/keymap.xkb" "$TEMP_DIR/compiled.xkb"
test -s "$TEMP_DIR/compiled.xkb"

echo "XKB layout compiled successfully."
