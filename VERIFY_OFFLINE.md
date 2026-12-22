# Offline Verification

1. Run `build-standalone.bat` on Windows.
2. Open `dist/index.html` directly from disk.
3. Open browser developer tools and clear the Network panel.
4. Enable offline mode or disconnect the device.
5. Reload the local HTML.
6. Confirm the Japanese/English switch, regular-item state changes, quick additions, purchase completion, Undo, purchase-history deletion, and sample-data clearing all work.
7. Open the add/edit dialog and confirm category/store free text and previously used suggestions work repeatedly.
8. Export a JSON backup with a custom filename, then import a valid backup and confirm the dataset is restored.
9. Confirm no external resource request or console error occurs during the core workflow.
10. Confirm `connect-src 'none'` remains present in the generated HTML.
11. Set a regular item aside at one store. It leaves visible copy, but its
    home status and history do not change. Restore it, set it aside again, and
    pick another store. Reload and check that the JSON backup keeps the local
    route. Completing the purchase records the actual shop; Undo restores the
    previous trip state.
12. Use Buy again on a history row. It adds one one-off at the original shop
    without writing a history entry. Repeating the action must not add another
    copy at that shop.

Share-link generation is intentionally intended for a published `http/https` page because a local `file://` URL cannot be used by another device. The encoding/decoding logic itself remains local and performs no network request.

For GitHub Pages, one initial request downloads the HTML. Clear the Network panel after the page has loaded, then test the complete app flow.

## Self-extracting variant

Open `dist/index.self-extract.html` directly and confirm:

- the loading screen is readable,
- the same favicon as `dist/index.html` is visible,
- the loading screen disappears,
- the restored app has the same UI, version, build time, and behavior as the readable file,
- the console contains no decompression or CSP error.

`scripts/verify-self-extract.ps1` also enforces an ASCII-only loader and byte-for-byte restoration of the readable HTML.


## Repeatable browser smoke test (optional)

With Python Playwright and its Chromium installed on the development computer, run:

```sh
python tests/browser-smoke.py dist/index.html
python tests/browser-smoke.py dist/index.self-extract.html
```

Each run opens the file with network access disabled and exercises the shopping,
regulars, history, undo, backup, import, and help flows in Japanese and English at
1440, 390, and 320 CSS pixels. It also serves the file on a temporary loopback
port for a real clipboard and share-link round trip. The test covers local store
skips and alternate shops, receiving the unchanged all-stores share, and adding
historical purchases without duplicates. No browser package is added
to the distributed app. Set `CHROMIUM_PATH` to use an existing browser binary.
Add `--screenshots assets` to the readable-file command to refresh the four README
images using the initial sample list.
