#!/bin/sh
# Start an isolated VS Code with a debug port.  Usage: launch.sh <profile> [folder]
# Install the extension first:  code --extensions-dir "$ROOT/ext" --install-extension frigga.code0
ROOT="${ROOT:-$PWD/.sandbox}"
P="$ROOT/p/$1"
if [ ! -d "$P" ]; then
  mkdir -p "$P/ud/User" "$P/home/Library"
  ln -s "$HOME/Library/Keychains" "$P/home/Library/Keychains"
  printf '{ "window.dialogStyle": "custom", "chat.disableAIFeatures": true }\n' > "$P/ud/User/settings.json"
fi
HOME="$P/home" exec "/Applications/Visual Studio Code.app/Contents/MacOS/Code" \
  --user-data-dir "$P/ud" --extensions-dir "${EXT:-$ROOT/ext}" \
  --remote-debugging-port="${PORT:-9222}" --disable-workspace-trust --new-window ${2:+"$2"}
