# Minason Web — jsDelivr package

The SVG entry point is `minason.online.svg`. It contains the XHTML shell, app styling, and bootstrap code. The main application bundle and Scramjet/controller runtime are loaded from sibling files in this repository.

## Repository layout

- `minason.online.svg` — SVG document entry point.
- `assets/index-BMEcDcKJ.js` — Minason Web application bundle, patched for this repository subpath.
- `sw.js` — Scramjet service-worker entry point.
- `controller/` — controller API, injection, and service-worker runtime.
- `scramjet/` — Scramjet runtime and WebAssembly.
- `icon.png` — app icon.
- `index.html` — regular HTML entry point for a conventional static host.

Keep the folder names and relative paths unchanged.

## jsDelivr URL

After pushing to `main`, open the SVG directly:

```
https://cdn.jsdelivr.net/gh/minasonchicabison/123@main/minason.online.svg
```

For a reproducible, cache-stable URL, use a commit SHA instead of `main`.

## Runtime notes

- The SVG loads its app bundle, Scramjet runtime, and controller files from this repository's jsDelivr package path.
- Its service worker is scoped to that package path on `cdn.jsdelivr.net`; this is separate from the service worker on `minason.online`.
- The managed Minason Wisp API currently authorizes `https://minason.online`, `https://www.minason.online`, and the GitHub Pages origin, but not the shared `https://cdn.jsdelivr.net` origin. The managed Minason Wisp option therefore will not work from this shared CDN origin. Other configured relays may still work.
- For the managed Wisp connection and normal first-party origin behavior, open the browser from `https://minason.online` or another explicitly authorized origin.

## Update process

When replacing the app build, update the bundle and runtime folders together, then update the SVG's referenced bundle filename if it changes.
