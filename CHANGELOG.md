# Changelog

## 1.1.3 - 2026-12-28

- If another tab changed the list, a warning prevents overwriting those changes and lets you download the current draft as JSON.

## 1.1.2 - 2026-12-27

- If a change cannot be saved, retry or export a JSON backup. A failed backup import keeps your existing list and store filter.

## 1.1.1 - 2026-12-26

- Darken low-stock labels on the pale yellow background.

## Unreleased

- Place the version and app license in the desktop footer. Make version details, source and the license available offline in Help on phones and desktops.
- Add a version-only copy action with a manual fallback when clipboard access is denied.

## 1.1.0

- Start with the shopping list rather than an introductory Hero. On wide screens, regulars sit alongside shopping and history; on phones, the existing three tabs remain. Keep the desktop privacy badge in its original position.
- Match the Browser Kitty header, language/help controls and desktop footer. Help ends with the version, offline MIT license and actual UTC build time. The Japanese title follows the Browser Kitty catalogue: 買い足しリスト.
- Improve narrow-screen tap targets, wrapping item names and store-filter layout. Keep keyboard focus after stock/purchase actions and expose the selected stock state, filter and active item suggestion to assistive technology.
- Mark an item unavailable at its current store without checking it off. Restore it or try another store for this trip while keeping its regular store. Record where it was purchased and keep pending store changes in local backups.
- Add **Buy again** (**もう一度買う**) in purchase history to add a one-off without creating a duplicate for the same item and store or writing another history entry before purchase.
- Replace the text share button with a labeled icon. Shared links still contain all needed items at their original stores; the visible-list copy only includes items available to check off in the current view.
- Preserve the existing local storage keys, JSON backups, share-link formats and both standalone HTML variants. No runtime dependencies added.

## 1.0.2

- Lock background page scrolling while native modal dialogs are open, preserving inner scrolling and native close behavior. Add root/body modal-state regressions and bilingual Help guidance.
- Fix Clear sample deleting user-created items and purchase history. Match only known seed IDs with original content, preserve changed/incomplete records and actual purchases, and ignore confirmation after dataset replacement. Add mixed-data, cancellation, repeat/reload, collision, legacy-field, and deferred-confirmation regressions with bilingual safety guidance.

## 1.0.1

- Standardized the header language target to EN / JA with localized target names and titles, preserving the exact local-processing privacy labels.
- Fixed delayed older JSON imports and read failures replacing newer data or Undo feedback. Preserved same-file reselection and documented latest-selection behavior in bilingual Help.
- Added a localized accessible name for the JSON backup filename field.
- Added header, Help localization, filename accessibility, and asynchronous import ownership regressions.

- Added localized Copy visible list beside the store filter, with store-grouped plain text, click-time snapshots, and empty-view disabling.
- Fixed share-link clipboard fallback exceptions that left a temporary textarea behind and failed to show an error. Both copy actions now handle unavailable or denied APIs, clean up, and restore focus safely.
- Added regression coverage for visible-list scope, purchase/Undo availability, translated names, delayed fallback snapshots, and clipboard success/failure paths.

- Added a session-only shopping-store filter with All stores, Unassigned, and collision-safe named stores.
- Kept selected stores stable through purchases, Undo, edits, language changes, and tab navigation, including an empty-store recovery action.
- Made all-store sharing and summary scope explicit while filtering.
- Added dependency-free Node runtime regression tests to repository verification.

## 1.0.0

- Initial Restock List release based on the Browser Kitty single-HTML template.
- Added three-state regular-item management: In stock / Low / Out.
- Added an automatically generated, store-grouped current shopping list plus one-off quick additions.
- Added built-in everyday-item suggestions and matching against existing regular items while typing.
- Added reusable category/store suggestions with free-text entry and repeat selection.
- Added purchase completion with Undo, local purchase history, individual history deletion, and full-history clearing.
- Added a visible sample-data notice with one-click sample clearing.
- Added Japanese/English UI and compact three-tab smartphone navigation.
- Added JSON backup/restore and compressed URL-fragment sharing with backward-compatible decoding.
- Preserved single-HTML distribution, `connect-src 'none'`, no runtime network access, and zero third-party runtime dependencies.
