# gitignore-cli SVG Banner

This directory contains the source code for generating the SVG banner for the gitignore-cli project.

```sh
# Write exact SVG to assets/banner.svg
python3 generate_banner.py
```

## Optional

Add to CI if you want to ensure the SVG banner is up-to-date.

```sh
python3 generate_banner.py && git diff --exit-code assets/banner.svg
```
