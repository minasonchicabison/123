# Minason Web — jsDelivr package files

This folder is based on the successful Minason Web GitHub Pages build at commit:

`b4b7154add141b953946f178af19f053f67611d9`

Build ID: `b4b7154add14`

## Files

- `minason.online.svg` — SVG entry point, with the Minason HTML shell, CSS, application bundle, Scramjet runtime script, and controller API script embedded.
- `sw.js` — service worker entry point.
- `controller/` — controller API/injection/service-worker runtime files and supporting metadata.
- `scramjet/` — Scramjet JS and WebAssembly runtime files.
- `assets/index-BMEcDcKJ.js` — external build bundle for the regular HTML entry point.
- `index.html` — regular HTML entry point for a normal static host (not the jsDelivr entry point).
- `icon.png` — app icon.

The package paths are rewritten to work under a repository subdirectory, e.g. `/gh/OWNER/REPO@main/`.

## Publish on GitHub

1. Create a **public** GitHub repository.
2. Upload the contents of this folder to the repository root. Keep the `controller/`, `scramjet/`, and `assets/` directories intact.
3. Commit to `main`.
4. The SVG CDN URL will be:

   `https://cdn.jsdelivr.net/gh/OWNER/REPO@main/minason.online.svg`

Replace `OWNER/REPO` with the actual repository name.

## Important runtime limitations

- jsDelivr serves GitHub files under the shared origin `https://cdn.jsdelivr.net`, so this page's browser origin is **not** `minason.online`.
- The Minason Wisp server's current origin allowlist includes `https://minason.online`, `https://www.minason.online`, and the GitHub Pages origin, but not `https://cdn.jsdelivr.net`. Therefore the managed **Minason Wisp** session endpoint will reject requests made from the jsDelivr-hosted SVG. Do not add the shared jsDelivr origin to the allowlist casually: every package served from that shared origin uses the same browser origin.
- Other configured Wisp relays may still be selectable, but the managed Minason Wisp connection is not verified/available from this CDN origin.
- The service worker is scoped to this package's CDN path, not to your custom domain. This is not equivalent to deploying the app on `minason.online`.
- For full same-origin behavior with the managed Wisp endpoint, deploy this complete folder on `https://minason.online/` (or another origin already authorized by the Wisp server). Use jsDelivr for static distribution, not as the app's security origin.
- jsDelivr's documentation says HTML files are returned as `text/plain`; open the `.svg` file directly as the CDN entry point, rather than using the CDN-hosted `index.html` as the page URL.

## Updating

`@main` follows the branch, but branch URLs may be cached by jsDelivr. For a fixed deployment, use a commit SHA in the URL instead of `@main`.

## Validation

This package was checked for:

- valid SVG/XML structure;
- JavaScript syntax in the patched app bundle and service worker;
- existence of the referenced runtime files;
- path rewrites for the package-scoped service worker and Scramjet route prefix.

A live jsDelivr browser test and a live managed-Wisp session test have **not** been completed.
