#!/bin/bash
# bosses moulded and set beside WoW's, turned eight ways:   scripts/bosses/try.sh <body> [<what to look at> ...]      what: id[:up|low][@clip,seconds][=another model]; its own id if not said
# (Q=1: a rough one, fast.) Needs `mobs.mjs ... serve` on one of PORTS.
cd "$(dirname "$0")/../.."; b=$1; shift; o=/tmp/bosses/$b; rm -rf $o; mkdir -p $o
${PY:-/tmp/s/lb/v/bin/python} scripts/bosses/make.py $o ${Q:+--quick} $b && [ -f $o/m_$b.glb ] && node scripts/bosses/pack.mjs $o || exit 1
P=(${PORTS:-5710 5711}); p=${P[$((RANDOM % ${#P[@]}))]}; for w in "${@:-$b}"; do curl -s -m 100 --noproxy localhost "localhost:$p/$w"; done; ls -l public/models/m_$b.glb | awk '{print $5, "bytes"}'
