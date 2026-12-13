# Snoopy Camera UI Redesign

## Goal
Redesign the visible camera UI with a Snoopy-inspired visual theme while preserving existing camera behavior and processing.

## Source audit
Source inspected from the user-provided decompiled archive `Kamera RizkuySlebew.zip`.

Relevant layouts found:
- `resources/res/layout/camera.xml` — camera preview root and overlay hierarchy.
- `resources/res/layout/bottom_bar_layout.xml` — bottom controls.
- `resources/res/layout/mode_switcher_layout.xml` — camera mode chips.
- `resources/res/layout/camera_overlay.xml` — app overlay and filmstrip transition.

Important existing view IDs in `bottom_bar_layout.xml`:
- `camera_switch_button`
- `shutter_button`
- `shutter_progress_overlay`
- `thumbnail_button`

Important mode chip IDs:
- `camera_mode_chip`
- `current_mode_info_chip`

## Change boundaries
- Visual resources/layout styling only.
- Preserve existing IDs, custom view classes, view stubs, click handlers, camera pipeline, permissions, and processing assets.
- Do not rename or remove existing functional views.
- Keep original source and APK untouched; work on a separate branch.

## Current status
- Repository branch: `snoopy-ui-redesign`
- Initial layout audit documented.
- No app files or APK binaries have been modified or rebuilt yet.
- Next: inspect the exact target appearance/reference and map visual changes to safe resource-only edits.
