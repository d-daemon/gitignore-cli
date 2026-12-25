#!/usr/bin/env sh
# Install gi from a prebuilt GitHub release.
# usage: curl -fsSL https://raw.githubusercontent.com/d-daemon/gitignore-cli/main/install.sh | sh
set -eu

releases=https://github.com/d-daemon/gitignore-cli/releases
tmp=
staged=

usage() {
    cat <<USAGE
usage: install.sh [options]

Install the latest gi, or replace the one already in the bin directory.

options:
  -b, --bin-dir DIR      where to put gi (default: ~/.local/bin)
  -v, --version VERSION  release to install, such as v0.1.0 (default: latest)
  -h, --help             show this help

To pass options through a pipe: curl -fsSL URL | sh -s -- --version v0.1.0
USAGE
}

info() {
    printf 'install: %s\n' "$*"
}

warn() {
    printf 'install: warning: %s\n' "$*" >&2
}

fail() {
    printf 'install: error: %s\n' "$*" >&2
    exit 1
}

has() {
    command -v "$1" >/dev/null 2>&1
}

cleanup() {
    if [ -n "$staged" ]; then rm -f "$staged"; fi
    if [ -n "$tmp" ]; then rm -rf "$tmp"; fi
}

unsupported() {
    fail "no prebuilt binary for $1. Try: cargo install gitignore-cli --locked"
}

# Set target, ext and bin. The targets must match .github/workflows/release.yml.
detect_target() {
    os=$(uname -s)
    arch=$(uname -m)
    ext=tar.gz
    bin=gi

    case $os in
        Darwin)
            # A shell running under Rosetta reports x86_64 on Apple silicon.
            if [ "$arch" = x86_64 ] && [ "$(sysctl -n sysctl.proc_translated 2>/dev/null)" = 1 ]; then
                arch=arm64
            fi
            case $arch in
                arm64) target=aarch64-apple-darwin ;;
                x86_64) target=x86_64-apple-darwin ;;
                *) unsupported "$os $arch" ;;
            esac
            ;;
        Linux)
            # A 32-bit system can run on a 64-bit kernel.
            if [ "$(getconf LONG_BIT 2>/dev/null)" = 32 ]; then
                unsupported "32-bit $os"
            fi
            case $arch in
                x86_64 | amd64) target=x86_64-unknown-linux-musl ;;
                aarch64 | arm64) target=aarch64-unknown-linux-musl ;;
                *) unsupported "$os $arch" ;;
            esac
            ;;
        MINGW* | MSYS*)
            case $arch in
                x86_64) target=x86_64-pc-windows-msvc ;;
                *) unsupported "Windows $arch" ;;
            esac
            ext=zip
            bin=gi.exe
            ;;
        *) unsupported "$os $arch" ;;
    esac
}

# usage: download URL FILE
download() {
    if has curl; then
        curl -fsSL --retry 3 -o "$2" "$1" || fail "could not download $1"
    elif has wget; then
        wget -q -O "$2" "$1" || fail "could not download $1"
    else
        fail "curl or wget is required"
    fi
}

sha256() {
    if has sha256sum; then
        sha256sum <"$1"
    elif has shasum; then
        shasum -a 256 <"$1"
    else
        fail "sha256sum or shasum is required to check the download"
    fi
}

main() {
    bin_dir=
    version=

    while [ $# -gt 0 ]; do
        case $1 in
            -b | --bin-dir)
                [ -n "${2-}" ] || fail "$1 needs a directory"
                bin_dir=$2
                shift
                ;;
            --bin-dir=?*) bin_dir=${1#*=} ;;
            -v | --version)
                [ -n "${2-}" ] || fail "$1 needs a version"
                version=$2
                shift
                ;;
            --version=?*) version=${1#*=} ;;
            -h | --help)
                usage
                return
                ;;
            *) fail "unknown option: $1 (see --help)" ;;
        esac
        shift
    done

    if [ -z "$bin_dir" ]; then
        [ -n "${HOME-}" ] || fail "HOME is not set; choose a directory with --bin-dir"
        bin_dir=$HOME/.local/bin
    fi
    if [ "$bin_dir" != / ]; then bin_dir=${bin_dir%/}; fi

    detect_target

    tar=tar
    if [ "$ext" = zip ]; then
        tar=$(cygpath -S)/tar.exe
    fi
    has "$tar" || fail "$tar is required"

    trap cleanup EXIT
    trap 'exit 1' HUP INT TERM
    tmp=$(mktemp -d)

    case $version in
        '') sums_url=$releases/latest/download/SHA256SUMS ;;
        v*) sums_url=$releases/download/$version/SHA256SUMS ;;
        *) sums_url=$releases/download/v$version/SHA256SUMS ;;
    esac
    download "$sums_url" "$tmp/SHA256SUMS"

    # The checksum list names the archive, which tells us the latest version.
    expected=
    archive=
    while read -r sum file; do
        case $file in
            gitignore-cli-v*-"$target.$ext")
                expected=$sum
                archive=$file
                ;;
        esac
    done <"$tmp/SHA256SUMS"
    [ -n "$archive" ] || fail "this release has no archive for $target"

    name=${archive%".$ext"}
    tag=${name#gitignore-cli-}
    tag=${tag%"-$target"}

    info "downloading gi $tag for $target"
    download "$releases/download/$tag/$archive" "$tmp/$archive"

    actual=$(sha256 "$tmp/$archive")
    [ "${actual%% *}" = "$expected" ] || fail "checksum mismatch for $archive"

    # Relative names work for both Git Bash and Windows programs.
    if [ "$ext" = zip ]; then
        (cd "$tmp" && "$tar" -xf "$archive")
    else
        (cd "$tmp" && "$tar" -xzf "$archive")
    fi

    mkdir -p "$bin_dir" || fail "cannot create $bin_dir; choose another with --bin-dir"
    [ ! -d "$bin_dir/$bin" ] || fail "$bin_dir/$bin is a directory"

    # Run the new binary before it replaces a working one. Renaming it into place
    # avoids writing over a binary that may be running.
    staged=$bin_dir/.gi-install-$$-$bin
    cp "$tmp/$name/$bin" "$staged" || fail "cannot write to $bin_dir; choose another with --bin-dir"
    chmod 755 "$staged"
    installed=$("$staged" --version) || fail "the downloaded binary does not run on this system"
    mv -f "$staged" "$bin_dir/$bin"
    staged=

    info "installed $installed to $bin_dir/$bin"

    case :$PATH: in
        *:"$bin_dir":* | *:"$bin_dir"/:*)
            found=$(command -v gi || true)
            if [ -n "$found" ] && [ "$found" != "$bin_dir/gi" ] && [ "$found" != "$bin_dir/$bin" ]; then
                warn "$found comes before $bin_dir/$bin on your PATH"
            fi
            ;;
        *) warn "$bin_dir is not on your PATH" ;;
    esac

    info "Oh My Zsh users: remove its gitignore plugin, which also defines gi"
}

# The braces stop a partly downloaded script from running.
{ main "$@"; }
