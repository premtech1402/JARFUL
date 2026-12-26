# Jarful PWA upgrade

This package adds install metadata, an iPhone Home Screen icon, and an offline app shell.
It does not replace `jarful.html` and does not touch Jarful's `localStorage` data.

## Add these files to the repository root

- `manifest.webmanifest`
- `sw.js`
- `icons/apple-touch-icon.png`
- `icons/icon-192.png`
- `icons/icon-512.png`

## Integrate the HTML tags

Open the existing `jarful.html`.

1. In `<head>`, immediately after the existing viewport meta tag, paste the first block from `ADD-TO-JARFUL.html.txt`.
2. Immediately before `</body>`, after the existing app script, paste the service-worker registration block from that text file.
3. Save and commit all files.

## GitHub Pages

Enable GitHub Pages for the `main` branch (root). Since this repository's app entry file is `jarful.html`, open:

`https://premtech1402.github.io/JARFUL/jarful.html`

The service worker and manifest must be served from the same HTTPS origin.

## Install on iPhone

1. Open the deployed URL in Safari.
2. Tap Share → Add to Home Screen.
3. Keep the name as Jarful and tap Add.

## Notes

- Existing `localStorage` keys and records are not migrated, renamed, or cleared by this PWA package.
- Offline support caches the app shell. It does not promise offline access to any remote Claude account/database sync; that sync still requires the relevant hosted capability and connectivity.
- iOS uses the Apple touch icon for the Home Screen icon. The web manifest provides install metadata for supported browsers.
- After changing the service worker version or shell files, increment `CACHE_NAME` in `sw.js` to trigger a fresh cache.
