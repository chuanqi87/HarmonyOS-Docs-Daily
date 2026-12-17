#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
label=local.harmonyos-docs-daily
plist="$HOME/Library/LaunchAgents/$label.plist"
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs/HarmonyOS-Docs-Daily"
python3 - "$plist" "$label" <<'PY'
import plistlib, sys
from pathlib import Path
path, label = sys.argv[1:]
log = Path.home() / "Library/Logs/HarmonyOS-Docs-Daily/sync.log"
settings = dict(
    Label=label,
    WorkingDirectory=str(Path.cwd()),
    ProgramArguments=["/usr/bin/caffeinate", "-i", sys.executable, "-Bu", "-m", "harmonyos_docs.daily"],
    StartCalendarInterval=[dict(Hour=h, Minute=15) for h in (8, 13)],
    EnvironmentVariables=dict(PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin", GIT_TERMINAL_PROMPT="0"),
    StandardOutPath=str(log),
    StandardErrorPath=str(log),
)
Path(path).write_bytes(plistlib.dumps(settings))
PY
plutil -lint "$plist"
domain="gui/$(id -u)"
launchctl bootout "$domain/$label" 2>/dev/null || true
launchctl bootstrap "$domain" "$plist"
launchctl kickstart "$domain/$label"
