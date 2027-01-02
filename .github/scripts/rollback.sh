#!/usr/bin/env bash
# Puts the app files of an earlier tagged version on a new branch. Nothing is published until that branch is merged.
set -euo pipefail
V="${1#v}"
[[ "$V" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "Use a version such as 6.0.0"; exit 1; }
git rev-parse -q --verify "refs/tags/v$V" >/dev/null || { echo "There is no tag v$V"; exit 1; }
git checkout -B "rollback/$V"
git checkout "v$V" -- index.html viewer-source.txt sw.js version.json manifest.webmanifest icon-180.png icon-192.png icon-512.png icon-maskable-512.png .nojekyll
git diff --cached --quiet && { echo "Version $V is already published"; exit 1; }
git commit -m "Roll back to Builder's Blueprint $V"
git push -f origin "rollback/$V"
