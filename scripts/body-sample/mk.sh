#!/bin/bash
# mk.sh <figure ...>: <bare|scarlet|defias>[_<short|loose|long|tail|spiky>], four at once
cd "$(dirname "$0")"; printf '%s\n' "$@" | xargs -P 4 -I{} sh -c 'python3.11 build.py out {} > log.{} 2>&1; grep -h "TRIS\|Error\|line " log.{} | sed "s/^/{} /"'
