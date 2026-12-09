<p align="center">
  <img src="logo.svg" alt="vwcf" width="140" height="140" />
</p>

# vwcf assets

Brand assets for [vwcf](https://github.com/vwcf/vwcf).

## Files

| File | Description |
| --- | --- |
| [`logo.svg`](logo.svg) | Auto light/dark SVG (`prefers-color-scheme`), transparent background |
| [`logo-black.svg`](logo-black.svg) | `#111111` SVG, transparent background |
| [`logo-white.svg`](logo-white.svg) | `#ffffff` SVG, transparent background |
| [`logo-black.png`](logo-black.png) | 512×512 `#111111` PNG, transparent background |
| [`logo-white.png`](logo-white.png) | 512×512 `#ffffff` PNG, transparent background |
| [`avatar-light.png`](avatar-light.png) | 512×512 `#111111` on `#ffffff` PNG (for avatars) |
| [`avatar-dark.png`](avatar-dark.png) | 512×512 `#ffffff` on `#111111` PNG (for avatars) |
| [`logo-wide.svg`](logo-wide.svg) | Horizontal `V W C F` wordmark SVG, auto light/dark (`prefers-color-scheme`) |
| [`logo-wide-black.svg`](logo-wide-black.svg) | Horizontal `#111111` SVG, transparent background |
| [`logo-wide-white.svg`](logo-wide-white.svg) | Horizontal `#ffffff` SVG, transparent background |
| [`logo-wide-black.png`](logo-wide-black.png) | 1024×293 `#111111` PNG, transparent background |
| [`logo-wide-white.png`](logo-wide-white.png) | 1024×293 `#ffffff` PNG, transparent background |

Regenerate all derived files from `logo.svg` and `logo-wide.svg`:

```sh
uv run --no-project --with resvg-py python scripts/generate.py
```
