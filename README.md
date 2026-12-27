# Restock List

[![GitHub Pages](https://github.com/ttomohisa/htmlapps-restock-list/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/ttomohisa/htmlapps-restock-list/actions/workflows/deploy-pages.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Single HTML](https://img.shields.io/badge/distribution-single%20HTML-0ea5e9)](https://ttomohisa.github.io/htmlapps-restock-list/)

[日本語版 README](README.ja.md)

A privacy-focused, single-HTML shopping list for replenishing everyday items without maintaining exact inventory counts.

Keep regular items in just three states — **In stock / Low / Out**. Items marked Low or Out automatically appear in the current shopping list, and checking them off returns regular items to In stock while recording purchase history locally.

## 🚀 Live demo

### [Open Restock List on GitHub Pages](https://ttomohisa.github.io/htmlapps-restock-list/)

GitHub Pages delivers the initial HTML. After it loads, item management, purchase history, suggestions, backup/restore, and share-link generation are processed locally in the browser. The app does not upload your shopping data to a server.

[![Restock List screenshot](assets/screenshot-en.png)](https://ttomohisa.github.io/htmlapps-restock-list/)

## Features

- **Build the list from regular items** — Mark a regular item In stock, Low, or Out instead of recreating the same shopping list every time.
- **Focus on one store** — Choose All stores, Unassigned, or a named store. The filter stays in place while checking off items and using Undo, and clears on reload or full data replacement.
- **Copy the visible list** — Copy the items still to buy in the current view as plain text, grouped by store. Skipped items aren't copied.
- **Shop from one compact screen** — Low, Out, and one-off items are grouped by store with a dense, mobile-friendly layout.
- **Set aside items a store doesn't have** — Skip an item at the current store, restore it, or try another store without changing the household stock status or the item's usual store.
- **Add items quickly** — Type a product name and pick from built-in everyday-item suggestions or your existing regular items.
- **Reuse categories and stores** — Category and store fields accept free text while also letting you reopen and select previously used values.
- **Buy something from history again** — Add a past purchase to this trip without making it a regular item.
- **Share without an account** — Share only the current shopping list through a compressed URL fragment. Opening a shared link does not overwrite local data; the recipient explicitly chooses whether to merge it.
- **Keep data portable** — Export and restore items, history, and settings, including skipped items and temporary store changes, as JSON.
- **Private, single-HTML operation** — No account, analytics, cloud database, or runtime network access. Japanese and English UI are included.

## Quick start

### Use the web demo

Just [open the demo](https://ttomohisa.github.io/htmlapps-restock-list/). No installation or account is required.

### Use the standalone file

Download the readable standalone HTML from [GitHub Releases](https://github.com/ttomohisa/htmlapps-restock-list/releases) and open it in your browser. If you clone the repository, open `restock-list.html` directly, or use `dist/index.html` after building. Your list stays in that browser profile. To move existing data to a different browser, origin, or local file, export a JSON backup first.

### Rebuild the single HTML file

On Windows 10/11:

```bat
build-standalone.bat
```

With Node.js 20 or newer installed, run `node --test tests/*.test.mjs` for the store-filter, clipboard, header, and import-ownership runtime suites, or `powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File .\scripts\check-repository.ps1` for tests and both verified builds.

The generated files are written to `dist/`. After building, copy `dist/index.html` to `restock-list.html` to refresh the checked-in readable download. Edit `src/index.template.html`, not the generated HTML directly.

## Usage

On a wide screen, the shopping list and Regulars sit side by side: mark milk **Low** on the right and it appears on the left. Purchase history sits below the shopping list. On a phone, switch between **Buy**, **Regulars**, and **History** using the bottom tabs.

Type a one-off item in the shopping field and press **Enter** or **Add**. To enter a store or category by hand, choose **Add with details**. **Tab** moves between controls. In the item field, use the arrow keys to highlight a suggestion and **Enter** to choose it.

Use **EN / JA** in the header to switch languages without resetting your list or store filter. The **?** button opens localized instructions. Close Help with **Esc**, **×**, or a click outside. Expand **About this app** at the end for the version, MIT license and UTC build time. JSON import replaces current data; if you select another backup while a read is pending, only the latest selection may finish. A failed import leaves your current valid data unchanged.

1. Review the sample data, then use **Clear sample data** to remove records still matching the original samples. Added or changed items and actual purchase history stay.
2. Add frequently purchased items under **Regulars**.
3. Change each regular item between **In stock / Low / Out**.
4. Items marked Low or Out automatically appear under **To buy now**. Use **Filter by store** to focus on your current stop.
5. Add one-off items directly from the quick-add field. Typing shows built-in product suggestions and matching regular items.
6. Check an item when purchased. Regular items return to In stock; one-off items leave the active list.
7. In **Purchase history**, choose **Buy again** to add a one-off with the name and store from that purchase. It won't duplicate a needed item already on the list for the same store, even if it was skipped there. Nothing is recorded in history until you check off the new purchase.

### Shopping at a particular store

Can't find something on the shelf? On an item with a store, use **Out at this store**. It moves to **Skipped at this store** without being marked purchased or changing your stock at home. Expand that section and choose **Restore** to put it back in that store's list or **Try another store** to move it for this trip. The next purchase is recorded under the store where you actually bought it; a regular item's usual store stays the same.

**Copy visible list** copies the items still to buy in the current view using their current shopping stores. It leaves out the skipped section. Copying also works from a local HTML file when your browser allows it.

### Share links

Use the share icon beside the shopping heading. It is labeled **Share link**, or **Share all stores** when a filter is active. The link includes all items still needed, including those skipped at a store, with their original store assignments. It includes only item names, stores, and categories, not skip markers, temporary store changes, purchase history, or settings.

New share links use a compact row format, gzip compression, and Base64URL encoding inside the URL fragment (`#list=...`). If gzip compression is unavailable, the app falls back to an uncompressed compact format. Older uncompressed links remain readable.

Opening a shared link does **not** replace or erase the recipient's local data. The link first shows a received-list banner. Only after the recipient chooses **Add to my list** are the shared items merged into the current local list.

### Backup and restore

Sample clearing compares bundled IDs and content, keeping incomplete or changed records, including samples you skipped or sent to another store. An imported exact copy of a bundled record is still treated as a sample; its original timestamp alone does not distinguish it.

Open the gear icon to manage data:

- Export regular and one-off items, purchase history, and settings as JSON. Skipped items and temporary store changes survive a reload and a backup/restore. Backups from earlier versions can still be imported.
- Choose the backup filename before downloading.
- Import a JSON backup to replace the current local dataset.
- Reset everything to the bundled sample data when needed.

## Mobile UI

On narrow screens, the desktop summary metrics are hidden and the app switches to three fixed bottom tabs:

- **Buy**
- **Regulars**
- **History**

Regular-item names wrap rather than disappearing behind an ellipsis. On the narrowest screens, the three state buttons sit on a second line with room to tap.

![Restock List mobile screenshot](assets/screenshot-mobile-en.png)

## Publish with GitHub Pages

Maintainers: see the [release checklist](docs/RELEASING.md) for merge, tagging, release assets and deployment checks.

The repository includes a workflow that builds the standalone HTML and deploys `dist/` to GitHub Pages.

1. Push the repository to GitHub as `htmlapps-restock-list`.
2. Open **Settings → Pages → Build and deployment → Source** and select **GitHub Actions**.
3. Push to `main`, or manually run **Deploy standalone app to GitHub Pages** from the Actions tab.
4. After a successful deployment, the demo is available at `https://ttomohisa.github.io/htmlapps-restock-list/`.

Each deployment runs the repository checks, rebuilds the standalone HTML, verifies the runtime network block, and publishes the generated files.

## Development and build layout

```text
.
├─ src/index.template.html       # Editable application source
├─ app.config.json               # App metadata and build settings
├─ dependencies.json             # Pinned embedded dependencies (none)
├─ build-standalone.bat          # Windows build entry point
├─ build-standalone.ps1          # Standalone HTML builder
├─ scripts/                      # Repository/build verification scripts
├─ assets/                       # Favicon and screenshots
└─ dist/
   ├─ index.html                 # Readable standalone app
   └─ index.self-extract.html    # Gzip self-extracting standalone app
```

## Privacy and runtime network protection

Restock List stores app data in browser `localStorage` when available. The generated HTML includes a Content Security Policy with `connect-src 'none'`, so the app itself cannot make runtime network requests.

The GitHub Pages version requires the initial HTML request, but shopping-list data is not sent by the app. Shared-list payloads live after `#` in the URL; URL fragments are not part of the normal HTTP request to the server.

For fully disconnected use, open `dist/index.html` locally. Share-link creation is intended for the published `http/https` version because a local `file://` URL is not useful to another device.

## Supported browsers and devices

Current stable Chromium-based browsers, Firefox, and Safari are the primary targets on desktop and mobile. The regular-item and shopping flows are designed to work from 320px-wide screens upward. `CompressionStream` / `DecompressionStream` are used when available; share encoding falls back to a compact uncompressed format when gzip compression is unavailable.

## Limitations

- Data is local to the browser profile and origin. Clearing site data can remove it, so export a JSON backup when needed.
- Share links are snapshots, not real-time synchronization.
- A shared URL necessarily contains the shared item names, stores, and categories in encoded form. Do not use it for information you do not want to place in a URL.
- The built-in product dictionary is intentionally lightweight and is not a full product catalog.
- Store ordering is grouping only; the app does not calculate an in-store walking route.

## Dependencies

Restock List has **no third-party runtime dependencies**. The app uses browser-native APIs such as `localStorage`, `CompressionStream` / `DecompressionStream` when available, Blob URLs, and the Web Share / Clipboard APIs.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for details.

## Contributing

Bug reports and feature proposals are welcome through GitHub Issues. See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidance.

## License

Copyright © 2026 ttomohisa

Licensed under the [MIT License](LICENSE).

## Version and licensing

In Help, open **About this app** for the version, UTC build time, full app license and source address. This works even in a saved HTML file with no connection. **Copy version info** copies only public build details. Input and filenames stay out of the clipboard.

## v1.1.1

Darken low-stock labels on the pale yellow background.

## v1.1.2

If a change cannot be saved, retry or export a JSON backup. A failed backup import keeps your existing list and store filter.

## v1.1.3

If another tab changed the list, a warning prevents overwriting those changes and lets you download the current draft as JSON.
