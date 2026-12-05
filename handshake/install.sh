#!/usr/bin/env bash
# Build the read-only Handshake MCP server image and register it with Claude Code.
#
# Usage:  bash handshake/install.sh
# Env:    HANDSHAKE_SRC   where to keep the upstream source (default ~/mcp/handshake-mcp)
#         CONTAINER_CMD   podman (default) or docker
#
# Read handshake/README.md first. This server logs in to Handshake as you.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="${HANDSHAKE_SRC:-$HOME/mcp/handshake-mcp}"
CTR="${CONTAINER_CMD:-podman}"
UPSTREAM="https://github.com/sudhxnva/handshake-mcp-server.git"
# The exact upstream commit this setup was reviewed and tested against.
COMMIT="26007dc36ada22e8198ea21d5a07f03999250dc6"
IMAGE="handshake-mcp-server"
VOLUME="handshake-profile"

command -v "$CTR" >/dev/null || { echo "$CTR is not installed"; exit 1; }
command -v git >/dev/null || { echo "git is not installed"; exit 1; }

if [ ! -d "$SRC/.git" ]; then
  mkdir -p "$(dirname "$SRC")"
  git clone "$UPSTREAM" "$SRC"
fi
git -C "$SRC" fetch --quiet origin
git -C "$SRC" checkout --quiet "$COMMIT"

# Apply the one local patch (idempotent: skip if already applied).
if git -C "$SRC" apply --check "$HERE/auth-login-cookie.patch" 2>/dev/null; then
  git -C "$SRC" apply "$HERE/auth-login-cookie.patch"
  echo "Applied auth-login-cookie.patch"
else
  echo "Patch already applied or does not apply cleanly; check $SRC/handshake_mcp_server/core/auth.py"
fi

echo
echo "Source is in $SRC. Skim it before you build; it will hold your Handshake login."
read -r -p "Build the image now? [y/N] " ans
[ "$ans" = "y" ] || [ "$ans" = "Y" ] || { echo "Stopped before building."; exit 0; }

"$CTR" build -t "$IMAGE" "$SRC"

claude mcp add handshake --scope local -- \
  "$CTR" run --rm -i -v "$VOLUME:/home/pwuser/.handshake-mcp" "$IMAGE" \
  --transport stdio --virtual-display

cat <<EOF

Registered MCP server "handshake" (local scope for the current directory).

Next, log in once (your school SSO opens in a browser served from the container):

  $CTR run -d --rm --name handshake-login -p 127.0.0.1:6080:6080 \\
    -v $VOLUME:/home/pwuser/.handshake-mcp $IMAGE --vnc-login

Open http://127.0.0.1:6080/vnc.html (use 127.0.0.1, not localhost) within 5 minutes
and sign in. The page says "Disconnected" once login succeeds; that is normal.
Then verify:

  $CTR run --rm -v $VOLUME:/home/pwuser/.handshake-mcp $IMAGE --status --virtual-display

Expected: "Session status: Active (logged in)".
Finally copy .claude/settings.local.json.example to .claude/settings.local.json.
EOF
