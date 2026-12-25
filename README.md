<div align="center">
    <a href="./media/banner.svg">
        <img src="./media/banner.svg" alt="gitignore-cli banner">
    </a>
</div>

<div align="center">

Craft `.gitignore` files from [github/gitignore](https://github.com/github/gitignore)
templates for your project.

</div>

<p align="center">
    <a href="https://crates.io/crates/gitignore-cli">
        <img src="https://img.shields.io/crates/v/gitignore-cli" alt="crates.io">
    </a>
    &nbsp;
    <a href="https://github.com/d-daemon/gitignore-cli/actions/workflows/ci.yml">
        <img src="https://github.com/d-daemon/gitignore-cli/actions/workflows/ci.yml/badge.svg" alt="CI">
    </a>
    &nbsp;
    <a href="https://github.com/d-daemon/gitignore-cli/blob/main/LICENSE-MIT">
        <img src="https://img.shields.io/badge/license-MIT%20or%20Apache--2.0-blue" alt="License">
    </a>
</p>

<p align="center">
  <a href="https://d-daemon.github.io/gitignore-cli/">
    Documentation
  </a>
  ·
  <a href="https://d-daemon.github.io/gitignore-cli/installation.html">
    Installation
  </a>
  ·
  <a href="https://d-daemon.github.io/gitignore-cli/configuration.html">
    Configuration
  </a>

</p>

<div align="center">
<img
    src="./media/create-gitignore.gif"
    alt="gitignore-cli demo"
/>
</div>

## Features

- **Works offline.** The templates are built into the binary.
- **Keeps your lines.** Each template goes in a marked section;
  running `gi` again refreshes only that section.
- **Bundles.** Name the set you add to every project, then add it in one word.
- **Current, on your terms.** Templates refresh weekly, less often, only when
  you ask, or never.

## Install

### Curl

Installs `gi` in `~/.local/bin`.

```sh
curl -fsSL https://raw.githubusercontent.com/d-daemon/gitignore-cli/main/install.sh | sh
```

### Cargo

```sh
cargo install gitignore-cli --locked
```

### Homebrew

```sh
brew install d-daemon/tap/gitignore-cli
```

### Mise

```sh
mise use -g github:d-daemon/gitignore-cli
```

Binaries for macOS, Linux and Windows are on the
[releases page](https://github.com/d-daemon/gitignore-cli/releases). See
[Installation](https://d-daemon.github.io/gitignore-cli/installation.html) to
verify a download.

## Usage

### Basic usage

```sh
# gi <template>
gi agents python jupyter # create or updates all templates to .gitignore
```

### Examples

```sh
gi python macos          # create or update ./.gitignore
gi --dry-run node        # show the change without writing it
gi -p global:vim         # print only
gi -g macos              # Git's global excludes file
gi search jet            # find templates
gi update                # fetch the latest templates
```

Add `--append` to update an existing file without being asked.

### Bundles and aliases

Create bundles and aliases for commonly used templates.

```sh
gi config set bundles.desktop windows macos linux vscode intellij
gi config set aliases.tf Terraform

# Adds the "desktop" bundle, terraform, and python to .gitignore
gi desktop tf python
```

Settings live in `~/.config/gitignore-cli/config.toml`. See
[Configuration](https://d-daemon.github.io/gitignore-cli/configuration.html).

## Contributing

Bug reports and pull requests are welcome. Run `cargo test` before sending one. See
[Contributing and releasing](https://d-daemon.github.io/gitignore-cli/contributing.html).

Template content comes from [github/gitignore](https://github.com/github/gitignore), so send changes to
templates there.

## License

Licensed under either [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.

The templates from github/gitignore are released under
[CC0-1.0](https://github.com/github/gitignore/blob/main/LICENSE).

Unless you say otherwise, any contribution you submit for inclusion is licensed as above, with no extra terms.
