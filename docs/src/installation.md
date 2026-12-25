# Installation

## Homebrew (macOS and Linux)

```sh
brew install d-daemon/tap/gitignore-cli
```

This also installs shell completions and man pages. Using the full name tells Homebrew to trust this
formula only, not the whole tap.

## Install script

For macOS, Linux, and Git Bash or MSYS2 on Windows:

```sh
curl -fsSL https://raw.githubusercontent.com/d-daemon/gitignore-cli/main/install.sh | sh
```

The script downloads the [prebuilt binary](#prebuilt-binaries) for your system, checks it against
`SHA256SUMS` and puts `gi` in `~/.local/bin`. Run it again to upgrade. It does not use `sudo` or edit your
shell settings, and warns you if that directory is not on your `PATH`.

Pass options after `sh -s --`:

```sh
curl -fsSL https://raw.githubusercontent.com/d-daemon/gitignore-cli/main/install.sh |
  sh -s -- --version v0.1.0 --bin-dir ~/bin
```

| Option | Meaning |
|---|---|
| `-b`, `--bin-dir DIR` | Where to put `gi` (default: `~/.local/bin`) |
| `-v`, `--version VERSION` | Release to install (default: the latest) |
| `-h`, `--help` | Show the options |

The script installs only the binary. For tab completion, see [Shell setup](shells.md). To uninstall,
delete `gi`.

## Cargo

```sh
cargo install gitignore-cli --locked
```

Needs Rust 1.88 or later and a C compiler. On Windows, also install [NASM](https://www.nasm.us), or set
`AWS_LC_SYS_PREBUILT_NASM=1`.

## Prebuilt binaries

Download the archive for your system from the
[latest release](https://github.com/d-daemon/gitignore-cli/releases/latest), extract it and put `gi` on
your `PATH`.

| System | Archive ends in |
|---|---|
| macOS, Apple silicon | `aarch64-apple-darwin.tar.gz` |
| macOS, Intel | `x86_64-apple-darwin.tar.gz` |
| Linux, x86_64 | `x86_64-unknown-linux-musl.tar.gz` |
| Linux, arm64 | `aarch64-unknown-linux-musl.tar.gz` |
| Windows, x86_64 | `x86_64-pc-windows-msvc.zip` |

### Check a download

Each release has a `SHA256SUMS` file and a signed record of the workflow that built each archive.

```sh
shasum -a 256 --ignore-missing -c SHA256SUMS
gh attestation verify <archive> --repo d-daemon/gitignore-cli
```

The checksum shows the download is intact. The second command shows it was built by this repository.

The macOS binaries are not notarized. If macOS blocks one you downloaded in a browser, run
`xattr -d com.apple.quarantine gi` after checking it.

## From source

```sh
git clone https://github.com/d-daemon/gitignore-cli
cd gitignore-cli
cargo install --path . --locked
```
