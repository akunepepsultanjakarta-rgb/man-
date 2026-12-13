# Snoopy Camera UI Redesign

## Goal
Redesign the visible camera UI to match the approved Snoopy reference while preserving the original camera behavior and processing pipeline.

## Source audit
Inspected the user-provided decompiled archive `Kamera RizkuySlebew.zip`.

Relevant layouts:
- `resources/res/layout/camera.xml` — camera preview root and UI overlay hierarchy.
- `resources/res/layout/bottom_bar_layout.xml` — camera switch, shutter, zoom-lock and thumbnail controls.
- `resources/res/layout/mode_switcher_layout.xml` — camera mode chips.
- `resources/res/layout/mode_slider_layout.xml` — camera mode selector.
- `resources/res/layout/camera_overlay.xml` — app overlay and filmstrip transition.

Important functional IDs retained:
- `camera_switch_button`
- `shutter_button`
- `shutter_progress_overlay`
- `thumbnail_button`
- `camera_mode_chip`
- `current_mode_info_chip`
- `mode_slider`

## UI-only implementation
- Black bottom-bar background and dark rounded selector backgrounds.
- White selected zoom/mode states.
- Paw overlay over the existing shutter view; original `ShutterButton` and progress overlay remain.
- Small non-interactive paw accents in the flexible spaces beside the shutter.
- Snoopy top-bar decoration and Snoopy/Woodstock preview-UI decoration. These are display-only children of the preview UI overlay; they are not part of the camera capture surface or media processing.
- No functional view IDs, custom view classes, listeners, stubs, or camera processing code are renamed or removed.

## Build
- Branch: `snoopy-ui-redesign`
- Workflow: `.github/workflows/build-camera-snoopy.yml`
- Build base: original `base.apk` from release `v1.0.0`.
- Original source and APK remain unchanged; only this branch is modified.
