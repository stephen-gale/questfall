#!/bin/bash
# one body made and set beside WoW's:   scripts/companions/try.sh <body> <pet>[=<body>[:<coat>[:<clip>[:<share>]]]] ...   -> /tmp/look/<pet>.jpg (Q=1: a rough one, fast)
cd "$(dirname "$0")/../.."; b=$1; shift; o=/tmp/pets/$b; mkdir -p $o
${PY:-/home/user/venv/bin/python} scripts/companions/make.py $o ${Q:+--quick} $b && node scripts/companions/pack.mjs $o && NODE_PATH=$(npm root -g) node scripts/companions/look.cjs ${LOOK:-/tmp/look} ${WOW:-/tmp/s/turn} "$@"
