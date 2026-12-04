#!/bin/sh
# Build two GNU LibreDWG tools from the unmodified release tarball.
# Usage: sh src/bootstrap-libredwg.sh NEW_PREFIX [local-libredwg-0.15.tar.xz]
set -eu
if [ "$#" -lt 1 ] || [ "$#" -gt 2 ]; then
  echo "usage: sh bootstrap-libredwg.sh NEW_PREFIX [local-libredwg-0.15.tar.xz]" >&2
  exit 2
fi
prefix=$1
case "$prefix" in /*) ;; *) prefix="$PWD/$prefix";; esac
if [ -e "$prefix" ]; then echo "choose a new prefix" >&2; exit 1; fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
archive="$tmp/libredwg-0.15.tar.xz"
if [ "$#" -eq 2 ]; then
  cp "$2" "$archive"
else
  curl --fail --location --output "$archive" https://ftp.gnu.org/gnu/libredwg/libredwg-0.15.tar.xz
fi
(cd "$tmp" && echo '0be320387464f1ef272cd0fdfe89ef3cebe2f9e01de53371a98e4baf6e7784ac  libredwg-0.15.tar.xz' | sha256sum -c -)
tar -xf "$archive" -C "$tmp"
(cd "$tmp/libredwg-0.15" &&
  ./configure --disable-shared --disable-bindings --disable-docs CFLAGS='-O1 -g0' &&
  make -j"${JOBS:-2}" -C src &&
  make -j"${JOBS:-2}" -C programs dxf2dwg dwg2dxf)
mkdir "$prefix"
mkdir "$prefix/bin"
cp "$tmp/libredwg-0.15/programs/dxf2dwg" "$tmp/libredwg-0.15/programs/dwg2dxf" "$prefix/bin/"
"$prefix/bin/dxf2dwg" --version
"$prefix/bin/dwg2dxf" --version
