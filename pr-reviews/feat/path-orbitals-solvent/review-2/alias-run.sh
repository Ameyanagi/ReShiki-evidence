#!/bin/bash
# $1 label. --json café (NFC, U+00E9) and --svg café (NFD, e + U+0301) on APFS name one file.
# env: RESHIKI_INCHI_HELPER/NAMING_HELPER, a fresh RESHIKI_DATA_DIR
S=$SCRATCH
D=$S/alias-ev/$1; rm -rf $D; mkdir -p $D; cd $D
NFC=$(printf 'caf\xc3\xa9'); NFD=$(printf 'cafe\xcc\x81')
echo "head $(git -C $REPO rev-parse --short HEAD), macOS arm64 APFS"
echo "\$ reshiki --cli path-orbitals --from gfn2-water --json café(NFC) --svg café(NFD)"
start=$(date +%s)
reshiki --cli path-orbitals --from $S/solv-ev/gfn2-water --json "$NFC" --svg "$NFD" > out 2> err
echo "exit $? after $(( $(date +%s) - start )) s"
sed "s|$S/solv-ev/||" err
echo "files left: $(ls | grep -v -x -e out -e err | python3 -c 'import sys;[print(repr(l.strip()), end=" ") for l in sys.stdin]')"
for f in *; do case $f in out|err) ;; *) echo "$(printf %q "$f"): $(head -c 60 "$f" | tr -d '\n')";; esac; done
