#!/usr/bin/env bash
# One-time setup in the Chromebox's Linux terminal: the GriffTunes WiiM helper (see wiim_helper.py for what it does).
# It starts by itself whenever Linux starts, and restarts itself if it ever stops. After the Chromebox restarts,
# tap the "GriffTunes Helper" icon once: that starts Linux, and Linux starts the helper.
#
# Install or update:  curl -fsSL https://jgriffin187.github.io/grifftunes/helper/setup.sh | bash
# Check:              systemctl --user status grifftunes-helper
# Uninstall:          systemctl --user disable --now grifftunes-helper
#                     rm -r ~/.local/share/grifftunes-helper ~/.config/systemd/user/grifftunes-helper.service ~/.local/share/applications/grifftunes-helper.desktop
set -euo pipefail
FROM="${GT_FROM:-https://jgriffin187.github.io/grifftunes}"
DIR="$HOME/.local/share/grifftunes-helper"
UNITS="$HOME/.config/systemd/user"
APPS="$HOME/.local/share/applications"

if ! command -v python3 >/dev/null; then
  echo "Installing Python…"; sudo apt-get update -qq </dev/null; sudo apt-get install -y -qq python3 </dev/null
fi
mkdir -p "$DIR" "$UNITS" "$APPS"
curl -fsSL "$FROM/helper/wiim_helper.py" -o "$DIR/new.py"
python3 -c 'import ast,sys; ast.parse(open(sys.argv[1], encoding="utf-8").read())' "$DIR/new.py"
mv "$DIR/new.py" "$DIR/wiim_helper.py"
curl -fsSL "$FROM/icon-192.png" -o "$DIR/icon.png"

cat > "$UNITS/grifftunes-helper.service" <<UNIT
[Unit]
Description=GriffTunes WiiM helper
StartLimitIntervalSec=0

[Service]
ExecStart=/usr/bin/env python3 "$DIR/wiim_helper.py"
Restart=always
RestartSec=3

[Install]
WantedBy=default.target
UNIT

cat > "$DIR/start.sh" <<'START'
#!/usr/bin/env bash
systemctl --user start grifftunes-helper
sleep 1
if systemctl --user is-active --quiet grifftunes-helper; then
  echo; echo "  The GriffTunes helper is running. This window closes by itself."; sleep 4
else
  echo; echo "  The GriffTunes helper didn't start:"; systemctl --user status grifftunes-helper --no-pager; read -r -p "  Press Enter to close. "
fi
START
chmod +x "$DIR/start.sh"

cat > "$APPS/grifftunes-helper.desktop" <<APP
[Desktop Entry]
Type=Application
Name=GriffTunes Helper
Comment=Starts the helper GriffTunes uses to reach the WiiM
Exec=$DIR/start.sh
Icon=$DIR/icon.png
Terminal=true
Categories=AudioVideo;
APP

systemctl --user daemon-reload
systemctl --user enable --quiet grifftunes-helper
systemctl --user restart grifftunes-helper
sleep 2
if systemctl --user is-active --quiet grifftunes-helper; then
  echo
  echo "Done. The GriffTunes helper is running."
  echo "Now, in GriffTunes: Settings → Connections → turn on 'Use the helper on this Chromebox'."
else
  echo "The helper didn't start. Send Claude a photo of this:"
  systemctl --user status grifftunes-helper --no-pager || true
  exit 1
fi
